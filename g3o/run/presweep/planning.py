"""Manifest + run-dir lifecycle: plan, layout, resume guard, LLM provenance."""

from __future__ import annotations

import json
import os
import re
import threading
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

from g3o.common.batch_client import DEFAULT_REASONING_EFFORT
from g3o.common.contract import INSTITUTION_UID_PATTERN
from g3o.common.languages import language_policy_hash
from g3o.common.paths import INSTITUTION_UIDS_KEY, LAYOUT_VERSION, institution_dir
from g3o.common.run_state import done_dir, state_dir
from g3o.discovery.query_builder import (
    domain_suffix_roster_hash,
    evidence_terms_roster_hash,
    genai_terms_roster_hash,
)
from g3o.run.presweep.config import PIPELINE_V25, PIPELINE_V27, STAGES, PresweepConfig
from g3o.run.presweep.official_sites import apply_to_rows, load_bypass_map
from g3o.run.presweep.records import (
    _read_master,
    _utc_iso,
    _utc_today,
    institution_record,
    synth_institution_id,
)
from g3o.run.presweep.sampling import stratified_sample
from g3o.run.telemetry import preserve_identity
from g3o.scrape import egress

_INSTITUTION_UID_RE = re.compile(INSTITUTION_UID_PATTERN)


def _institution_uids(sample: list[dict[str, Any]]) -> dict[str, str]:
    """``{institution_id: institution_uid}`` off the raw master rows.

    Read here rather than through :func:`institution_record` on purpose: that
    projection is serialised to ``institution.json`` and embedded verbatim in
    the Stage 2/3/5/6 user prompts, and the uid is bookkeeping that must not
    reach a model (PI ruling 2026-08-14 §3). Same reasoning as the accuracy
    canary's ground-truth read in ``stage_classify``.

    Raises:
        RuntimeError: when any sampled row carries no well-formed
            ``institution_uid``. Refusing at plan time is the point — the
            alternative is discovering it at ingest, after the compute is
            spent, one quarantined row at a time.
    """
    uids: dict[str, str] = {}
    bad: list[str] = []
    for row in sample:
        inst_id = synth_institution_id(row)
        uid = (row.get("institution_uid") or "").strip()
        if not _INSTITUTION_UID_RE.match(uid):
            bad.append(f"{inst_id} (master_row_id={row.get('master_row_id', '')!r}): {uid!r}")
            continue
        uids[inst_id] = uid
    if bad:
        raise RuntimeError(
            f"{len(bad)} sampled institution(s) carry no well-formed institution_uid "
            f"(expected {INSTITUTION_UID_PATTERN}); the master CSV must supply it and "
            "the pipeline will not mint one. First 5: " + "; ".join(bad[:5])
        )
    return uids


def config_snapshot(
    config: PresweepConfig, *, official_sites_block: dict[str, Any] | None = None
) -> dict[str, Any]:
    """The JSON-serializable ``PresweepConfig`` snapshot the manifest stores.

    Extracted from :func:`build_manifest` so the snapshot the manifest *stores*
    and the snapshot ``config_hash`` is computed *over* cannot be two different
    dicts — the failure mode being a hash nothing can reproduce from the manifest
    it sits in. ``official_sites_block`` is threaded through for exactly that
    reason: it is resolved in :func:`plan_run`, and both callers must see the same
    value or ``config_hash`` would describe a run that did not happen.
    """
    config_dict: dict[str, Any] = asdict(config)
    config_dict["runs_dir"] = str(config.runs_dir)
    config_dict["master_csv"] = str(config.master_csv)
    config_dict["stratify_keys"] = list(config.stratify_keys)
    config_dict["discovery_languages"] = list(config.discovery_languages)
    # institution_search_languages is a derived property (not a dataclass
    # field), so asdict() above doesn't pick it up — record it explicitly so
    # the manifest and the resume guard below still see it.
    config_dict["institution_search_languages"] = config.institution_search_languages
    # The GenAI-term roster is a module constant in discovery/query_builder.py,
    # not a config field, so asdict() above never saw it and the resume guard
    # had nothing to compare: a run could be resumed against an edited roster —
    # a different query surface, and so a different discovery instrument — with
    # nothing noticing. Recorded explicitly here for the same reason
    # institution_search_languages is, and guarded below.
    config_dict["genai_terms_roster_hash"] = genai_terms_roster_hash()
    # A Path is not JSON, and the overlay path alone is not the instrument: the
    # file it points at can be rebuilt under the same name after every run, which
    # is exactly what the e2e harvest step does. ``official_sites_hash`` is the
    # digest of the (uid, site) pairs this run would actually spend, computed in
    # :meth:`BypassMap.content_hash` and filled in by :func:`plan_run`; it is
    # what the resume guard compares, and it is deliberately insensitive to
    # overlay rows this run's confidence floor excludes.
    config_dict["official_sites_csv"] = (
        str(config.official_sites_csv) if config.official_sites_csv else None
    )
    config_dict["official_sites_hash"] = (
        official_sites_block.get("content_hash") if official_sites_block else None
    )
    # The chain-mode roster is a second instrument and needs its own fingerprint.
    # Until 2026-08-31 ``EVIDENCE_TERMS_BY_LANG`` held one English row, so the
    # manifest fingerprinted only ``GENAI_TERMS_BY_LANG`` -- which a chain run
    # never reads -- and nothing at all of the roster a chain run does read. With
    # 90 PI-signed terms that gap is the whole language instrument, so it is
    # recorded and guarded on exactly the same terms.
    config_dict["evidence_terms_roster_hash"] = evidence_terms_roster_hash()
    # Leg 1's roster is a third instrument (2026-09-01). Recorded from the day it
    # holds a single English row rather than from the day it holds 90, so that
    # the first signed suffix moves a fingerprint the manifest was already
    # writing down — the evidence roster's history is the argument for not
    # waiting: while it held one row the manifest fingerprinted a roster the run
    # never read, and the gap only became visible once the rows arrived.
    config_dict["domain_suffix_roster_hash"] = domain_suffix_roster_hash()
    # Language policy (2026-08-30). Two keys, for two different failure modes.
    #
    # ``language_policy_hash`` is the roster-hash argument one level up: the
    # signed mapping is a file in the tree, so a run resumed after an edit to
    # it is running a different language instrument than it launched with, and
    # the F7 guard can only see that if the policy has a fingerprint. The id
    # alone would not — an amended ``2026-08-30`` is still ``2026-08-30``.
    #
    # ``institution_search_languages`` is overwritten because under a policy the
    # run has no single answer and the derived property's value is the run-level
    # configuration, not what any row was searched in. Leaving ``"en"`` there
    # would let a reader compute "this run searched English only" off the
    # manifest of a run that issued 90 languages — the A7 misattribution, at the
    # run level. The replacement is deliberately not a language tag: nothing
    # should be able to parse it as one.
    if config.language_policy is None:
        config_dict["language_policy_hash"] = None
    else:
        config_dict["language_policy_hash"] = language_policy_hash(
            config.signed_language_policy
        )
        config_dict["institution_search_languages"] = (
            f"per-institution: language policy {config.language_policy}"
        )
    # Run mode (T-030). Left out while it holds the v2.5 default so a v2.5
    # snapshot -- and so the manifest and config_hash computed over it -- is the
    # same bytes as before the field existed; a v2.7 run records both keys.
    if config.pipeline_version == PIPELINE_V25 and not config.v27_not_production_ready_opt_in:
        del config_dict["pipeline_version"]
        del config_dict["v27_not_production_ready_opt_in"]
        config_dict.pop("v27_extractor_mode", None)  # PI ruling 134: a v2.5 snapshot is unchanged
    # v2.7 runtime settings (T-030, PI ruling 132 a): left out while unset, so no
    # earlier snapshot changes; set, the manifest records the settings the run's
    # instrument is bound from (before any 2.7 row).
    if config_dict.get("v27_runtime") is None:
        config_dict.pop("v27_runtime", None)
    return config_dict


def build_manifest(
    config: PresweepConfig,
    sample: list[dict[str, Any]],
    *,
    n_strata_observed: int | None = None,
    telemetry_block: dict[str, Any] | None = None,
    official_sites_block: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """The run manifest: planning state, plus the §4.1 telemetry block when given.

    One file, two readers, because Run API spec §4.1 names this exact path for the
    telemetry manifest and the planning manifest was already here. They compose
    rather than collide: ``config`` serves as both the planning snapshot and §4.1's
    config snapshot, and ``telemetry_block`` contributes the identity keys
    (``run_started_at``, ``code``, ``contract``, ``credentials``, …).

    ``telemetry_block=None`` — a direct ``run_presweep`` call, and every test that
    predates the Run API — produces the pre-spec manifest byte for byte. Telemetry
    arrives only through ``launch()``, which is what §4.1 says writes it.

    Note the ``config`` snapshot keeps the two derived values the resume guard
    compares (``institution_search_languages``, ``genai_terms_roster_hash``). The
    published fixture describes ``config`` as declared fields only; reality wins
    here, because moving those two out of ``config`` to satisfy the fixture would
    mean rewriting a load-bearing guard to satisfy a document. The backend stores
    the snapshot as ``jsonb`` (§5.2), so two extra keys cost the loader nothing —
    the fixture's *note* needs correcting, not this shape.
    """
    # The hash of what the overlay actually contributed goes inside ``config``,
    # so the resume guard and ``config_hash`` both reach it with the other
    # guarded keys. The full accounting — how many rows the confidence floor and
    # the shared-host filter excluded — sits beside ``config`` as
    # ``run_official_sites``, where a reader asking "what did this run spend"
    # finds it without parsing a hash.
    config_dict = config_snapshot(config, official_sites_block=official_sites_block)
    stages_planned = list(STAGES[: STAGES.index(config.stop_after) + 1])
    manifest: dict[str, Any] = {
        "run_id": config.run_id,
        "run_kind": "pre-sweep",
        # Storage layout marker (docs/storage-layout-v2.md §B2). Every reader
        # calls g3o.common.paths.require_layout on entry and refuses a tree
        # that does not declare this exact version — there is no dual-layout
        # read support.
        "layout_version": LAYOUT_VERSION,
        "run_date": _utc_today(),
        "run_timestamp": _utc_iso(),
        "run_model": config.model,
        # Request-side generation parameters pinned by the serializer (T1,
        # 2026-06-11). Recorded at plan time so the manifest states what every
        # LLM job in this run sends; the response side lands in
        # ``llm_provenance`` once stages fetch.
        "run_generation_parameters": {"reasoning_effort": DEFAULT_REASONING_EFFORT},
        "run_tool": "g3o.run.presweep",
        "config": config_dict,
        "n_institutions_drawn": len(sample),
        "n_strata_observed": n_strata_observed,
        "stages_planned": stages_planned,
        "institutions": [synth_institution_id(r) for r in sample],
        # Key layer (PI ruling 2026-08-14). The manifest carries the master's
        # institution_uid so Stage 7 can stamp it without the value ever
        # entering a prompt; read back by
        # :func:`g3o.common.paths.institution_uid_map`.
        INSTITUTION_UIDS_KEY: _institution_uids(sample),
        # Which egress Stage 4 left from (#90, 2026-08-26). Recorded at plan
        # time, next to the other identity keys rather than inside ``config``:
        # the proxy is an environment parameter like ``USER_AGENT`` and
        # ``RENDER_RECYCLE_AFTER``, so putting it in the config snapshot would
        # change ``config_hash`` for every run past and future to record
        # something no ``PresweepConfig`` field holds. Credentials never appear —
        # ``egress.describe()`` is mode, host:port, and a ``credentialed`` flag.
        # Guarded on resume below: a run whose egress changed halfway measured
        # two different instruments.
        "run_egress": egress.describe(),
    }
    # Only when the overlay was actually used. A key that is absent means "this
    # run ran the Stage 2 LLM path for every institution", which is what every
    # manifest written before 2026-08-30 means, and the resume guard tolerates
    # its absence for exactly that reason.
    if official_sites_block is not None:
        manifest["run_official_sites"] = official_sites_block
    if telemetry_block:
        manifest.update(telemetry_block)
    return manifest


def _write_manifest_atomic(path: Path, manifest: dict[str, Any]) -> None:
    """Temp file + ``os.replace`` — the ``run_state`` pattern (§4.1).

    The temp name carries pid and thread id so two writers never collide on it
    before either replace lands, matching the cache writers this repo already
    hardened for concurrency.
    """
    payload = json.dumps(manifest, ensure_ascii=False, indent=2)
    tmp = path.with_name(f"{path.name}.tmp.{os.getpid()}.{threading.get_ident()}")
    tmp.write_text(payload, encoding="utf-8")
    os.replace(tmp, path)


#: Manifest key of a v2.7 run's mode and bound instrument (T-030). Absent on a
#: v2.5 run, whose manifest is unchanged.
RUN_PIPELINE_KEY = "run_pipeline"


def record_run_pipeline(run_dir: Path, *, pipeline_version: str, instrument_id: str) -> dict[str, Any]:
    """Record a v2.7 run's mode and bound instrument id in ``manifest.json``.

    Written after :func:`g3o.run.presweep.instrument_binding.bind_runtime` (the
    first point the instrument id is known) and the per-page provider build, and
    before any v2.7 stage runs. Refused unless the manifest's own config records
    ``pipeline_version="v2.7"``, so a v2.5 run directory never gets a 2.7 block.
    Also sets the existing ``storage_contract.codebook_release`` to ``"2.7"``,
    which is what :func:`g3o.persist.writer.write_run_csvs` reads to treat the
    run's Stage 6 outputs as 2.7 storage. A manifest that already records a
    different instrument or contract is refused (a resume under another setup).
    """
    path = run_dir / "manifest.json"
    manifest = json.loads(path.read_text(encoding="utf-8"))
    recorded_mode = (manifest.get("config") or {}).get("pipeline_version")
    if recorded_mode != PIPELINE_V27 or pipeline_version != PIPELINE_V27:
        raise ValueError(
            f"{RUN_PIPELINE_KEY} is recorded only on a v2.7 run: the manifest's config records "
            f"pipeline_version={recorded_mode!r}, the caller {pipeline_version!r}"
        )
    block = {"pipeline_version": pipeline_version, "instrument_id": instrument_id}
    previous = manifest.get(RUN_PIPELINE_KEY)
    if previous is not None and previous != block:
        raise ValueError(
            f"manifest records {RUN_PIPELINE_KEY}={previous!r}, this run binds {block!r}"
        )
    contract = manifest.get("storage_contract")
    if contract is not None and contract.get("codebook_release") != "2.7":
        raise ValueError(f"manifest records storage_contract={contract!r}, not codebook release 2.7")
    manifest[RUN_PIPELINE_KEY] = block
    manifest["storage_contract"] = {**(contract or {}), "codebook_release": "2.7"}
    _write_manifest_atomic(path, manifest)
    return block


#: Manifest key of a v2.7 session's procedural worker counts (``G3O_V27_INPUT_WORKERS``,
#: ``G3O_V27_PERPAGE_WORKERS``). Outside ``config`` (so not in ``config_hash`` or the resume
#: guard) and outside ``run_pipeline`` (so not in the instrument binding); a resume may run under
#: other values, and the manifest rewrite on resume drops the key until this session records its own.
V27_PARALLELISM_KEY = "v27_parallelism"


def record_v27_parallelism(run_dir: Path, *, input_workers: int, perpage_workers: int) -> dict[str, int]:
    """Record this session's effective v2.7 worker counts in ``manifest.json`` (procedural only)."""
    path = run_dir / "manifest.json"
    manifest = json.loads(path.read_text(encoding="utf-8"))
    block = {"input_workers": input_workers, "perpage_workers": perpage_workers}
    manifest[V27_PARALLELISM_KEY] = block
    _write_manifest_atomic(path, manifest)
    return block


def write_run_layout(
    config: PresweepConfig,
    sample: list[dict[str, Any]],
    *,
    manifest: dict[str, Any],
) -> Path:
    """Create ``runs/<run_id>/`` with manifest + per-institution dirs.

    Institution dirs are sharded under ``institutions/<shard>/`` (storage
    layout v2, ``docs/storage-layout-v2.md`` §B1); the shard level is created
    on demand by :func:`g3o.common.paths.institution_dir` + ``parents=True``.

    Idempotent: existing directories are preserved; ``manifest.json`` is
    rewritten. ``inputs/`` is never touched.

    Two changes the Run API brought here (spec §4.1). The write is **atomic**
    (temp file + ``os.replace``), because the manifest is now the record a run is
    ingested from and a half-written one after a crash would be an uningestable
    run rather than a re-plannable one. And a resume **preserves the launching
    run's identity**: before this, every invocation refreshed ``run_timestamp``,
    so a resumed run reported the resume moment as its start — and
    ``run_started_at`` is authoritative for wave classification (§5.5), so that
    would have filed a resumed run into whichever window the resume fell in.
    """
    run_dir = config.runs_dir / config.run_id
    run_dir.mkdir(parents=True, exist_ok=True)
    manifest_path = run_dir / "manifest.json"
    if manifest_path.exists():
        try:
            existing = json.loads(manifest_path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            existing = {}
        if existing.get("manifest_schema_version"):
            manifest = preserve_identity(existing, manifest)
    _write_manifest_atomic(manifest_path, manifest)
    for row in sample:
        institution = institution_record(row)
        # Add institution_search_languages to the record before writing.
        # This is a derived property from the config, not the master CSV row,
        # but Stage 6 needs it when reading institution.json back.
        if config.language_policy:
            institution["institution_search_languages"] = config.institution_search_languages_for(institution)
        else:
            institution["institution_search_languages"] = config.institution_search_languages
        inst_dir = institution_dir(run_dir, institution["institution_id"])
        inst_dir.mkdir(parents=True, exist_ok=True)
        (inst_dir / "institution.json").write_text(
            json.dumps(institution, ensure_ascii=False, indent=2), encoding="utf-8"
        )
    if config.dry_run:
        (run_dir / "_DRY_RUN.txt").write_text(
            "Dry-run: no live submits performed.\n"
            f"Stages planned: {', '.join(manifest['stages_planned'])}\n"
            f"To execute live (rerun with --execute):\n"
            f"  g3o presweep --execute --run-id {config.run_id} "
            f"--sample-size {config.sample_size} --seed {config.seed}\n",
            encoding="utf-8",
        )
    return run_dir


@dataclass
class RunPlan:
    """The pre-run plan: sample drawn, manifest written, per-institution dirs created."""

    run_dir: Path
    sample: list[dict[str, Any]] = field(default_factory=list)
    manifest: dict[str, Any] = field(default_factory=dict)


# Config fields whose change between the original launch and a resume would make
# the on-disk artifacts and ``_state/`` inconsistent with a fresh projection
# (review F7). The drawn institution list already captures master-CSV drift and
# sample/seed/stratification changes; these cover the job-semantics args that do
# not alter the sample but would still diverge a resumed run.
_GUARDED_CONFIG_KEYS: tuple[str, ...] = (
    "master_csv",
    "sample_size",
    "seed",
    "stratification",
    "stratify_keys",
    "discovery_languages",
    "discovery_results_per_query",
    "institution_search_languages",
    # Chain-mode query surface (added 2026-08-02). These were written to the
    # manifest by ``asdict`` from the day the chain shipped but never compared,
    # so a run started in ``chain`` could be resumed in ``legacy`` — a
    # different instrument, different credit cost, and a silently mixed run —
    # without the F7 guard noticing. ``discovery_evidence_terms`` decides which
    # token every leg-2 query carries, which is the same class of methodology
    # surface as the roster A4 covers.
    "discovery_mode",
    "discovery_evidence_term",
    "discovery_evidence_terms",
    # Language policy (added 2026-08-30). The id names which signed mapping ran;
    # the hash catches an edit to that mapping under an unchanged id. Both are
    # the same class of surface as the roster hash beside them — they decide
    # which languages every leg-2 query of every institution is issued in.
    "language_policy",
    "language_policy_hash",
    "discovery_domain_quote_name",
    # Leg 1 goes multilingual (added 2026-09-01). The same class of surface as
    # ``discovery_mode`` beside it, and for a sharper reason: it decides how many
    # queries leg 1 issues per institution and in which languages, so a run
    # started with it off and resumed with it on has two domain-discovery
    # instruments in one artifact and no column saying which institutions got
    # which. Deliberately **not** absent-tolerated: unlike the roster hashes, a
    # manifest lacking this key predates the flag and therefore ran with it off,
    # which ``asdict`` records as ``False`` on every new manifest — so a missing
    # key can only come from a hand-edited manifest.
    "discovery_leg1_multilingual",
    # The open evidence leg (2026-09-03), guarded on the same reasoning as the
    # flag above: a run that started without it and resumed with it has two
    # evidence instruments in one artifact tree. Not absent-tolerated either —
    # ``asdict`` writes ``False`` on every manifest since the field existed.
    "discovery_evidence_open",
    "serper_autocorrect",
    "model",
    # Per-stage model overrides (jev integration, 2026-09-20). Same class as
    # ``model`` beside it: a run started on jev-1.13.0 for Stage 2 and resumed
    # with --classify-official-site-model gpt-5-nano would mix instruments
    # across the resume — the exact failure this guard exists to prevent.
    "classify_official_site_model",
    "classify_triage_model",
    "extract_model",
    "validate_model",
    # Spending the official-site overlay (2026-08-30). Guarded for the same
    # reason ``discovery_mode`` is: an institution decorated with
    # ``official_site_url`` skips the Stage 2 LLM path entirely, so a run
    # resumed against a different overlay — or against none — would classify
    # half its institutions one way and half the other and call the result one
    # measurement. The *hash* is guarded rather than the path because the e2e
    # harvest rebuilds the file under the same name after every run; the path
    # is guarded too, because pointing at a different file is a change worth
    # refusing even when the two happen to agree.
    "official_sites_csv",
    "official_sites_hash",
    "official_sites_min_confidence",
    "official_sites_require_unshared_host",
    # Scrape/extract job semantics (added 2026-08-04). Same class of gap as the
    # chain keys above: written to the manifest by ``asdict`` since they
    # shipped, never compared. Flipping any of them across a resume leaves the
    # artifacts already on disk inconsistent with a fresh projection — the cap
    # pair decides how much of a page the extractor ever sees and which end
    # survives, ``empty_page_min_chars`` decides what was dropped as empty, and
    # the three scrape knobs decide which URLs were fetched at all and under
    # what politeness regime.
    "empty_page_min_chars",
    "extract_text_cap_chars",
    "extract_text_cap_rule",
    "scrape_respect_robots",
    "scrape_host_delay_seconds",
    "scrape_render_on_download_failure",
    # Web Unlocker escalation (2026-09-17). Same class as the render fallback
    # flag beside it: decides which URLs were fetched at all (the unlocker
    # recovers pages the default path refused), so a resume under a different
    # setting would pair a page fetched through the unlocker with a stale
    # ``scrape_failed`` row for the same URL from the pass before.
    "scrape_unlocker_on_block",
    "scrape_unlocker_on_empty",
    # Issue #96. Same class as the three above — it decides which URLs were
    # fetched at all. Guarded specifically because raising it across a resume
    # produces an institution that holds both a page and a stale
    # ``crawl_delay_exceeded`` row for the same URL, and the ledger is
    # append-only, so that institution reports PROCESSING_FAILED for the rest
    # of the run's life with no way to tell it from a real one.
    "scrape_max_institution_seconds",
    # Circuit breaker (2026-09-06). Same class again: it decides which URLs
    # were fetched at all, and a resume under a different threshold would
    # pair a page with a stale ``host_unreachable`` row for the same URL.
    "scrape_host_failure_threshold",
    # Roster fingerprint (A4) — see build_manifest. Not a dataclass field; the
    # manifest carries it because the guard needs something to compare.
    "genai_terms_roster_hash",
    # The chain-mode roster's fingerprint, guarded for the same reason (2026-08-31).
    "evidence_terms_roster_hash",
    # Leg 1's suffix roster, guarded for the same reason again (2026-09-01): once
    # it carries more than the English row it *is* the domain-discovery
    # instrument, and leg 1 is the leg that decides whether leg 2 runs at all.
    "domain_suffix_roster_hash",
)

# Guarded keys whose *absence* from the on-disk manifest is tolerated: a run
# launched before the key existed cannot carry it, so it is compared only when
# recorded. This is the same concession
# :func:`_assert_manifest_matches_on_resume` already makes for
# ``run_generation_parameters``; a key that is recorded and differs still
# aborts.
#
# Membership is a resume-semantics decision, not a refactor (PI, 2026-08-04):
# it trades one unchecked field on pre-existing runs against forcing a fresh
# launch, and the alternative quietly pressures operators into hand-editing
# manifests — strictly worse, because that defeats every other key too.
# Deliberately does **not** cover the chain keys above: those stay strict, so a
# manifest predating the chain still refuses to resume rather than let a mode
# flip through unchecked.
#
# What it buys *today* is nothing, and that is worth stating so the next person
# does not over-read it (verified 2026-08-05, review session). ``build_manifest``
# writes ``layout_version`` and this key together, so the only manifest lacking
# the roster hash also lacks the layout marker — and ``require_layout`` refuses
# that tree a few lines later in ``run_presweep`` regardless. Without the
# tolerance the same run still cannot proceed; only which line reports the
# refusal changes. The one manifest where it is load-bearing is a run launched
# off an unmerged storage-v2 phase branch and resumed after the merge, and no
# such run exists. It is kept as the precedent mechanism for the *next* guarded
# key added to a manifest that predates it (the key-contract work adds several),
# not as protection for this one.
#
# ``scrape_max_institution_seconds`` (issue #96, 2026-08-26) is the first key to
# use this mechanism for what the paragraph above describes: it is guarded, and
# every manifest written before it existed lacks it, including the published run
# ``r20260824T215623Z-bb4e``. Tolerating its absence lets such a run resume; a
# manifest that *does* record it and differs still aborts.
#
# The four ``official_sites_*`` keys (2026-08-30) use it for the same reason:
# every manifest written before that date lacks all four, including the
# published run ``r20260829T121145Z-233a``, and such a run must still be
# resumable. A manifest that *does* record them and differs still aborts — and
# since the default is "no overlay", a resume that silently started spending one
# is exactly what the guard now catches.
_ABSENT_TOLERATED_CONFIG_KEYS: frozenset[str] = frozenset(
    {
        "genai_terms_roster_hash",
        "scrape_max_institution_seconds",
        "official_sites_csv",
        "official_sites_hash",
        "official_sites_min_confidence",
        "official_sites_require_unshared_host",
        # Every manifest written before 2026-09-06 lacks the breaker threshold,
        # and every one of those runs attempted every kept URL by construction.
        "scrape_host_failure_threshold",
        # Every manifest written before 2026-08-31 lacks this key, including the
        # published runs; tolerating its absence lets them resume, and a manifest
        # that does record it and differs still aborts.
        "evidence_terms_roster_hash",
        # Same concession, one day later: every manifest written before
        # 2026-09-01 lacks the leg-1 suffix hash, and every one of those runs
        # issued the English suffix by construction, so refusing to resume them
        # would be a cost with no safety gain.
        "domain_suffix_roster_hash",
        # Every manifest written before 2026-09-17 lacks the two unlocker
        # flags, and every one of those runs fetched every refused URL without
        # unlocker escalation. Tolerating their absence lets such runs resume;
        # a manifest that does record them and differs still aborts.
        #
        # Narrowed (2026-09-17): the tolerance is unconditional *unless* this
        # run activates the unlocker overlay. A manifest predating the flags
        # resumed with ``scrape_unlocker_on_block=True`` currently would
        # proceed silently: pages recovered via the unlocker pair with stale
        # ``scrape_failed`` rows from the first pass — the exact failure the
        # guarded-key comment at planning.py:390-394 says the guard exists to
        # prevent. Mirrors the ``official_sites_*`` narrowing below.
        "scrape_unlocker_on_block",
        "scrape_unlocker_on_empty",
    }
)


def _assert_manifest_matches_on_resume(
    run_dir: Path, new_manifest: dict[str, Any]
) -> None:
    """Abort a resume whose fresh projection diverges from the on-disk manifest.

    Resume is signalled by the presence of ``_state/`` (review F7). Before
    :func:`write_run_layout` overwrites ``manifest.json`` and every
    ``institution.json``, compare the freshly drawn institution list and the
    guarded config fields against the existing manifest; on any mismatch raise
    with a readable diff (master CSV drifted — WS3 round 2 actively appends rows
    — or CLI args differ). A fresh run (no ``_state/``) and the seeded dry-run
    layout (manifest present, no ``_state/``) are unaffected: the guard is a
    no-op when ``_state/`` is absent.
    """
    if not state_dir(run_dir).exists():
        return  # fresh run or seeded dry-run layout — nothing to guard
    existing_path = run_dir / "manifest.json"
    if not existing_path.exists():
        return  # state without a manifest is anomalous; nothing to compare
    existing = json.loads(existing_path.read_text(encoding="utf-8"))
    diffs: list[str] = []
    if existing.get("institutions") != new_manifest["institutions"]:
        old_set = set(existing.get("institutions", []))
        new_set = set(new_manifest["institutions"])
        removed = sorted(old_set - new_set)
        added = sorted(new_set - old_set)
        diffs.append(
            f"institution sample changed: n {len(old_set)}→{len(new_set)}, "
            f"{len(removed)} removed, {len(added)} added "
            f"(e.g. removed={removed[:3]}, added={added[:3]})"
        )
    old_cfg = existing.get("config", {})
    new_cfg = new_manifest["config"]
    # Absence is only tolerable when the absent key would have been inert. A
    # manifest predating the overlay keys is fine to resume *as long as this run
    # is not spending an overlay either* — otherwise the tolerance would let a
    # resume silently start bypassing Stage 2 for part of a run that classified
    # the rest of it with the LLM, which is the exact mixed-instrument failure
    # the guard exists to prevent.
    official_sites_active = bool(new_cfg.get("official_sites_csv"))
    # Same narrowing for the unlocker flags: a manifest predating them is fine
    # to resume *as long as this run is not activating the unlocker either*.
    # Otherwise the tolerance would let a resume silently escalate refused
    # fetches through the unlocker, pairing recovered pages with stale
    # ``scrape_failed`` rows from the first pass — the exact mixed-instrument
    # failure the guard exists to prevent. Gate on the config flags, not
    # ``unlocker_mod.enabled()`` (env): matches the official_sites precedent,
    # which checks config, not environment. Corner case: flags on + token
    # absent is inert but still refused; conservative and cheap.
    unlocker_active = bool(
        new_cfg.get("scrape_unlocker_on_block")
        or new_cfg.get("scrape_unlocker_on_empty")
    )
    # Run mode (T-030): an absent key is the v2.5 default (the snapshot leaves it
    # out), so a v2.5 run resumed as v2.7, or the reverse, is refused here: its
    # pages would be coded by two different pipelines.
    old_mode = old_cfg.get("pipeline_version", PIPELINE_V25)
    new_mode = new_cfg.get("pipeline_version", PIPELINE_V25)
    if old_mode != new_mode:
        diffs.append(
            f"config.pipeline_version: {old_mode!r} (manifest) != {new_mode!r} (this run)"
        )
    # v2.7 runtime settings (T-030): an absent key is unset. A resume that changes
    # them would code one run's pages under two instruments, so it is refused.
    if old_cfg.get("v27_runtime") != new_cfg.get("v27_runtime"):
        diffs.append(
            f"config.v27_runtime: {old_cfg.get('v27_runtime')!r} (manifest) != "
            f"{new_cfg.get('v27_runtime')!r} (this run)"
        )
    # Extractor batch mode (PI ruling 134): a resume keeps the run's mode. A v2.7
    # manifest without the key predates the batch modes and ran every extractor
    # call live, so it reads as ``no_batch`` (a new run's default, ``mix``, would
    # otherwise start batching mid-run); resume it with ``no_batch``.
    if old_mode == new_mode == PIPELINE_V27:
        old_x = old_cfg.get("v27_extractor_mode", "no_batch")
        new_x = new_cfg.get("v27_extractor_mode", "no_batch")
        if old_x != new_x:
            diffs.append(
                f"config.v27_extractor_mode: {old_x!r} (manifest"
                f"{'' if 'v27_extractor_mode' in old_cfg else ', absent: predates the batch modes'})"
                f" != {new_x!r} (this run)"
            )
    for key in _GUARDED_CONFIG_KEYS:
        if key not in old_cfg and key in _ABSENT_TOLERATED_CONFIG_KEYS:
            if key.startswith("official_sites") and official_sites_active:
                diffs.append(
                    f"config.{key}: absent (manifest predates the official-site "
                    f"overlay) != {new_cfg.get(key)!r} (this run). Resuming a run "
                    "that classified with Stage 2 into one that bypasses it would "
                    "mix two instruments in one measurement."
                )
            elif key.startswith("scrape_unlocker") and unlocker_active:
                diffs.append(
                    f"config.{key}: absent (manifest predates the unlocker) != "
                    f"{new_cfg.get(key)!r} (this run). Resuming a run that "
                    "scraped without the unlocker into one that escalates "
                    "refused fetches through it would mix two instruments in "
                    "one measurement."
                )
            continue  # manifest predates the key — nothing to compare
        if old_cfg.get(key) != new_cfg.get(key):
            diffs.append(
                f"config.{key}: {old_cfg.get(key)!r} (manifest) "
                f"!= {new_cfg.get(key)!r} (this run)"
            )
    # Pinned generation parameters are part of run identity (T1): a resume on
    # code whose pin differs from the original launch would mix generation
    # regimes within one run. Only compared when the original manifest recorded
    # them (manifests written before 2026-06-11 did not).
    old_gen = existing.get("run_generation_parameters")
    new_gen = new_manifest.get("run_generation_parameters")
    if old_gen is not None and old_gen != new_gen:
        diffs.append(
            f"run_generation_parameters: {old_gen!r} (manifest) "
            f"!= {new_gen!r} (this run)"
        )
    # Egress is run identity for the same reason the generation parameters are
    # (#90): the measured recovery from changing it is ~76% of the
    # all-fetch-failed population, so a run that scraped half its institutions
    # direct and half through a proxy has two different scrape instruments in one
    # artifact and no column saying which. Absent-tolerated on the same
    # precedent as ``genai_terms_roster_hash``: manifests written before
    # 2026-08-26 have no ``run_egress``, and refusing to resume them would be a
    # cost with no safety gain, since every one of them predates the proxy
    # existing and so ran direct by construction.
    #
    # Shape change (2026-09-17): ``describe()`` gained ``unlocker_configured``
    # when the Web Unlocker shipped. Every manifest written between #90
    # (2026-08-26) and 2026-09-17 carries a 3-key ``run_egress``; after the
    # merge, ``build_manifest`` emits 4 keys. A strict dict compare would
    # refuse every in-flight run from that window even with identical env and
    # CLI args. Tolerate the absent key as ``False``: an old manifest lacking
    # the key ran with the unlocker off (it did not exist), so a new manifest
    # with ``unlocker_configured: False`` is the same instrument. A new
    # manifest with ``unlocker_configured: True`` is tolerated only because
    # the absent-tolerance narrowing below (A2) refuses the flags-on case —
    # A1 and A2 land together. If the old manifest *records* the key and it
    # differs (e.g. ``False`` → ``True``), the unlocker started firing mid-run,
    # which is a real instrument change and still aborts.
    old_egress = existing.get("run_egress")
    new_egress = new_manifest.get("run_egress")
    if old_egress is not None and old_egress != new_egress:
        # Copy before mutating so the on-disk manifest is not rewritten.
        old_egress_copy = dict(old_egress)
        new_egress_copy = dict(new_egress) if new_egress is not None else {}
        if "unlocker_configured" not in old_egress_copy:
            old_egress_copy.setdefault("unlocker_configured", False)
        if old_egress_copy != new_egress_copy:
            diffs.append(
                f"run_egress: {old_egress!r} (manifest) != {new_egress!r} (this run)"
            )
    if diffs:
        raise RuntimeError(
            "Resume aborted: _state/ is present under "
            f"{state_dir(run_dir)} but the freshly drawn run does not match the "
            "existing manifest.json. This usually means the master CSV drifted "
            "(WS3 round-2 appends rows) or the CLI args differ from the original "
            "launch. Investigate and resolve before retrying:\n  - "
            + "\n  - ".join(diffs)
        )


def _extract_jev_response_models(run_dir: Path, stage: str) -> set[str]:
    """Scan per-institution artifacts for a jev stage and collect response_model values.

    jev stages record response_model in each artifact (2_official_site.json,
    3_triage.json, 6_validate.json). This helper reads up to 10 artifacts to
    find the model id(s) that actually answered.
    """
    import glob

    artifact_names = {
        "classify_official_site": "2_official_site.json",
        "classify_triage": "3_triage.json",
        "validate": "6_validate.json",
    }
    artifact_name = artifact_names.get(stage)
    if not artifact_name:
        return set()

    models: set[str] = set()
    # Scan institutions in shard dirs (e.g., institutions/00/INST-*/2_official_site.json)
    pattern = str(run_dir / "institutions" / "*" / "*" / artifact_name)
    count = 0
    for path in glob.glob(pattern):
        try:
            data = json.loads(Path(path).read_text(encoding="utf-8"))
            model = data.get("response_model")
            if model:
                models.add(model)
            count += 1
            if count >= 10:
                break
        except Exception:
            continue
    return models

def update_manifest_llm_provenance(run_dir: Path) -> dict[str, Any]:
    """Fold response-side LLM provenance from stage state files into the manifest.

    T1 reproducibility floor (2026-06-11): the chunk entries written by
    :func:`g3o.common.run_state.run_chunked_stage` record, per fetched chunk,
    the versioned model id(s) and ``system_fingerprint``(s) the server actually
    answered with, plus the batch ids. This helper aggregates them per stage —
    reading both the active ``_state/{stage}.json`` files (stages interrupted
    mid-flight) and the terminal ``.done/{stage}.json`` markers — and rewrites
    ``manifest.json`` atomically with an ``llm_provenance`` block. The state
    files remain the ground truth; the manifest block is a derived view so the
    run's reproducibility record lives in one researcher-visible artifact.

    Returns the block. No-op returning ``{}`` when there is no manifest or no
    batch-bearing state (dry runs, discovery-only runs).
    """
    manifest_path = run_dir / "manifest.json"
    if not manifest_path.exists():
        return {}
    provenance: dict[str, Any] = {}
    candidates: list[Path] = []
    for directory in (state_dir(run_dir), done_dir(run_dir)):
        if directory.is_dir():
            candidates.extend(sorted(directory.glob("*.json")))
    for path in candidates:
        payload = json.loads(path.read_text(encoding="utf-8"))
        stage = payload.get("stage")
        chunks = payload.get("chunks")
        no_batch = payload.get("no_batch", False)
        if not stage:
            continue

        # jev stages: no_batch=True, extract response_model from artifacts
        if no_batch and not chunks:
            models = _extract_jev_response_models(run_dir, stage)
            if models:
                provenance[stage] = {
                    "request_model": payload.get("model", "jev-1.13.0"),
                    "response_models": sorted(models),
                    "system_fingerprints": [],
                    "batch_ids": [],
                    "n_chunks_planned": 0,
                    "n_chunks_fetched": 0,
                    "jev": True,
                }
            continue

        if not isinstance(chunks, dict):
            continue  # no-batch done markers carry no provenance
        models: set[str] = set()
        fingerprints: set[str] = set()
        batch_ids: list[str] = []
        n_fetched = 0
        for _, entry in sorted(chunks.items(), key=lambda kv: int(kv[0])):
            if entry.get("batch_id"):
                batch_ids.append(entry["batch_id"])
            if entry.get("fetched_at"):
                n_fetched += 1
            models.update(entry.get("response_models") or [])
            fingerprints.update(entry.get("system_fingerprints") or [])
        # A stage present in both _state/ and .done/ (crash between the done
        # write and the state unlink) resolves to the .done copy: done_dir is
        # scanned second and overwrites the entry.
        provenance[stage] = {
            "request_model": payload.get("model"),
            "response_models": sorted(models),
            "system_fingerprints": sorted(fingerprints),
            "batch_ids": batch_ids,
            "n_chunks_planned": len(chunks),
            "n_chunks_fetched": n_fetched,
        }
    if not provenance:
        return {}
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["llm_provenance"] = provenance

    # Update model_ids to reflect all models actually used (from provenance)
    all_models: set[str] = set()
    for stage_data in provenance.values():
        all_models.update(stage_data.get("response_models", []))
    if all_models:
        manifest["model_ids"] = {
            "requested": manifest.get("model_ids", {}).get("requested", {}),
            "response": sorted(all_models),
        }

    tmp = manifest_path.with_name(manifest_path.name + ".tmp")
    tmp.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    os.replace(tmp, manifest_path)
    return provenance


def _apply_official_sites(
    config: PresweepConfig, sample: list[dict[str, Any]]
) -> dict[str, Any] | None:
    """Decorate ``sample`` from the overlay, or ``None`` when none is configured.

    Returns the manifest block, which always records how many sites were
    *applied* alongside how many were eligible. The two differ whenever the
    overlay covers institutions this draw did not take, which is the normal case
    — the overlay is cumulative across runs and the sample is not.
    """
    if config.official_sites_csv is None:
        return None
    bypass = load_bypass_map(
        config.official_sites_csv,
        min_confidence=config.official_sites_min_confidence,
        require_unshared_site_host=config.official_sites_require_unshared_host,
    )
    applied = apply_to_rows(sample, bypass)
    block = bypass.manifest_block()
    block["applied_to_sample"] = applied
    block["sample_size"] = len(sample)
    return block


def plan_run(
    config: PresweepConfig, *, telemetry: Any | None = None
) -> RunPlan:
    """Read master, draw sample, write manifest + per-institution dirs. No live calls.

    On resume (``_state/`` present) the freshly drawn sample + guarded config are
    checked against the existing manifest *before* anything is overwritten
    (review F7); a mismatch aborts with a diff.
    """
    # Before the master read, because this is the cheapest possible failure and
    # a misconfigured egress is the most expensive one to discover late (#90,
    # 2026-08-27): a proxy URL requests cannot parse does not stop a run, it
    # fails every fetch individually, so the run completes and reports a
    # collapsed yield that looks like the network rather than like a typo.
    # No-op when no proxy is set, which is the default and the common case.
    egress.validate()
    rows = list(_read_master(config.master_csv))
    if not rows:
        raise RuntimeError(f"master CSV is empty: {config.master_csv}")
    n_strata_observed = len(
        {tuple(r.get(k, "") for k in config.stratify_keys) for r in rows}
    )
    sample = stratified_sample(
        rows,
        sample_size=config.sample_size,
        seed=config.seed,
        stratify_keys=config.stratify_keys,
    )
    # After the draw, never before: decorating the whole master would be 719,588
    # dictionary writes to change 12,000 of them, and — more importantly — the
    # draw must not be able to depend on the overlay. A sample that varied with
    # which sites had been discovered would make the frame a function of the
    # instrument, and every rate measured on it uninterpretable.
    official_sites_block = _apply_official_sites(config, sample)
    # The §4.1 telemetry block needs the drawn sample (for the master build id)
    # and the config snapshot (for config_hash), so it is built here, between the
    # draw and the write — still before any spend, which is what §4.1 requires.
    telemetry_block = None
    if telemetry is not None and telemetry.enabled:
        telemetry_block = telemetry.manifest_block_for(
            config, sample,
            config_snapshot=config_snapshot(
                config, official_sites_block=official_sites_block
            ),
        )
    manifest = build_manifest(
        config, sample,
        n_strata_observed=n_strata_observed,
        telemetry_block=telemetry_block,
        official_sites_block=official_sites_block,
    )
    _assert_manifest_matches_on_resume(config.runs_dir / config.run_id, manifest)
    run_dir = write_run_layout(config, sample, manifest=manifest)
    return RunPlan(run_dir=run_dir, sample=sample, manifest=manifest)
