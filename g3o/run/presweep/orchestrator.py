"""End-to-end pre-sweep orchestration: live-key gate + stage dispatch."""

from __future__ import annotations

import ctypes
import gc
import json
import logging
import sys
from collections.abc import Callable, Iterable, Iterator, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from g3o.common import attrition, spend_meter
from g3o.common.cost_monitor import (
    BudgetExceededError,
    CostMonitor,
    ProjectedBudgetExceededError,
)
from g3o.common.credentials import Credentials, ResolvedCredentials, resolve
from g3o.common.institution_report import write_institution_report
from g3o.common.paths import require_layout
from g3o.common.run_state import state_dir
from g3o.discovery.serper_client import SerperOptions, set_live_mode
from g3o.report.run_summary import render_run_summary_text, write_run_summary
from g3o.run.presweep.config import (
    PIPELINE_V27,
    V27_PRICED_STAGES,
    PresweepConfig,
    refuse_v27_budget_settings,
)
from g3o.run.presweep.planning import (
    plan_run,
    record_run_pipeline,
    record_v27_parallelism,
    update_manifest_llm_provenance,
)
from g3o.run.presweep.records import institution_record
from g3o.run.presweep.stage_classify import (
    STAGE_2_FALLBACK,
    _run_classify_official_site,
    _run_classify_official_site_fallback,
    _run_classify_triage,
)
from g3o.run.presweep.stage_discovery import (
    STAGE_1A_FALLBACK,
    STAGE_1D,
    _run_discovery_evidence_open,
    _run_discovery_general,
    _run_discovery_general_fallback,
    _run_discovery_site_restricted,
)
from g3o.run.presweep.stage_extract import _run_extract
from g3o.run.presweep.stage_filter import _run_filter_eligibility
from g3o.run.presweep.stage_scrape import _run_scrape
from g3o.run.presweep.stage_validate import _run_validate
from g3o.run.telemetry import NO_TELEMETRY, RunTelemetry

logger = logging.getLogger(__name__)

# LLM stages that have cost monitoring (in execution order). The Stage 2
# fallback pass is a sub-step, not a roster stage, but it spends like one.
_LLM_STAGES: tuple[str, ...] = (
    "classify_official_site",
    STAGE_2_FALLBACK,
    "classify_triage",
    "extract",
    "validate",
)

# Projection checks: after each stage completes, check projection before the next stage.
# Maps a stage to the set of stop_after values that skip the projection check
# (because the run would end before the next LLM stage anyway).
# Note: The stage itself is not included because if stop_after == stage, we return
# before reaching the projection check.
_PROJECTION_SKIP_AFTER: dict[str, frozenset[str]] = {
    "classify_official_site": frozenset({"discovery_general"}),
    "classify_triage": frozenset({"classify_official_site", "discovery_general", "discovery_site_restricted", "filter_eligibility"}),
    "extract": frozenset({"scrape"}),
}


# ---------------------------------------------------------------------------
# Resume semantics (Session E, 2026-05-09; chunked Session F.1, 2026-06-10):
#
# Each ``_run_*`` runner is state-aware (Q7=c — auto-inferred from disk):
#
# 1. ``is_done(run_dir, stage)`` → reconstruct the runner's return dict from
#    per-institution artifacts on disk and skip the stage entirely (Q3=e2).
# 2. Active state file present (LLM stages only) → the chunk plan in the
#    state file is canonical (Q4=ii): fetched chunks are skipped, in-flight
#    chunks rejoin polling, not-yet-submitted chunks reconcile-then-submit.
#    All of this lives in ``g3o.common.run_state.run_chunked_stage``; the
#    runners just build the deterministic job list and a persist callback.
# 3. No state, no done marker → fresh run; deterministic stages also support
#    per-artifact skip-if-exists for partial-recovery without a ``.done`` marker.
#
# Failed/cancelled/expired batches do NOT auto-resubmit (Q3=d). The active
# state file remains and the orchestrator raises with the path to the file.
# ---------------------------------------------------------------------------


# Why ``del`` alone did not keep r20261023T134656Z-be8a flat (92,000
# institutions, resumed 2026-10-27): twelve hours into Stage 4 the main process
# still held ~2.2 GB RSS + ~6.7 GB swap, after #128's del. CPython's small-object
# allocator hands memory back to the OS one 1 MiB arena at a time, and only once
# every object in the arena is dead. Objects that outlive a large transient —
# the sampled master rows outliving the 719,588-row master read, the triage URL
# lists outliving the 2.6M discovery/filter records they were picked from — are
# scattered through its arenas, so each arena keeps one survivor and none is
# returned. Copying a survivor while the transient is alive does not help: the
# copy lands in the same partly-used pools. Serialising it to one string, freeing
# both, and parsing it back puts it in fresh, dense arenas.


def _json_exact(obj: Any) -> bool:
    """True when a JSON round trip gives back an equal object of the same types.

    Dicts with str keys, lists, str, int, float, bool and None. Anything else —
    a tuple, or the ``None`` key ``csv.DictReader`` uses for a row's surplus
    fields — would come back changed, so the caller keeps the original.
    """
    stack = [obj]
    while stack:
        item = stack.pop()
        if item is None or type(item) in (str, int, float, bool):
            continue
        if type(item) is list:
            stack.extend(item)
        elif type(item) is dict:
            for key, value in item.items():
                if type(key) is not str:
                    return False
                stack.append(value)
        else:
            return False
    return True


def _compact_blob(obj: Any) -> str | None:
    """``obj`` as one JSON string to re-parse after the transient is freed, or None."""
    if not _json_exact(obj):
        return None
    return json.dumps(obj, ensure_ascii=False)


def _return_freed_memory() -> None:
    """Collect, then ask glibc to hand free heap pages back to the OS.

    Freed objects larger than CPython's 512-byte small-object limit (record
    lists, dict tables, page and artifact strings) live on the glibc heap, which
    only shrinks from the top on its own; ``malloc_trim(0)`` releases free pages
    anywhere in every arena. Best effort and a no-op off Linux/glibc (macOS,
    Windows, musl have no such symbol): it changes no data, only what the kernel
    counts against this process.
    """
    gc.collect()
    if not sys.platform.startswith("linux"):
        return
    try:
        trim = ctypes.CDLL(None).malloc_trim
    except (OSError, AttributeError):
        return
    trim.argtypes = [ctypes.c_size_t]
    trim.restype = ctypes.c_int
    try:
        trim(0)
    except Exception:  # pragma: no cover - best effort only
        logger.debug("malloc_trim failed", exc_info=True)


def _assert_live_keys(
    config: PresweepConfig, credentials: ResolvedCredentials
) -> None:
    """Hard-fail before a live run if a required API key is unset (review F1).

    Stage 1 discovery always needs Serper; Stages 2/3/5/6 need OpenAI or TypeSafe
    depending on the model. Failing fast at startup beats discovering a missing
    key after Serper spend (or, worse, for Serper, silently returning mock
    results). The OpenAI/TypeSafe check is skipped when
    ``--stop-after discovery_general`` means no LLM stage will run.

    Reads the run's **resolved** credentials (Run API spec §3.1), so the gate
    covers an explicitly-passed key exactly as it covers an env-sourced one — and
    so it can no longer pass on a key that was present at import time but is not
    the key this run will actually spend.
    """
    if not credentials.has_serper:
        raise RuntimeError(
            "SERPER_API_KEY is not set, but --execute requires a live Serper key "
            "for Stage 1 discovery. Refusing to run with mock discovery. Set the "
            "key, or run without --execute (dry run)."
        )
    if config.stop_after != "discovery_general":
        # Check which LLM provider is needed based on per-stage models
        needs_openai = False
        needs_typesafe = False
        for stage in ("classify_official_site", "classify_triage", "extract", "validate"):
            model = config.model_for_stage(stage)
            if model.startswith("jev-"):
                needs_typesafe = True
            else:
                needs_openai = True
        if needs_openai and not credentials.has_openai:
            raise RuntimeError(
                "OPENAI_API_KEY is not set, but --execute beyond Stage 1a requires a "
                "live OpenAI key for non-jev stages. Set the key, pass "
                "--stop-after discovery_general, or run a dry run."
            )
        if needs_typesafe and not credentials.has_typesafe:
            raise RuntimeError(
                "TYPESAFE_API_KEY is not set, but --execute with jev models requires a "
                "live TypeSafe key. Set the key, use non-jev models, pass "
                "--stop-after discovery_general, or run a dry run."
            )


def _check_stage_budget(
    monitor: CostMonitor,
    config: PresweepConfig,
    run_dir: Path,
    stage_name: str,
) -> bool:
    """Record a stage's cost and check budget.

    Returns True if within budget, False if over budget in dry-run mode.
    Raises :class:`BudgetExceededError` when over budget and dry-run is False.
    """
    _, within_budget = monitor.record_and_check(run_dir, stage_name)
    if not within_budget:
        if config.cost_monitor_dry_run:
            logger.warning(
                "BUDGET EXCEEDED (warn-only mode — continuing): "
                "Stage %s: $%.4f spent of $%.4f limit",
                stage_name, monitor.running_total_usd, monitor.budget_usd,
            )
            return False
        raise BudgetExceededError(
            monitor.running_total_usd, monitor.budget_usd, stage_name
        )
    logger.debug(
        "Stage %s: $%.4f spend of $%s budget (%.1f%%)",
        stage_name,
        monitor.running_total_usd,
        f"{monitor.budget_usd:.4f}" if monitor.budget_usd else "∞",
        (monitor.running_total_usd / monitor.budget_usd * 100) if monitor.budget_usd else 0,
    )
    return True


def _record_and_track_stage_budget(
    monitor: CostMonitor,
    config: PresweepConfig,
    run_dir: Path,
    stage_name: str,
    budget_exceeded_stages: list[str],
) -> None:
    """Record stage cost, check budget, and track exceeded stages.

    Wrapper around :func:`_check_stage_budget` that handles tracking:
    - If within budget: returns silently
    - If dry-run mode and over budget: appends to budget_exceeded_stages
    - If actual abort: appends to budget_exceeded_stages, raises BudgetExceededError

    The caller should catch the exception and record the abort stage.
    """
    try:
        within_budget = _check_stage_budget(monitor, config, run_dir, stage_name)
    except BudgetExceededError:
        # Append stage before re-raising so the cost report tracks which stage
        # triggered the abort even though _check_stage_budget raises immediately.
        budget_exceeded_stages.append(stage_name)
        raise
    if not within_budget:
        budget_exceeded_stages.append(stage_name)


# ---------------------------------------------------------------------------
# v2.7 run mode (T-030): not production ready, off by default.
#
# Selected by ``config.pipeline_version == "v2.7"`` (which the config refuses
# without ``v27_not_production_ready_opt_in=True``). After Stage 4 scrape the
# v2.5 Stage 5 extract / Stage 6 validate are replaced by the sequence the v2.7
# modules define: instrument binding (``bind_runtime``), the per-page stage
# (``run_perpage_v27``, providers from ``build_perpage_providers``) and v2.7
# Stage 6 (``run_stage6_v27``, quote step from ``BoundRuntime.stage6_quote_fn``),
# which write the per-institution Stage 6 artifacts. Every provider call is
# injected (:class:`V27Dispatch`); nothing here builds a client. A run given no
# V27Dispatch gets one built from its config by ``v27_entry.build_v27_dispatch``
# (PI ruling 132 a), whose clients are constructed lazily. The v2.7
# modules are imported only on this path, so a v2.5 run imports nothing new.
# ---------------------------------------------------------------------------

#: Telemetry span names of the two v2.7 stages (the per-page one is
#: ``stage_perpage_v27.STAGE``; Stage 6 is named apart from the v2.5 ``validate``).
V27_PERPAGE_SPAN = "perpage_v27"
V27_STAGE6_SPAN = "stage6_v27"


@dataclass(frozen=True)
class V27Dispatch:
    """The injected inputs of a v2.7 run. Every field but ``perpage_inputs`` is required.

    - ``settings``: the :class:`~g3o.run.presweep.instrument_binding.RuntimeSettings`
      bound into the run's instrument (models, approval reference, ...).
    - ``jev_ask_fn(state, questions) -> JevResult``: the jev call of the per-page
      stage and of Stage 6.
    - ``extract_fn(job) -> ExtractorResult``: the extractor call (T-022 pass 1,
      T-032 pass 2, the Stage 6 quote step).
    - ``entail_fn(question, text) -> Entailment``: the X35 call. Its only non-fake
      entry, :func:`g3o.common.support_check.run_entailment`, still refuses, so it
      is refused on entry, before any work (X35 is bound, PI ruling 139 a, but its
      probability source and instrument wording await the PI; the real client,
      ``v27_entry.LazyX35``, is returned only once those are ruled); any
      other callable that refuses stops the stage at its first X35 check
      (``SupportGateError``).
    - ``perpage_inputs(run_dir, sample, scraped, bound, instrument)``: the
      :class:`~g3o.run.presweep.stage_perpage_v27.PerPageInstitution` inputs for the
      scraped pages. ``None`` (the default, PI ruling D1 a): built from the stored
      scrape artifacts by
      :func:`g3o.run.presweep.perpage_inputs_v27.default_perpage_inputs`, which
      leaves ``None`` the values no producer supplies yet (the
      T-015/T-022/T-024 row values). While those producers are missing
      (``perpage_inputs_v27.MISSING_PRODUCERS``) a run on the default is refused at
      entry (PI ruling 36 a). An injected callable wins (the D1 a seam, kept for
      tests). Whichever builder is used, ``perpage_inputs_v27.require_complete``
      refuses a ``None`` upstream value (``MissingUpstreamError``) before any paid
      call (PI ruling 40 a); key coverage is still checked in the per-page stage.
    - ``follow_fetch(url) -> stage_follow.FetchResult``: the T-025 follow leg's fetch
      (:func:`g3o.run.presweep.stage_follow.polite_fetch` binds the existing scrape
      path; tests pass fakes). Given, the per-page stage follows the searched pages'
      links (:class:`g3o.run.presweep.follow_v27.FollowLeg`). Required with the
      default builder (refused at entry otherwise); with an injected builder, None
      follows nothing.
    - ``extractor_mode`` (PI ruling 134): ``all_batch``, ``mix`` or ``no_batch``
      (:mod:`g3o.run.presweep.perpage_batch_v27`), the per-page stage's use of the
      Message Batches API. The production entry copies ``config.v27_extractor_mode``
      (default ``mix``); an injected dispatch (a test seam) keeps the current live
      path, ``no_batch``, unless it names a mode.
    - ``batch_client``: ``submit_batch`` / ``batch_status`` / ``batch_results``
      (``AnthropicExtractorClient``), required by a batched mode.
    - ``perpage_workers``: institutions the per-page stage codes at once
      (``run_perpage_v27(workers=...)``; procedural, every value equals the serial
      run's). The production entry reads ``G3O_V27_PERPAGE_WORKERS``
      (``v27_entry.perpage_workers``); default 1, serial.
    """

    settings: Any
    jev_ask_fn: Callable[..., Any]
    extract_fn: Callable[..., Any]
    entail_fn: Callable[..., Any]
    perpage_inputs: Callable[..., Iterable[Any]] | None = None
    follow_fetch: Callable[[str], Any] | None = None
    extractor_mode: str = "no_batch"
    batch_client: Any = None
    perpage_workers: int = 1


def _require_v27_dispatch(v27: V27Dispatch | None) -> V27Dispatch:
    """Refuse a v2.7 run whose injected calls or inputs are absent or unbindable, before any work.

    Called on entry to ``run_presweep`` (before planning, so before any Stage 1-4
    spend) and again on entry to :func:`run_v27_dispatch`. Beyond the presence
    checks it refuses (T-030 QA4 M2):

    - ``entail_fn`` being :func:`g3o.common.support_check.run_entailment`, which
      refuses every real X35 call (``v27_entry.x35_entail_fn`` returns it only when the
      X35 wording no longer matches the approved pin, Q160:
      ``x35_client.X35_INSTRUCTION_APPROVED_SHA256``, or no probability source is set);
    - every check that needs no run directory: the codebook SHA, matcher pin and
      estimator checks of ``bind_runtime`` (through its non-writing half,
      ``instrument_binding.check_runtime``), the P-1/P-2 prompt pins and the
      extractor / X35 model checks of the per-page providers
      (``perpage_providers_v27.check_binding``), and the Stage 6 quote step's
      instruction pin and X35 model (``BoundRuntime.stage6_quote_fn``);
    - a run on the default per-page builder (``perpage_inputs`` None) while
      :data:`g3o.run.presweep.perpage_inputs_v27.MISSING_PRODUCERS` is non-empty
      (PI ruling 36 a: the T-015/T-022/T-024 row values have no producer yet; the T-025
      attempted pages have one since PI ruling 102 a, so the builder could only refuse after Stages 1-4 had
      spent). The default builder passed explicitly (``default_perpage_inputs`` or
      ``build_perpage_inputs``) is refused the same way; any other injected
      ``perpage_inputs`` is not refused here.

    Nothing here writes. Every later check still runs where it did.
    """
    if not isinstance(v27, V27Dispatch):
        raise ValueError(
            "pipeline_version='v2.7' needs the injected calls (V27Dispatch: jev_ask_fn, "
            "extract_fn, entail_fn, settings); there is no default client"
        )
    # Procedural worker counts (outputs equal the serial run's): refused here, before planning and any
    # spend, rather than where each is first used (the per-page stage; the default builder's first pass).
    workers = v27.perpage_workers
    if isinstance(workers, bool) or not isinstance(workers, int) or workers < 1:
        raise ValueError(f"v2.7 dispatch: perpage_workers={workers!r} must be a positive integer (1 = serial)")
    from g3o.run.presweep.perpage_inputs_v27 import prepass_workers

    prepass_workers()  # G3O_V27_INPUT_WORKERS
    missing = [name for name in ("jev_ask_fn", "extract_fn", "entail_fn")
               if not callable(getattr(v27, name))]
    if missing:
        raise ValueError(f"v2.7 dispatch: {', '.join(missing)} must be supplied as callables; "
                         "there is no default client")
    if v27.perpage_inputs is not None and not callable(v27.perpage_inputs):
        raise ValueError("v2.7 dispatch: perpage_inputs must be a callable, or None for the default "
                         "builder (D1 a)")
    if v27.follow_fetch is not None and not callable(v27.follow_fetch):
        raise ValueError("v2.7 dispatch: follow_fetch must be a callable (stage_follow.polite_fetch or a fake), "
                         "or None")
    from g3o.run.presweep.perpage_batch_v27 import NO_BATCH, require_mode

    require_mode(v27.extractor_mode)  # PI ruling 134
    if v27.extractor_mode != NO_BATCH and not all(
            callable(getattr(v27.batch_client, name, None)) for name in ("submit_batch", "batch_status",
                                                                       "batch_results")):
        raise ValueError(f"v2.7 dispatch: extractor_mode {v27.extractor_mode!r} needs a batch_client with "
                         "submit_batch, batch_status and batch_results (PI ruling 134)")
    from g3o.run.presweep.instrument_binding import RuntimeSettings

    if not isinstance(v27.settings, RuntimeSettings):
        raise ValueError("v2.7 dispatch: settings must be an explicit RuntimeSettings")
    from g3o.common import support_check

    # Kept: v27_entry.x35_entail_fn returns run_entailment (the refusing stub) only when the X35
    # wording no longer matches its approved pin (Q160) or no probability source is set (Q159 a).
    if v27.entail_fn is support_check.run_entailment:
        raise ValueError(
            "v2.7 dispatch: entail_fn is support_check.run_entailment, which refuses every real "
            "X35 call: the X35 wording is not the approved one (Q160) or no probability source is "
            "set (Q159 a), so the run is refused before any work"
        )
    from g3o.run.presweep.instrument_binding import check_runtime
    from g3o.run.presweep.perpage_providers_v27 import check_binding

    settings = v27.settings
    bound, record = check_runtime(settings)
    check_binding(bound, record, extractor_model=settings.extractor_model, x35_model=settings.x35_model)
    bound.stage6_quote_fn(v27.extract_fn, v27.entail_fn, x35_model=settings.x35_model)
    from g3o.run.presweep import perpage_inputs_v27 as pin

    # the default builder, whether left as None or passed explicitly by name
    if v27.perpage_inputs is None or v27.perpage_inputs in (pin.default_perpage_inputs, pin.build_perpage_inputs):
        from g3o.persist.stage6_adapters import MissingUpstreamError

        if pin.MISSING_PRODUCERS:  # ruling 36 a
            raise MissingUpstreamError(
                "the default v2.7 per-page builder (ruling 36 a: a v2.7 run on it is refused at "
                "entry, before any Stage 1-4 spend, while these producers are missing)",
                pin.MISSING_PRODUCERS,
            )
        if v27.follow_fetch is None:  # T-025: the default builder's searched pages are followed
            raise MissingUpstreamError("the T-025 follow leg (V27Dispatch.follow_fetch) of the default v2.7 "
                                       "per-page builder", ["follow_fetch"])
    return v27


#: Summary / cost-report key of the v2.7 stages' raw usage (T-030 QA4 M1).
V27_USAGE_KEY = "v27_unpriced_usage"
#: Cost-report key and value stating what a v2.7 run's budget covers (PI ruling 1 a).
V27_BUDGET_SCOPE_KEY = "budget_scope"
V27_BUDGET_SCOPE = "stages_1_4"
#: Cost-report key of the v2.7 stages' priced parts (RC-D-021 cost_monitor hunks):
#: ``{stage: price_v27_usage(...)}``. Outside ``total_usd`` and the budget (ruling 1 a).
V27_COST_KEY = "v27_stage_cost"


def _v27_journal_usage(run_dir: Path) -> dict[str, dict[str, Any]]:
    """The v2.7 stages' usage read from the request journals on disk (RC-D-021: the cost
    of a v2.7 run, an interrupted one included).

    Per stage: ``totals`` (the summed :meth:`RequestJournal.usage`), ``usages`` (each
    extractor response's own ``usage``, :meth:`RequestJournal.extractor_usages`, priced
    per request; ruling 58 a), ``x35_usages`` (each X35 call's own ``usage``,
    :meth:`RequestJournal.x35_usages`; priced per request, PI ruling Q158 a) and ``failed``
    (journals that could not be read, with the error). Covers every journaled call of every
    institution, this and earlier sessions.
    A stage with no journal file on disk is left out.

    Journals are opened read-only: a torn final record is skipped, never repaired, and
    nothing is written (the next run's own load repairs it). One unreadable journal (a
    corrupt middle line) is recorded in ``failed`` and does not stop the others.
    """
    from g3o.common.paths import iter_institution_dirs
    from g3o.run.presweep import stage_perpage_v27 as spv
    from g3o.run.presweep import stage_validate_v27 as svv

    out: dict[str, dict[str, Any]] = {}
    for span, work_dir, journal_name in ((V27_PERPAGE_SPAN, spv.WORK_DIR, spv.JOURNAL),
                                         (V27_STAGE6_SPAN, svv.WORK_DIR, svv.JOURNAL)):
        totals: dict[str, int] = {}
        usages: list[dict[str, Any] | None] = []
        x35_usages: list[dict[str, Any] | None] = []
        failed: list[dict[str, str]] = []
        n_inst = 0
        for inst_dir in iter_institution_dirs(run_dir):
            path = inst_dir / work_dir / journal_name
            if not path.is_file():
                continue
            try:
                journal = svv.RequestJournal(path, read_only=True)
                inst_totals = {**journal.usage(), **journal.transient_usage()}  # RC-D-053 s73 c
                inst_usages = journal.extractor_usages()
                inst_x35 = journal.x35_usages()
            except Exception as exc:  # recorded: this stage's figure is then unpriced
                rel = path.relative_to(run_dir).as_posix()
                # run-relative in the report: the absolute local path is left out
                failed.append({"journal": rel, "error": f"{type(exc).__name__}: {exc}".replace(str(path), rel)})
                continue
            n_inst += 1
            for key, value in inst_totals.items():
                totals[key] = totals.get(key, 0) + int(value)
            usages.extend(inst_usages)
            x35_usages.extend(inst_x35)
        if n_inst or failed:
            out[span] = {"totals": {"n_institutions": n_inst, **dict(sorted(totals.items()))},
                         "usages": usages, "x35_usages": x35_usages, "failed": failed}
    return out


def _transient_unbilled(totals: dict[str, Any], extractor_model: str, x35_model: str | None) -> dict[str, Any] | None:
    """RC-D-053 s73 c: the worst-case unbilled spend of failed transient attempts whose billing is unknown, from
    the journals' ``request_chars`` (at most 1 input token per character), outside every priced total.
    ``usd`` prices the tokens at the model's standard input rate when that row is known, else None (tokens only).
    A tiered row is priced at its ``over_threshold`` rate: the requests this bounds are the large ones."""
    from g3o.common.pricing import pricing_for, usd

    out: dict[str, Any] = {"basis": "at most 1 input token per request character; output tokens not counted"}
    total, priced = 0.0, True
    for part, model in (("extractor", extractor_model), ("x35", x35_model)):
        tokens = int(totals.get(f"transient_unbilled_tokens_upper_bound_{part}") or 0)
        if not tokens:
            continue
        row = pricing_for(model) if model else None
        out[f"{part}_tokens"] = tokens
        if row is None:
            priced = False
        else:
            rates = row["tiers"]["over_threshold"] if row.get("tiers") else row  # worst case (review C1)
            total += usd(tokens, rates["standard_input_per_1m_usd"])
    if len(out) == 1:
        return None
    out["usd"] = total if priced else None
    return out


def _v27_cost_block(run_dir: Path, summary: dict[str, Any], jev_model: str,
                    extractor_model: str, x35_model: str | None = None) -> dict[str, Any]:
    """The cost report's :data:`V27_COST_KEY` block.

    Each stage is priced from its journals on disk (every journaled call of the run,
    earlier sessions included; the extractor per request, rulings 130 a / 58 a). A stage
    that never journaled a call is absent.

    ``returned_this_session`` is True when the stage returned its usage to this
    session's summary (it finished in this session). False means this session did not
    finish it: it stopped mid-stage, or this session never reached it (e.g. a resumed
    run that stopped before the v2.7 stages, whose journals come from an earlier
    session). It does not say that the stage is incomplete.

    A journal that could not be read is listed under ``unreadable_journals``; its calls
    are unknown, so the stage is unpriced (``"journals"`` in ``unpriced_parts``,
    ``total_usd`` None), not guessed.
    """
    from g3o.common.cost_monitor import price_v27_usage

    returned = summary.get(V27_USAGE_KEY) or {}
    block: dict[str, Any] = {}
    for span, read in _v27_journal_usage(run_dir).items():
        priced = price_v27_usage(read["totals"], jev_model=jev_model, extractor_model=extractor_model,
                                 extractor_usages=read["usages"], x35_model=x35_model,
                                 x35_usages=read["x35_usages"])
        entry = {"source": "journals_on_disk", "returned_this_session": span in returned,
                 "usage": read["totals"], **priced}
        unbilled = _transient_unbilled(read["totals"], extractor_model, x35_model)
        if unbilled is not None:
            entry["transient_unbilled_upper_bound"] = unbilled
        if read["failed"]:
            entry.update(unreadable_journals=read["failed"], priced=False, total_usd=None,
                         unpriced_parts=[*priced["unpriced_parts"], "journals"])
        block[span] = entry
    return block


def _usage_totals(metrics: Any) -> dict[str, int]:
    """One v2.7 stage's raw usage: its per-institution journal totals summed, no prices.

    Each institution's totals are its request journal's (``RequestJournal.usage``:
    jev and extractor tokens, call counts, X35 calls, summed call time), and so
    include the calls an earlier, interrupted session journaled for it. An
    institution this invocation skipped (committed Stage 6 artifacts) has none.
    """
    totals: dict[str, int] = {}
    for per_inst in metrics.usage.values():
        for key, value in per_inst.items():
            totals[key] = totals.get(key, 0) + int(value)
    batched = getattr(metrics, "batched_requests", 0)  # PI ruling 134: per-page stage only; left out when 0
    return {"n_institutions": len(metrics.usage), "live_requests": metrics.live_requests,
            **({"batched_requests": batched} if batched else {}),
            "replayed_requests": metrics.replayed_requests, **dict(sorted(totals.items()))}


class V27InputsChanged(RuntimeError):
    """The per-page inputs' run pass saw other pages than the ``require_complete`` pass saw.

    A re-iterable ``perpage_inputs`` output must give the same institutions and pages on
    each pass (ruling 40 a checks the first pass only); one that empties or changes on the
    second pass is a wiring error and stops the dispatch before Stage 6.
    """


def _same_pages(institutions: Iterable[Any], expected: Sequence[tuple[str, str]]) -> Iterator[Any]:
    """Yield ``institutions`` (the run pass), raising :class:`V27InputsChanged` as soon as its
    ordered ``(institution_id, page_id)`` list departs from ``expected`` (the ``require_complete``
    pass's, in order): more pages, or other pages or another order; at the end when it falls short."""
    seen = 0
    for inst in institutions:
        got = [(inst.institution_id, spec.page.page_id) for spec in inst.pages]
        if seen + len(got) > len(expected):
            raise V27InputsChanged(f"v2.7 per-page inputs: the run pass yielded more than the {len(expected)} "
                                   "page(s) require_complete counted (the builder's output changed between passes)")
        if got != list(expected[seen:seen + len(got)]):
            raise V27InputsChanged(f"v2.7 per-page inputs: the run pass yielded {got} where require_complete saw "
                                   f"{list(expected[seen:seen + len(got)])} (the builder's output changed between "
                                   "passes)")
        seen += len(got)
        yield inst
    if seen != len(expected):
        raise V27InputsChanged(f"v2.7 per-page inputs: the run pass yielded {seen} page(s), require_complete "
                               f"counted {len(expected)} (a re-iterable that empties or changes on the second "
                               "pass)")


def run_v27_dispatch(
    run_dir: Path,
    sample: list[dict[str, Any]],
    scraped: Any,
    v27: V27Dispatch,
    *,
    telemetry: RunTelemetry | None = None,
    into: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Bind the instrument, run the v2.7 per-page stage and v2.7 Stage 6.

    Returns the summary counts, written into ``into`` when given (as each stage
    finishes, so a Stage 6 stop keeps the per-page figures). Stage stops of either
    stage (``SupportGateError``, ``MissingUpstreamError`` in the per-page stage
    and in the Stage 6 executor, ``JevAccountError``, ...) propagate unchanged.
    Within-stage budget checks are not wired here (no ``cost_check_callback``; PI ruling
    Q164 a keeps it so although the cost monitor now prices every part of a v2.7 stage:
    jev, the extractor and X35, Q158 a), so a v2.7 run's ``budget_usd``
    covers Stages 1-4 only (PI ruling 1 a, 2026-11-11) and the config refuses
    preflight estimates for any other stage. The priced parts are reported under
    :data:`V27_COST_KEY` in the cost report, outside ``total_usd``.
    The two stages' raw token and call counts go under :data:`V27_USAGE_KEY`
    (``{"perpage_v27": ..., "stage6_v27": ...}``), unpriced; a stage that stops
    records none there (its journals on disk keep them).
    """
    v27 = _require_v27_dispatch(v27)
    from g3o.common.instrument import load_instrument
    from g3o.run.presweep.instrument_binding import bind_runtime
    from g3o.run.presweep.perpage_providers_v27 import build_perpage_providers
    from g3o.run.presweep.stage_perpage_v27 import run_perpage_v27
    from g3o.run.presweep.stage_validate_v27 import run_stage6_v27

    tel = telemetry if telemetry is not None else NO_TELEMETRY
    settings = v27.settings
    bound = bind_runtime(run_dir, settings)
    instrument = load_instrument(run_dir / "final" / "instruments", bound.instrument_id)
    from g3o.run.presweep.perpage_batch_v27 import (
        NO_BATCH,
        BatchExtractor,
        has_batch_journal,
        run_waves,
    )

    # PI ruling 134: in a batched mode (or with batches left by an earlier session) the per-page
    # extractor calls go through the batch journal; Stage 6 keeps the live extract_fn
    batch = (BatchExtractor(run_dir, v27.extract_fn, v27.batch_client, v27.extractor_mode)
             if v27.extractor_mode != NO_BATCH or has_batch_journal(run_dir) else None)
    providers = build_perpage_providers(
        bound, instrument, run_dir,
        extract_fn=v27.extract_fn if batch is None else batch, entail_fn=v27.entail_fn,
        extractor_model=settings.extractor_model, x35_model=settings.x35_model,
    )
    # Only once the providers are built (QA4 M2 c): a run refused above leaves no 2.7
    # run_pipeline block (nor storage_contract) in its manifest.
    record_run_pipeline(run_dir, pipeline_version=PIPELINE_V27, instrument_id=bound.instrument_id)
    from g3o.run.presweep.perpage_inputs_v27 import prepass_workers

    # Procedural metadata of this session (not config, not the instrument binding).
    record_v27_parallelism(run_dir, input_workers=prepass_workers(), perpage_workers=v27.perpage_workers)
    build_inputs = v27.perpage_inputs
    if build_inputs is None:  # D1 a: the default builder over the stored scrape artifacts
        from g3o.run.presweep.perpage_inputs_v27 import default_perpage_inputs

        build_inputs = default_perpage_inputs
    # Not materialised: the default builder's PerPageInputs is lazy and re-iterable (one
    # institution's page text live at a time, as ScrapedPages intends). Only a one-shot
    # iterator, which cannot be walked twice, is held as a list.
    institutions = build_inputs(run_dir, sample, scraped, bound, instrument)
    if isinstance(institutions, Iterator):
        institutions = list(institutions)
    # Ruling 40 a: whichever builder ran, refuse a missing upstream value before any paid call
    # (a first pass that keeps no page text; it also counts the pages).
    from g3o.run.presweep.perpage_inputs_v27 import require_complete

    page_keys: list[tuple[str, str]] = []
    n_pages = require_complete(institutions, page_keys)
    out: dict[str, Any] = into if into is not None else {}
    out.update({"pipeline_version": PIPELINE_V27, "instrument_id": bound.instrument_id})
    usage: dict[str, dict[str, int]] = {}

    follow = None
    if v27.follow_fetch is not None:  # T-025 (RC-D-023 C-1 a): followed inside the per-page stage
        from g3o.run.presweep.follow_v27 import FollowLeg

        follow = FollowLeg(v27.follow_fetch)
    span = tel.stage_start(V27_PERPAGE_SPAN, counts_in=n_pages)
    # PI ruling 134: waves until no batched request is queued (one pass when batch is None)
    waves: list[Any] = []

    def _wave() -> Any:
        result = run_perpage_v27(
            run_dir, _same_pages(institutions, page_keys), ask_fn=v27.jev_ask_fn, providers=providers,
            page_config=bound.page_config, activity_config=bound.activity_config,
            instrument=instrument, follow=follow, workers=v27.perpage_workers,
        )
        waves.append(result[1])
        return result

    ready, pm = run_waves(batch, _wave)
    # Each wave makes its own calls: live and batched counts are summed over the waves (review M-a). A
    # later wave replays what an earlier one asked, so ``replayed_requests`` stays the last wave's.
    pm.live_requests = sum(w.live_requests for w in waves)
    pm.batched_requests = sum(w.batched_requests for w in waves)
    out["n_perpage_ready"] = len(pm.ready)
    out["n_perpage_held"] = len(pm.held)
    out["n_perpage_failed"] = len(pm.failed)  # terminal: every page failed after halving (C189, ruling 69 b)
    out["n_perpage_failed_pages"] = len(pm.failed_pages)
    usage[V27_PERPAGE_SPAN] = _usage_totals(pm)
    out[V27_USAGE_KEY] = usage
    tel.stage_end(span, counts_out=len(ready))

    quote_fn = bound.stage6_quote_fn(v27.extract_fn, v27.entail_fn, x35_model=settings.x35_model)
    span = tel.stage_start(V27_STAGE6_SPAN, counts_in=len(ready))
    s6m = run_stage6_v27(
        run_dir, ready, ask_fn=v27.jev_ask_fn, quote_fn=quote_fn,
        config=bound.stage6_config(), instrument=instrument,
    )
    out["n_stage6_written"] = len(s6m.written)
    out["n_stage6_held"] = len(s6m.held)
    out["n_stage6_failed"] = len(s6m.failed)
    out["n_stage6_skipped"] = len(s6m.skipped)
    usage[V27_STAGE6_SPAN] = _usage_totals(s6m)
    tel.stage_end(span, counts_out=len(s6m.written))
    return out


def run_presweep(
    config: PresweepConfig,
    *,
    credentials: Credentials | None = None,
    telemetry: RunTelemetry | None = None,
    v27: V27Dispatch | None = None,
) -> dict[str, Any]:
    """End-to-end pre-sweep runner.

    Default ``config.dry_run=True`` writes the planning artifacts and returns;
    the per-stage ``--execute`` path runs Stages 1a/2/1b/3/4/5 (and 6 when
    ``stop_after="validate"``) live, blocking on each Batch API stage's
    terminal state via :func:`g3o.common.run_state.run_chunked_stage`.

    Resume (Session E, Q7=c): if ``--execute`` is invoked against an existing
    ``runs/<run_id>/`` with state files present, each stage runner auto-detects
    them and rejoins polling without re-submitting. Per-URL scrape idempotency
    (Q5=a) covers Stage 4 partial recovery.

    Live-mode gate (review F1, 2026-06-10): ``--execute`` hard-fails at startup
    if the required API keys are unset (no silent mock discovery), and switches
    the Serper client into live mode (no mock results, request failures raise
    rather than degrade to an empty artifact). The key assertion runs before the
    mode switch so a failed gate leaves global state untouched.

    Credentials (Run API spec §3.1/§3.2): ``credentials`` supplies this run's
    keys, each falling back to the environment when not given. They are resolved
    **once, here** — the one place in the pipeline that reads the environment for
    key material — and then threaded explicitly into every stage runner, so two
    runs in one process can spend two different keys. Resolution happens for a
    dry run too (it costs nothing and records nothing), which is what lets PR C
    write the manifest's credential fingerprints on every run, not just live ones.

    Run mode (T-030): ``config.pipeline_version="v2.7"`` (not production ready,
    opt-in) replaces Stages 5/6 with :func:`run_v27_dispatch`. Without an
    injected ``v27`` the real providers are built from ``config.v27_runtime`` and
    the resolved credentials (:func:`g3o.run.presweep.v27_entry.build_v27_dispatch`,
    PI ruling 132 a); an unset ``v27_runtime`` or a missing jev / extractor key is
    refused here. Either way :func:`_require_v27_dispatch` then runs its entry
    refusals (the refusing X35 entry, returned only for a wording off its Q160 pin or an unset
    probability source; the default per-page builder
    while producers are missing, ruling 36 a; the binding checks), all before any
    planning or spend. An injected ``v27`` whose settings differ from a set
    ``config.v27_runtime`` is refused. ``v27`` is refused on a v2.5 run.
    """
    # Resolved before the v2.7 entry, which builds its clients' keys from it (nothing is recorded).
    resolved = resolve(credentials)
    if config.pipeline_version == PIPELINE_V27:
        refuse_v27_budget_settings(config)
        from g3o.run.presweep import v27_entry

        if v27 is None:  # PI ruling 132 a: the real providers, built from config
            v27 = v27_entry.build_v27_dispatch(config, resolved)
        elif config.v27_runtime is not None and v27_entry.runtime_settings(config) != getattr(v27, "settings", None):
            raise ValueError("v2.7 dispatch: the injected settings differ from config.v27_runtime, which the "
                             "manifest records; the run is refused before any work")
        v27 = _require_v27_dispatch(v27)
        if config.budget_usd is not None:
            logger.warning(
                "pipeline_version='v2.7': budget_usd $%.4f is enforced on Stages 1-4 only; "
                "the v2.7 per-page stage and v2.7 Stage 6 stay outside it (rulings 60 a, Q164 a: "
                "no within-stage check): their usage and priced parts are reported under %s and %s, "
                "outside total_usd", config.budget_usd, V27_USAGE_KEY, V27_COST_KEY,
            )
    elif v27 is not None:
        raise ValueError("v27 dispatch inputs were supplied but pipeline_version is "
                         f"{config.pipeline_version!r}")
    tel = telemetry if telemetry is not None else NO_TELEMETRY
    if not config.dry_run:
        _assert_live_keys(config, resolved)
    set_live_mode(not config.dry_run)
    # `_state/` before planning: plan_run rewrites the manifest, and whether this
    # invocation is a resume has to be read before that happens.
    resumed = state_dir(config.runs_dir / config.run_id).exists()
    plan = plan_run(config, telemetry=telemetry)
    # Storage layout v2 gate (docs/storage-layout-v2.md §B2). plan_run has just
    # written the manifest, so this asserts the tree this process is about to
    # write into is the layout this code knows how to read.
    require_layout(plan.run_dir)
    # The manifest now exists, so the event log may open: every event in the file
    # post-dates a readable record of the code and config that produced it (§4.1).
    tel.open(plan.run_dir, config.run_id, resumed=resumed)
    summary: dict[str, Any] = {
        "run_id": config.run_id,
        "run_dir": str(plan.run_dir),
        "n_institutions": len(plan.sample),
        "dry_run": config.dry_run,
    }
    if config.dry_run:
        summary["next_step"] = (
            f"g3o presweep --execute --run-id {config.run_id} "
            f"--sample-size {config.sample_size} --seed {config.seed}"
        )
        tel.run_stopped(stop_after=config.stop_after, reason="dry_run")
        return summary

    # plan_run read the whole master to draw from it; the drawn rows outlive the
    # rest, one in eight at n=92,000, and keep nearly every arena of that read
    # mapped for the life of the run. Synthetic measurement (CPython 3.14, the
    # 719,588-row master, 92,000 rows drawn at random): 910 MiB of small-object
    # arenas still mapped after the master list is freed, 120 MiB after this
    # round trip. Equal rows come back, in order; only their addresses change.
    sample_blob = _compact_blob(plan.sample)
    if sample_blob is not None:
        plan.sample = []
        _return_freed_memory()
        plan.sample = json.loads(sample_blob)
        del sample_blob

    # Continuous cost monitoring: instantiate once at run start, check after each LLM stage.
    # None budget means no limit (check_budget returns True unconditionally).
    # Per-stage model overrides (review 2026-09-23: jev integration): each
    # stage's tokens are priced off its own model's rate row, not the run-wide
    # default. Stages not in the map fall back to ``config.model``.
    # A v2.7 run (PI ruling 1 a) prices only the Stage 2/3 LLM stages it runs:
    # its run-wide ``model`` is only the fallback of the v2.5 extract/validate
    # stages it does not run, so it must not decide whether its budget is
    # priceable (independent review of 1 a, MEDIUM). Its fallback rate row is
    # the Stage 2 model's, as in the v2.7 preflight.
    v27_run = config.pipeline_version == PIPELINE_V27
    stage_models = {
        stage: config.model_for_stage(stage)
        for stage in (
            V27_PRICED_STAGES if v27_run else (
                "classify_official_site",
                STAGE_2_FALLBACK,
                "classify_triage",
                "extract",
                "validate",
            )
        )
    }
    monitor = CostMonitor(
        budget_usd=config.budget_usd,
        # The model this run submits selects its own rate row (review F2). Without
        # it the monitor priced every model as gpt-5-nano, so the budget it was
        # enforcing was not the budget of the run it was watching.
        model=config.model_for_stage("classify_official_site") if v27_run else config.model,
        preflight_stage_estimates=config.preflight_stage_estimates,
        stage_models=stage_models,
    )
    # Resume: the metered totals are in memory only, so carry the earlier
    # session's Serper/unlocker spend forward from its cost report. Seeded once,
    # before the meter is installed; the report this process writes includes it.
    prior_report_path = plan.run_dir / "_cost_report.json"
    if prior_report_path.exists():
        try:
            monitor.seed_metered(
                json.loads(prior_report_path.read_text(encoding="utf-8"))
            )
        except Exception as exc:
            logger.warning(
                "Resume: could not seed metered spend from %s (%s); the earlier "
                "session's Serper/unlocker spend is not counted.",
                prior_report_path, exc,
            )
    budget_abort_stage: str | None = None
    budget_exceeded_stages: list[str] = []  # Track all stages that exceeded budget (for dry-run mode)

    # Metered APIs (PI ruling 2026-10-02: one ceiling covers every paid API).
    # Serper and the Web Unlocker report each billable call to the monitor
    # through spend_meter; the guard is what the stage loops call at their safe
    # points (spend_meter.enforce) and what the stage boundaries below call.
    def _metered_guard(stage: str) -> None:
        if monitor.check_budget():
            return
        if stage not in budget_exceeded_stages:
            budget_exceeded_stages.append(stage)
        if config.cost_monitor_dry_run:
            if stage not in _warned_metered:  # once per stage, not per query
                _warned_metered.add(stage)
                logger.warning(
                    "BUDGET EXCEEDED (warn-only mode — continuing): "
                    "Stage %s: $%.4f spent of $%.4f limit (all APIs)",
                    stage, monitor.running_total_usd, monitor.budget_usd,
                )
            return
        raise BudgetExceededError(
            monitor.running_total_usd, monitor.budget_usd, stage
        )

    _warned_metered: set[str] = set()
    spend_meter.install(monitor.record_metered, _metered_guard)

    # Within-stage budget callback (Gap 1): called after each chunk completes.
    # Returns False to stop submitting new chunks (but let in-flight finish).
    def _within_stage_budget_callback(stage: str, chunk_usage: dict[str, int]) -> bool:
        """Check budget after each chunk completes within a stage.

        Accumulates usage and raises BudgetExceededError if over budget
        (unless in dry-run mode). The exception propagates past mark_done
        so no .done marker is written, leaving un-submitted chunks in the
        active state file as a truncation signal.

        Returns True to continue, False to stop (only in dry-run mode when
        over budget; otherwise raises).
        """
        monitor.accumulate_chunk_usage(stage, chunk_usage)
        if not monitor.check_budget_with_partial(stage):
            if config.cost_monitor_dry_run:
                logger.warning(
                    "WITHIN-STAGE BUDGET EXCEEDED (warn-only mode — continuing): "
                    "Stage %s partial spend: $%.4f of $%.4f limit",
                    stage, monitor.running_total_usd, monitor.budget_usd,
                )
                return True  # Continue in dry-run mode
            raise BudgetExceededError(
                spent=monitor.running_total_usd,
                budget=monitor.budget_usd,
                stage=stage,
            )
        return True  # Within budget, continue

    # Helper to check projection after each stage (Gap 2)
    # Note: This is a closure that captures `config` from the enclosing scope.
    def _check_projection(monitor: CostMonitor, next_stage: str) -> None:
        """Check if projected total spend exceeds budget × safety_factor."""
        within_projection, projected_total, threshold = monitor.check_projection(
            config.projection_safety_factor
        )
        if not within_projection:
            if config.cost_monitor_dry_run:
                logger.warning(
                    "PROJECTION EXCEEDED (warn-only mode — continuing): "
                    "Projected total $%.4f exceeds threshold $%.4f "
                    "(budget $%.4f × %.2f)",
                    projected_total, threshold, monitor.budget_usd, config.projection_safety_factor,
                )
                return
            raise ProjectedBudgetExceededError(
                spent=monitor.running_total_usd,
                budget=monitor.budget_usd,
                stage=next_stage,
                projected_total=projected_total,
                safety_factor=config.projection_safety_factor,
            )

    # Guarantee the attrition ledger exists for a live run (empty ⇒ nothing
    # dropped/degraded, a stronger signal than a missing file). Review F4/F15.
    attrition.ensure_ledger(plan.run_dir)

    def _finish(reason: str | None = None) -> dict[str, Any]:
        """Emit the run's one terminal event and hand back the summary.

        ``reason=None`` means the whole configured roster ran — the only case
        that is ``completed``. An early return because ``stop_after`` was reached
        is ``stopped``: the run did what it was told, and less than a full sweep.
        The classification deliberately matches ``g3o.run.api._outcome``, so the
        receipt a caller reads and the event a monitor reads cannot disagree.
        """
        if reason is None:
            tel.run_completed(stop_after=config.stop_after)
        else:
            tel.run_stopped(stop_after=config.stop_after, reason=reason)
        return summary

    # The finally-clause folds response-side LLM provenance into the manifest
    # (T1) on success, on every --stop-after early return, and best-effort on
    # a crash; the state files it reads remain the ground truth either way.
    try:
        serper_options = SerperOptions(autocorrect=config.serper_autocorrect)
        # Per-institution language selection (PI-signed policy, 2026-08-30).
        # ``None`` — no policy configured — leaves all three stages on the
        # run-level answer they have always taken, byte for byte. The policy's
        # tags were checked against the mode's roster in
        # ``PresweepConfig.__post_init__``, before this function was reached and
        # so before the first Serper credit.
        uses_policy = config.language_policy is not None
        languages_for = config.languages_for if uses_policy else None
        evidence_terms_for = config.evidence_terms_for if uses_policy else None
        search_languages_for = (
            config.institution_search_languages_for if uses_policy else None
        )
        span = tel.stage_start("discovery_general", counts_in=len(plan.sample))
        discovery_general = _run_discovery_general(
            plan.run_dir,
            plan.sample,
            languages=config.discovery_languages,
            num_results=config.discovery_results_per_query,
            max_workers=config.max_workers,
            mode=config.discovery_mode,
            options=serper_options,
            domain_quote_name=config.discovery_domain_quote_name,
            credentials=resolved,
            languages_for=languages_for,
        )
        summary["n_discovery_general"] = sum(
            len(v) for v in discovery_general.values()
        )
        # Institutions whose leg 1 was skipped because the master already
        # carried the answer (card 2 §4, 2026-09-01). Counted off the sample the
        # same way ``n_official_sites_bypassed`` counts the Stage 2 skips, so the
        # two figures are read against each other: today they are equal by
        # construction, and the column is null on every master row, so both are
        # zero. They diverge the moment either bypass grows a condition the other
        # does not have — which is exactly what a reader needs to see.
        summary["n_leg1_bypassed"] = sum(
            1
            for row in plan.sample
            if institution_record(row).get("official_site_url")
        )
        tel.stage_end(span, counts_out=summary["n_discovery_general"])
        _metered_guard("discovery_general")
        if config.stop_after == "discovery_general":
            return _finish("stop_after")

        span = tel.stage_start("classify_official_site", counts_in=len(plan.sample))
        official_sites = _run_classify_official_site(
            plan.run_dir,
            plan.sample,
            discovery_general,
            run_id=config.run_id,
            model=config.model_for_stage("classify_official_site"),
            poll_interval=config.poll_interval,
            max_wait=config.max_wait_per_stage,
            cost_check_callback=_within_stage_budget_callback,
            credentials=resolved,
            telemetry=tel,
        )
        summary["n_official_sites"] = sum(1 for v in official_sites.values() if v)
        summary["n_official_sites_bypassed"] = sum(
            1
            for row in plan.sample
            if institution_record(row).get("official_site_url")
        )
        tel.stage_end(span, counts_out=summary["n_official_sites"])
        # Continuous cost check after Stage 2
        _record_and_track_stage_budget(monitor, config, plan.run_dir, "classify_official_site", budget_exceeded_stages)
        # Check projection before next stage (Gap 2)
        skip_after = _PROJECTION_SKIP_AFTER.get("classify_official_site", frozenset())
        if config.stop_after not in skip_after:
            _check_projection(monitor, "classify_triage")

        if config.discovery_leg1_multilingual:
            # Leg 1, second pass (PI ruling 2026-09-03): localized domain queries
            # for exactly the institutions Stage 2 came away from empty-handed,
            # then Stage 2 again on the widened candidates. Two sub-steps of the
            # ``classify_official_site`` phase — see ``STAGES`` — so they run
            # before this phase's ``stop_after`` check and their spend is
            # recorded before the next roster stage starts.
            span = tel.stage_start(
                STAGE_1A_FALLBACK,
                counts_in=sum(1 for v in official_sites.values() if not v),
            )
            discovery_general, fallback_stats = _run_discovery_general_fallback(
                plan.run_dir,
                plan.sample,
                discovery_general,
                official_sites,
                num_results=config.discovery_results_per_query,
                fallback_languages_for=config.leg1_fallback_languages_for,
                max_workers=config.max_workers,
                options=serper_options,
                domain_quote_name=config.discovery_domain_quote_name,
                credentials=resolved,
            )
            summary["n_leg1_fallback_institutions"] = fallback_stats["n_institutions"]
            summary["n_leg1_fallback_english_only"] = fallback_stats["n_english_only"]
            summary["n_leg1_fallback_queries"] = fallback_stats["n_queries"]
            summary["n_leg1_fallback_new_urls"] = fallback_stats["n_new_records"]
            # The union grew, so the leg-1 total is restated over it.
            summary["n_discovery_general"] = sum(
                len(v) for v in discovery_general.values()
            )
            tel.stage_end(span, counts_out=fallback_stats["n_new_records"])
            _metered_guard(STAGE_1A_FALLBACK)

            span = tel.stage_start(
                STAGE_2_FALLBACK, counts_in=fallback_stats["n_institutions"]
            )
            official_sites, stage2_fallback_stats = _run_classify_official_site_fallback(
                plan.run_dir,
                plan.sample,
                discovery_general,
                official_sites,
                run_id=config.run_id,
                model=config.model_for_stage(STAGE_2_FALLBACK),
                poll_interval=config.poll_interval,
                max_wait=config.max_wait_per_stage,
                cost_check_callback=_within_stage_budget_callback,
                credentials=resolved,
                telemetry=tel,
            )
            summary["n_official_sites_fallback_candidates"] = stage2_fallback_stats[
                "n_candidates"
            ]
            summary["n_official_sites_fallback"] = stage2_fallback_stats["n_found"]
            summary["n_official_sites"] = sum(1 for v in official_sites.values() if v)
            tel.stage_end(span, counts_out=stage2_fallback_stats["n_found"])
            _record_and_track_stage_budget(
                monitor, config, plan.run_dir, STAGE_2_FALLBACK, budget_exceeded_stages
            )

        if config.stop_after == "classify_official_site":
            return _finish("stop_after")

        span = tel.stage_start(
            "discovery_site_restricted", counts_in=summary["n_official_sites"]
        )
        discovery_site_restricted = _run_discovery_site_restricted(
            plan.run_dir,
            plan.sample,
            official_sites,
            languages=config.discovery_languages,
            num_results=config.discovery_results_per_query,
            max_workers=config.max_workers,
            mode=config.discovery_mode,
            evidence_terms=config.evidence_terms,
            options=serper_options,
            credentials=resolved,
            languages_for=languages_for,
            evidence_terms_for=evidence_terms_for,
        )
        summary["n_discovery_site_restricted"] = sum(
            len(v) for v in discovery_site_restricted.values()
        )
        tel.stage_end(span, counts_out=summary["n_discovery_site_restricted"])
        _metered_guard("discovery_site_restricted")

        # The open evidence leg (PI ruling 2026-09-03) — a sub-step of the
        # ``discovery_site_restricted`` phase. ``None`` when the flag is off, so
        # every downstream union is exactly the 1a+1b union it always was.
        discovery_evidence_open: dict[str, list[dict[str, Any]]] | None = None
        if config.discovery_evidence_open:
            span = tel.stage_start(STAGE_1D, counts_in=len(plan.sample))
            discovery_evidence_open = _run_discovery_evidence_open(
                plan.run_dir,
                plan.sample,
                num_results=config.discovery_results_per_query,
                max_workers=config.max_workers,
                evidence_terms=config.evidence_terms,
                options=serper_options,
                credentials=resolved,
                evidence_terms_for=evidence_terms_for,
            )
            summary["n_discovery_evidence_open"] = sum(
                len(v) for v in discovery_evidence_open.values()
            )
            tel.stage_end(span, counts_out=summary["n_discovery_evidence_open"])
            _metered_guard(STAGE_1D)
        n_open = summary.get("n_discovery_evidence_open", 0)

        if config.stop_after == "discovery_site_restricted":
            return _finish("stop_after")

        # Stage 1c — deterministic eligibility pre-filter (design memo
        # 2026-07-06). Screens the 1a+1b(+1d) union and, under ``enforce``, hands
        # Stage 3 only the ``pass`` URLs; ``shadow`` (default) writes the
        # would-drop artifact but leaves the union intact. The discovery
        # artifacts are never mutated — pruning is applied to in-memory copies
        # only (the open leg's dict is pruned in place; see the runner).
        span = tel.stage_start(
            "filter_eligibility",
            counts_in=summary["n_discovery_general"]
            + summary["n_discovery_site_restricted"]
            + n_open,
        )
        filter_general, filter_site_restricted, filter_stats = _run_filter_eligibility(
            plan.run_dir,
            plan.sample,
            discovery_general,
            discovery_site_restricted,
            mode=config.filter_mode,
            discovery_evidence_open=discovery_evidence_open,
        )
        summary["filter_mode"] = filter_stats["mode"]
        summary["n_filter_would_drop"] = filter_stats["n_would_drop"]
        summary["n_filter_enforced_drop"] = filter_stats["n_enforced_drop"]
        n_open_effective = sum(len(v) for v in (discovery_evidence_open or {}).values())
        tel.stage_end(
            span,
            counts_out=sum(len(v) for v in filter_general.values())
            + sum(len(v) for v in filter_site_restricted.values())
            + n_open_effective,
            filter_mode=filter_stats["mode"],
            would_drop=filter_stats["n_would_drop"],
        )
        if config.stop_after == "filter_eligibility":
            return _finish("stop_after")

        span = tel.stage_start(
            "classify_triage",
            counts_in=sum(len(v) for v in filter_general.values())
            + sum(len(v) for v in filter_site_restricted.values())
            + n_open_effective,
        )
        triaged = _run_classify_triage(
            plan.run_dir,
            plan.sample,
            filter_general,
            filter_site_restricted,
            official_sites,
            run_id=config.run_id,
            model=config.model_for_stage("classify_triage"),
            poll_interval=config.poll_interval,
            max_wait=config.max_wait_per_stage,
            cost_check_callback=_within_stage_budget_callback,
            credentials=resolved,
            telemetry=tel,
            discovery_evidence_open=discovery_evidence_open,
        )
        summary["n_triaged_kept"] = sum(len(v) for v in triaged.values())
        tel.stage_end(span, counts_out=summary["n_triaged_kept"])
        # Nothing after triage reads the discovery or filter records; only their
        # counts, already in ``summary``. Release them before Stage 4: on the
        # 50,000-institution run r20261004T181618Z-ed59 they were several GB of
        # the RSS the kernel OOM-killed (2026-10-05, 2026-10-06). The artifacts
        # on disk are untouched.
        #
        # Freeing them was not enough on r20261023T134656Z-be8a (see the note
        # above _json_exact): ``triaged``'s URL strings are the discovery
        # records' own on a fresh run, and were parsed in among them on a
        # resume; either way they pin those records' arenas. Round-trip it
        # through one string so it is re-allocated after they are gone.
        # ``official_sites`` is not read after triage either. Equal contents,
        # same order.
        triaged_blob = _compact_blob(triaged)
        if triaged_blob is not None:
            triaged = {}
        del discovery_general, discovery_site_restricted, discovery_evidence_open
        del filter_general, filter_site_restricted, official_sites
        _return_freed_memory()
        if triaged_blob is not None:
            triaged = json.loads(triaged_blob)
            del triaged_blob
        # Continuous cost check after Stage 3
        _record_and_track_stage_budget(monitor, config, plan.run_dir, "classify_triage", budget_exceeded_stages)
        # Check projection before next stage (Gap 2)
        skip_after = _PROJECTION_SKIP_AFTER.get("classify_triage", frozenset())
        if config.stop_after not in skip_after:
            _check_projection(monitor, "extract")
        if config.stop_after == "classify_triage":
            return _finish("stop_after")

        span = tel.stage_start("scrape", counts_in=summary["n_triaged_kept"])
        scraped = _run_scrape(
            plan.run_dir,
            plan.sample,
            triaged,
            respect_robots=config.scrape_respect_robots,
            host_delay_seconds=config.scrape_host_delay_seconds,
            max_institution_seconds=config.scrape_max_institution_seconds,
            host_failure_threshold=config.scrape_host_failure_threshold,
            render_on_download_failure=config.scrape_render_on_download_failure,
            unlocker_on_block=config.scrape_unlocker_on_block,
            unlocker_on_empty=config.scrape_unlocker_on_empty,
            empty_page_min_chars=config.empty_page_min_chars,
            max_workers=config.max_workers,
        )
        summary["n_pages_scraped"] = scraped.page_count()
        tel.stage_end(
            span,
            counts_out=summary["n_pages_scraped"],
            # Not measured separately: a triaged URL that produced no page is a
            # failure by definition here, and the attrition ledger carries the
            # per-URL reason. Recording the difference keeps the event honest
            # without inventing a second counter that could disagree with it.
            n_failed=summary["n_triaged_kept"] - summary["n_pages_scraped"],
        )
        _metered_guard("scrape")
        if config.stop_after == "scrape":
            return _finish("stop_after")

        if config.pipeline_version == PIPELINE_V27:
            # v2.7 (T-030): instead of Stage 5 extract / Stage 6 validate. The
            # config admits only stop_after="validate" here.
            _return_freed_memory()
            assert v27 is not None  # checked on entry
            run_v27_dispatch(plan.run_dir, plan.sample, scraped, v27, telemetry=tel, into=summary)
            return _finish()

        # Stage 4's fetched HTML is freed by now, but it sat on the glibc heap of
        # twelve worker threads; trim before Stage 5 loads its capped page texts
        # (~0.74 GB at 50k, #128) so they are not stacked on top of it.
        _return_freed_memory()
        span = tel.stage_start("extract", counts_in=summary["n_pages_scraped"])
        n_extracted = _run_extract(
            plan.run_dir,
            plan.sample,
            scraped,
            institution_search_languages=config.institution_search_languages,
            search_languages_for=search_languages_for,
            model=config.model_for_stage("extract"),
            poll_interval=config.poll_interval,
            max_wait=config.max_wait_per_stage,
            run_id=config.run_id,
            text_cap_chars=config.extract_text_cap_chars,
            text_cap_rule=config.extract_text_cap_rule,
            empty_page_min_chars=config.empty_page_min_chars,
            cost_check_callback=_within_stage_budget_callback,
            credentials=resolved,
            telemetry=tel,
        )
        summary["n_extracted"] = n_extracted
        tel.stage_end(span, counts_out=n_extracted)
        # Continuous cost check after Stage 5 (extract dominates cost)
        _record_and_track_stage_budget(monitor, config, plan.run_dir, "extract", budget_exceeded_stages)
        # Check projection before next stage (Gap 2)
        skip_after = _PROJECTION_SKIP_AFTER.get("extract", frozenset())
        if config.stop_after not in skip_after:
            _check_projection(monitor, "validate")
        if config.stop_after == "extract":
            return _finish("stop_after")

        span = tel.stage_start("validate", counts_in=len(plan.sample))
        validate_summary = _run_validate(
            plan.run_dir,
            plan.sample,
            model=config.model_for_stage("validate"),
            poll_interval=config.poll_interval,
            max_wait=config.max_wait_per_stage,
            cost_check_callback=_within_stage_budget_callback,
            credentials=resolved,
            telemetry=tel,
        )
        summary["n_consolidated"] = validate_summary.get("n_consolidated", 0)
        summary["n_validate_failed"] = validate_summary.get("n_failed", 0)
        summary["validate_batch_ids"] = validate_summary.get("batch_ids")
        tel.stage_end(span, counts_out=summary["n_consolidated"])
        # Continuous cost check after Stage 6
        _record_and_track_stage_budget(monitor, config, plan.run_dir, "validate", budget_exceeded_stages)
        return _finish()
    except (BudgetExceededError, ProjectedBudgetExceededError) as exc:
        # Single catch-point for all budget aborts (replaces 4× duplicated try/except).
        # Set the abort stage for the cost report, then re-raise for the CLI to handle.
        budget_abort_stage = exc.stage
        tel.run_failed(exc, stop_after=config.stop_after)
        raise
    except BaseException as exc:
        # §1.5: every raise after the manifest write is preceded by run_failed,
        # so a crashed run's log names its own cause instead of just stopping.
        tel.run_failed(exc, stop_after=config.stop_after)
        raise
    finally:
        # The meter is process-wide; a later run in this process must not report
        # into this run's monitor.
        spend_meter.uninstall()
        update_manifest_llm_provenance(plan.run_dir)
        # Best-effort (Feature 1): compute + persist institution_report.{jsonl,csv}
        # on every stop_after early return and on a crash, same as the
        # provenance fold above. Guarded so a bug here can never mask the
        # stage exception this finally block is already propagating.
        try:
            write_institution_report(plan.run_dir)
        except Exception:
            logger.exception(
                "institution_report generation failed for %s (non-fatal)",
                plan.run_dir,
            )
        # Feature 3: human-readable run summary, stdout + persisted JSON.
        # Depends on institution_report.jsonl above; same best-effort guard.
        try:
            run_summary = write_run_summary(plan.run_dir)
            print(render_run_summary_text(run_summary))
        except Exception:
            logger.exception(
                "run_summary generation failed for %s (non-fatal)", plan.run_dir
            )
        # Feature 4: persist cost report (actual spend vs budget).
        # Written on every exit path (success, early stop_after, or budget abort)
        # so post-mortem analysis can reconstruct the spend trajectory.
        try:
            # Scan for active state files and record partial stages (Gap 3).
            #
            # This MUST run before cost_report(). `cost_report()` returns a plain
            # snapshot, and `record_partial_stage` is what populates
            # `monitor.partial_stages` — so building the report first pinned
            # `"partial_stages": []` into every persisted _cost_report.json,
            # including on the budget-abort path this scan exists to serve. The
            # unit tests record before reporting, which is why they never caught
            # it. Found during the review of finding F2 (2026-08-24); outside that
            # finding's scope but in its blast radius, so fixed with it.
            from g3o.common.run_state import state_path
            for stage_name in _LLM_STAGES:
                active_file = state_path(plan.run_dir, stage_name)
                if active_file.exists():
                    monitor.record_partial_stage(plan.run_dir, stage_name)
                    last = monitor.partial_stages[-1] if monitor.partial_stages else None
                    logger.info(
                        "Recorded partial stage %s: %d completed chunks, %s spent",
                        stage_name,
                        last.n_chunks if last else 0,
                        (
                            f"${last.total_usd:.4f}"
                            if last is not None and last.total_usd is not None
                            else "an unpriced amount"
                        ),
                    )
            cost_report = monitor.cost_report()
            cost_report["run_id"] = config.run_id
            cost_report["dry_run"] = config.cost_monitor_dry_run
            # budget_exceeded is already computed correctly by monitor.cost_report()
            # based on total_usd > budget_usd
            cost_report["abort_stage"] = budget_abort_stage
            # In dry-run mode, abort_stage is None but we track which stages exceeded
            # the budget for post-mortem analysis. In abort mode, abort_stage is set
            # and budget_exceeded_stages will contain all stages up to and including
            # the abort stage.
            cost_report["budget_exceeded_stages"] = budget_exceeded_stages
            if config.pipeline_version == PIPELINE_V27:
                # T-030 QA4 M1: the v2.7 stages' raw token/call counts, unpriced.
                # They are NOT in total_usd / llm_total_usd (no v2.7 stage
                # pricing yet); None when no v2.7 stage finished.
                cost_report[V27_USAGE_KEY] = summary.get(V27_USAGE_KEY)
                # PI ruling 1 a: budget_usd, budget_exceeded and total_usd cover
                # Stages 1-4 only on a v2.7 run.
                cost_report[V27_BUDGET_SCOPE_KEY] = V27_BUDGET_SCOPE
                # RC-D-021 cost_monitor hunks: the priced parts of each v2.7 stage, read
                # read-only from its journals (an unreadable journal is listed per stage);
                # outside total_usd. The catch below is a last-resort backstop only.
                if v27 is not None:
                    try:
                        cost_report[V27_COST_KEY] = _v27_cost_block(
                            plan.run_dir, summary, v27.settings.jev_model,
                            v27.settings.extractor_model, v27.settings.x35_model)
                    except Exception:
                        logger.exception("v2.7 stage pricing failed for %s (non-fatal)", plan.run_dir)
                        cost_report[V27_COST_KEY] = None
            # Include preflight vs actual comparison if preflight was run
            if config.preflight_estimate_usd is not None and cost_report["total_usd"] is not None:
                actual_usd = cost_report["total_usd"]
                preflight_est = config.preflight_estimate_usd
                ratio = actual_usd / preflight_est if preflight_est > 0 else 0
                cost_report["vs_preflight_estimate"] = {
                    "preflight_est_usd": preflight_est,
                    "actual_usd": actual_usd,
                    "ratio": round(ratio, 2),
                }
            cost_report_path = plan.run_dir / "_cost_report.json"
            cost_report_path.write_text(
                json.dumps(cost_report, indent=2, ensure_ascii=False),
                encoding="utf-8",
            )
            logger.info(
                "Cost report persisted: %s (total: $%.4f USD)",
                cost_report_path,
                cost_report["total_usd"],
            )
            # Thread the cost report into the summary dict so the CLI can use it
            # without re-reading from disk (fix: avoids redundant I/O).
            summary["_cost_report"] = cost_report
        except Exception:
            logger.exception(
                "cost_report persistence failed for %s (non-fatal)", plan.run_dir
            )
