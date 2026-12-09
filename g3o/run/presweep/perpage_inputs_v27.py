"""v2.7 per-page inputs from the stored scrape artifacts (T-030, PI ruling D1 a, 2026-11-11).

D1 a: "T-030 then builds ``PageInput`` from the stored scrape artifact, with
fields copied verbatim from ``RenderedPage`` and the master row, and
``page_id = url_hash(url)`` (the existing per-page key in
``stage_page_code.artifact_path``)." This module is the default
``perpage_inputs`` of :class:`g3o.run.presweep.orchestrator.V27Dispatch`; an
injected callable still wins (the seam is kept for tests and for the values
no producer supplies yet).

Per institution (sample order; pages in the order Stage 4 stored them,
:class:`g3o.run.presweep.stage_scrape.ScrapedPages`):

- ``PageInput``: ``page_id`` = :func:`g3o.extract.batch.url_hash` of
  ``RenderedPage.url``; ``url``, ``title``, ``text``, ``chrome_text``,
  ``links``, ``email_links`` verbatim from the ``RenderedPage`` (lists as
  tuples, ``None`` kept as "not measured"); ``institution_id`` the Stage 4 key
  (:func:`~g3o.run.presweep.records.synth_institution_id`), ``institution``,
  ``country``, ``level_of_government`` the master row's ``institution_name``,
  ``country``, ``government_level`` (through
  :func:`~g3o.run.presweep.records.institution_record`); ``institution_type``,
  ``disambiguation`` the master row's cells of the same names, ``None`` when
  blank or absent (o1124 Change 1, approved 2026-11-24); ``has_metadata_date``
  from A1 (:func:`g3o.common.source_fields.page_has_metadata_date` on
  ``RenderedPage.metadata_dates`` and the URL, with the page's recorded UTC
  ``fetch_metadata.access_date``).
- :class:`PageSourceFields` (carried as ``PageUpstream.page_fields``): the
  page-level T-015 values a stored page fixes before coding: X28
  ``source_url`` / ``source_access_date``, A1 the deterministic publication
  date (only when A1 finds one; otherwise the T-022 quote step owns the date
  and nothing is computed here), A2 the archive-address test, A3
  ``source_language`` (main text only), A4 ``syndication_group`` from
  :func:`g3o.common.syndication.group_rendered_pages` over this institution's
  pages only (``institution_id=``).
- ``PageUpstream.artifact_path`` / ``segments`` ``None``: A5
  (:func:`g3o.persist.page_artifact.write_page_artifact`) writes the page
  artifact in the per-page stage (PI ruling A5.1 a).
- ``InstitutionUpstream.independence_groups`` ``None``: produced in Stage 6
  (A7, :func:`g3o.run.presweep.stage_validate_v27.independence_groups_of`).
- ``PerPageInstitution``: ``run_id`` from the run manifest,
  ``institution_uid`` from the manifest's ``institution_uids`` block
  (:func:`g3o.common.paths.institution_uid_map`), ``institution`` the six
  identity columns of the stored ``institution.json`` (planning writes the
  master-row projection plus ``institution_search_languages`` there; the five
  master columns must equal the sample row's, else refused), ``country`` the
  master row's ``country``.

``PageUpstream.followed`` is ``False`` on every page built here: these are the
searched pages (PI ruling 61 a: ``searched``). The pages the T-025 follow leg
fetches are built in the per-page stage (:mod:`g3o.run.presweep.follow_v27`,
``followed=True`` with their hop), from their stored ``RenderedPage`` by
:func:`rendered_page_input` and :func:`page_source_fields`, as here.

Not produced here, and still refused exactly where they were (no value is
invented): ``InstitutionUpstream.merged_values`` (A8). ``activity_values`` /
``source_values`` / ``codes`` stay ``None``: the T-015 source-row assembler
(:mod:`g3o.run.presweep.source_row_v27`, PI ruling 35 a) builds them in the
per-page stage after coding, and still refuses the row items listed by
:func:`~g3o.run.presweep.source_row_v27.unproduced_items`.
``PageSourceFields.text_source`` is ``new_run`` (PI ruling 62 a: this builder is
the new-run path). :func:`require_complete` raises the per-page
stage's own ``MissingUpstreamError`` for the follow values and the refused row
items before any jev call is made, so a run on these inputs stops before
spending on coding it could never finish.
"""
from __future__ import annotations

import hashlib
import json
import logging
import multiprocessing
import os
import pickle
import re
import sys
from collections.abc import Iterable, Iterator, Mapping, Sequence
from concurrent.futures import Future, ProcessPoolExecutor
from concurrent.futures.process import BrokenProcessPool
from dataclasses import dataclass
from importlib.metadata import PackageNotFoundError
from importlib.metadata import version as _dist_version
from pathlib import Path
from typing import Any

from g3o.classify.jev_page_code import PageInput
from g3o.common import deployment
from g3o.common import source_fields as sf
from g3o.common.paths import MANIFEST_NAME, institution_dir, institution_uid_map
from g3o.common.syndication import group_rendered_pages
from g3o.extract.batch import url_hash
from g3o.persist.stage6_adapters import MissingUpstreamError
from g3o.run.presweep import source_row_v27 as srow
from g3o.run.presweep import stage_perpage_v27 as pp
from g3o.run.presweep.records import institution_record

#: The six identity columns ``PerPageInstitution.institution`` carries (response_v27).
IDENTITY_COLUMNS = ("institution_id", "institution_name", "country", "branch_of_government",
                    "level_of_government", "institution_search_languages")
INSTITUTION_FILE = "institution.json"

#: The producers the default builder still lacks (PI ruling 36 a): while this is
#: non-empty, ``orchestrator._require_v27_dispatch`` refuses a v2.7 run on the
#: default builder at entry, before any Stage 1-4 spend. Remove each entry when
#: its producer is wired into :func:`build_perpage_inputs`; once empty, the entry
#: refusal is gone and :func:`require_complete` remains the per-value guard.
#: The row-values entry names the row items the T-015 source-row assembler still refuses (PI ruling 35 a,
#: :func:`g3o.run.presweep.source_row_v27.unproduced_items`); it drops out once that is empty
#: (:func:`~g3o.run.presweep.source_row_v27.entry_refused_items`). PI ruling 97 b: an item refused only on some
#: pages' data (:data:`~g3o.run.presweep.source_row_v27.CONDITIONAL_ITEMS`) holds that institution in the
#: per-page stage and is no longer named here.
VALUES_MISSING = (f"{pp.VALUES_PRODUCER} (activity_values, source_values, codes); {srow.ASSEMBLER} "
                  f"refuses: {', '.join(srow.entry_refused_items())}")
#: The T-025 entry is gone: a URL tried and not fetched or a link not followed enters Stage 6 as a failed
#: unreviewed page and its source row (PI rulings 79 b / 96 a / 102 a, :func:`g3o.run.presweep.follow_v27.unread_products`).
MISSING_PRODUCERS: tuple[str, ...] = (
    *((VALUES_MISSING,) if srow.entry_refused_items() else ()),
)


@dataclass(frozen=True)
class PageSourceFields:
    """Page-level T-015 values fixed by the stored page before coding (D1 a).

    ``publication_date`` is ``None`` when A1 finds no metadata or URL date: the
    T-022 quote step then asks for the date and T-015 decides it after coding
    (:func:`g3o.common.source_fields.page_publication_date`), so nothing is set here.
    The T-015 source-row assembler (:mod:`g3o.run.presweep.source_row_v27`, PI
    ruling 35 a) reads them after coding when no row values are injected.
    """

    url: sf.FieldValue
    access_date: sf.FieldValue
    publication_date: sf.FieldValue | None
    archive_address: bool
    language: sf.FieldValue
    syndication_group: sf.FieldValue
    #: R-059 ``core.text_source`` (PI ruling 62 a); None: the builder did not say which run path it is.
    text_source: sf.FieldValue | None = None


def page_input(page: Any, row: Mapping[str, Any], *, institution_id: str) -> PageInput:
    """``PageInput`` of one stored ``RenderedPage``: its fields verbatim, ``page_id = url_hash(url)``."""
    record = institution_record(dict(row))
    return rendered_page_input(page, institution_id=institution_id, institution=record["institution_name"],
                               country=record["country"], level_of_government=record["level_of_government"],
                               institution_type=_recorded(record["institution_type"]),
                               disambiguation=_recorded(record["disambiguation"]))


def _recorded(value: Any) -> str | None:
    """A master cell as recorded, or ``None`` when blank or absent (o1124 Change 1)."""
    return value if isinstance(value, str) and value.strip() else None


def rendered_page_input(page: Any, *, institution_id: str, institution: str, country: str | None,
                        level_of_government: str | None, institution_type: str | None = None,
                        disambiguation: str | None = None) -> PageInput:
    """``PageInput`` of one ``RenderedPage`` given the master values (D1 a; also the followed pages, T-025)."""
    return PageInput(
        page_id=url_hash(page.url),
        institution_id=institution_id,
        institution=institution,
        country=country,
        level_of_government=level_of_government,
        url=page.url,
        title=page.title,
        text=page.text,
        chrome_text=page.chrome_text,
        links=None if page.links is None else tuple(page.links),
        has_metadata_date=sf.page_has_metadata_date(page.metadata_dates, page.url,
                                                    access_date=page.fetch_metadata.access_date),
        email_links=None if page.email_links is None else tuple(page.email_links),
        first_heading=getattr(page, "first_heading", None),  # Def7; None on a pre-change record
        institution_type=institution_type,
        disambiguation=disambiguation,
    )


def page_source_fields(page: Any, grouping: Any, page_id: str) -> PageSourceFields:
    """The A1-A4 / X28 values of one stored page (access date: its UTC ``fetch_metadata.access_date``).

    This builder is the new-run path (pages scraped by this run's Stage 4), so
    ``text_source`` is ``new_run`` (PI ruling 62 a).
    """
    access = page.fetch_metadata.access_date
    date = None
    if sf.page_has_metadata_date(page.metadata_dates, page.url, access_date=access):
        date = sf.page_publication_date(page.metadata_dates, page.url, None, None, access_date=access)
    return PageSourceFields(
        url=sf.source_url(page.url),
        access_date=sf.source_access_date(access),
        publication_date=date,
        archive_address=sf.source_archive_address(page.url),
        language=sf.source_language_of_page(page),
        syndication_group=sf.syndication_group_for(grouping, page_id),
        text_source=sf.text_source(sf.TEXT_SOURCE_NEW_RUN),
    )


def _identity(run_dir: Path, row: Mapping[str, Any], inst_id: str) -> dict[str, Any]:
    path = institution_dir(run_dir, inst_id) / INSTITUTION_FILE
    if not path.exists():
        raise MissingUpstreamError(f"planning {INSTITUTION_FILE} (master identity columns)", [inst_id])
    stored = json.loads(path.read_text(encoding="utf-8"))
    record = institution_record(dict(row))
    drift = sorted(c for c in IDENTITY_COLUMNS[:-1] if stored.get(c) != record[c])
    if drift:
        raise ValueError(f"{inst_id}: {INSTITUTION_FILE} differs from the master row on {drift}")
    if "institution_search_languages" not in stored:
        raise MissingUpstreamError(f"planning {INSTITUTION_FILE} (institution_search_languages)", [inst_id])
    return {c: stored[c] for c in IDENTITY_COLUMNS}


#: The page attributes :func:`_fields_of` reads (through ``group_rendered_pages`` and
#: :func:`page_source_fields`); the memo fingerprint covers exactly these, so a later pass reuses an
#: institution's fields only when every input they are computed from is unchanged.
FIELD_INPUTS = ("url", "text", "fetch_metadata", "metadata_dates")
#: Environment variable: worker processes for the first pass's A3/A4 computation (1 = serial).
WORKERS_ENV = "G3O_V27_INPUT_WORKERS"
DEFAULT_PREPASS_WORKERS = 1  # pool is opt-in: set G3O_V27_INPUT_WORKERS after measuring memory (review a1b415f item 3)
#: Below this many institutions to compute, the first pass stays serial (a pool costs more to start).
PARALLEL_MIN_INSTITUTIONS = 64
_LOG = logging.getLogger(__name__)
#: RC-D-053 s61 (c): the persisted pre-pass memo, ``<run_dir>/MEMO_DIR/<key12>/<inst_id>.bin`` (procedural; the
#: archive leg leaves this folder out of the run bundle)
MEMO_DIR = "_v27_inputs_memo"
MEMO_FORMAT = "g3o-v27-input-fields-memo-v1"
#: the installed distributions whose versions key the persisted memo (A3 lingua, the models, the matcher)
MEMO_DISTRIBUTIONS = ("lingua-language-detector", "pydantic", "rapidfuzz")
_MEMO_NAME = re.compile(r"[A-Za-z0-9._-]{1,200}")


def prepass_workers() -> int:
    """The first pass's worker count from :data:`WORKERS_ENV` (unset or blank: :data:`DEFAULT_PREPASS_WORKERS`)."""
    raw = os.environ.get(WORKERS_ENV, "").strip()
    if not raw:
        return DEFAULT_PREPASS_WORKERS
    try:
        n = int(raw)
    except ValueError:
        n = 0
    if n < 1:
        raise ValueError(f"{WORKERS_ENV}={raw!r}: expected a positive integer (1 = serial)")
    return n


def _fields_of(inst_id: str, ids: Sequence[str], pages: Sequence[Any]) -> list[PageSourceFields]:
    """One institution's :class:`PageSourceFields`, in page order (A4 grouping over its pages, then A1-A3)."""
    grouping = group_rendered_pages(dict(zip(ids, pages, strict=True)), institution_id=inst_id)
    return [page_source_fields(p, grouping, i) for i, p in zip(ids, pages, strict=True)]


def _fingerprint(inst_id: str, ids: Sequence[str], pages: Sequence[Any]) -> bytes:
    """BLAKE2b of everything :func:`_fields_of` reads (:data:`FIELD_INPUTS`).

    ``repr`` of plain values and of pydantic models is complete and deterministic within one
    interpreter version, which is all the memo needs. RC-D-053 s61 (c): the persisted memo
    (:func:`memo_key`) is keyed on the interpreter version too; a repr that differed between
    processes would only cause a miss, never a stale hit.
    """
    doc = repr((inst_id, list(ids), [tuple(getattr(p, a) for a in FIELD_INPUTS) for p in pages]))
    return hashlib.blake2b(doc.encode("utf-8", "surrogatepass"), digest_size=32).digest()


_WORKER_SCRAPED: Any = None


def _worker_init(scraped_blob: bytes) -> None:
    global _WORKER_SCRAPED
    _WORKER_SCRAPED = pickle.loads(scraped_blob)


def _worker_fields(inst_id: str) -> tuple[bytes, bytes] | None:
    """In a pool worker: read one institution's stored pages and compute its fields.

    Returns ``(fingerprint, pickled fields)``. The main process uses them only when the
    fingerprint equals that of the pages it read itself; otherwise, or on any worker error,
    it computes them serially, so every exception is raised by the serial code, in order.
    """
    pages = list(_WORKER_SCRAPED.get(inst_id) or ())
    if not pages:
        return None
    ids = [url_hash(p.url) for p in pages]
    return _fingerprint(inst_id, ids, pages), pickle.dumps(_fields_of(inst_id, ids, pages),
                                                           pickle.HIGHEST_PROTOCOL)


class _Prefetch:
    """The first pass's bounded process pool: institutions submitted in sample order, a window ahead."""

    def __init__(self, inst_ids: Sequence[str], scraped_blob: bytes, workers: int) -> None:
        ctx = multiprocessing.get_context("spawn")  # one start method everywhere; never forks a threaded parent
        self._pool = ProcessPoolExecutor(max_workers=workers, mp_context=ctx, initializer=_worker_init,
                                         initargs=(scraped_blob,))
        self._ids, self._next, self._window = list(inst_ids), 0, workers * 4
        self._futures: dict[str, Future[Any]] = {}
        self.broken = False

    def _fill(self) -> None:
        while not self.broken and self._next < len(self._ids) and len(self._futures) < self._window:
            inst_id = self._ids[self._next]
            self._next += 1
            if inst_id not in self._futures:
                self._futures[inst_id] = self._pool.submit(_worker_fields, inst_id)

    def result(self, inst_id: str) -> tuple[bytes, bytes] | None:
        """The worker's result for ``inst_id``, or ``None`` (not submitted, worker error, broken pool)."""
        self._fill()
        fut = self._futures.pop(inst_id, None)
        if fut is None:
            return None
        try:
            got = fut.result()
        except BrokenProcessPool:
            if not self.broken:
                _LOG.warning("v2.7 inputs pre-pass: worker pool broke; computing the rest serially")
            self.broken = True
            return None
        except Exception:  # noqa: BLE001 -- recomputed serially by the caller, which raises it there
            return None
        self._fill()
        return got

    def skip(self, inst_id: str) -> None:
        """Drop ``inst_id``'s pending result (the main process read no page for it)."""
        fut = self._futures.pop(inst_id, None)
        if fut is not None:
            fut.cancel()
        self._fill()

    def close(self) -> None:
        self._pool.shutdown(wait=True, cancel_futures=True)


def _codebook_sha256() -> str:
    """The sha256 of the codebook :mod:`g3o.common.source_fields` computes with."""
    return sf.default_vocab().codebook_sha256


def memo_key() -> dict[str, Any] | None:
    """RC-D-053 s61 (c): what a persisted pre-pass memo entry must match, or None (persistence off).

    A stale entry must be impossible, not merely unlikely: the deployed commit (a clean git checkout only;
    unknown or dirty switches persistence off), the interpreter version, the installed versions of
    :data:`MEMO_DISTRIBUTIONS`, the codebook ``source_fields`` loads and :data:`MEMO_FORMAT`. Each entry also
    carries its institution's page fingerprint (:func:`_fingerprint`), checked on every read."""
    try:
        status = deployment.deployment_status(check_remote=False)
        if not status.get("commit") or status.get("dirty") is not False:
            # RC-D-053 s74: say why the persisted memo is off (a resume then rebuilds the whole pre-pass)
            reason = ("no deployed commit (git unavailable or failed)" if not status.get("commit")
                      else "checkout is dirty" if status.get("dirty") else "dirty state unknown (git failed)")
            _LOG.warning("v2.7 inputs memo: not persisted (%s); a resume recomputes the pre-pass", reason)
            return None
        versions = {name: _dist_version(name) for name in MEMO_DISTRIBUTIONS}
        codebook = _codebook_sha256()
    except (PackageNotFoundError, OSError, ValueError) as exc:
        _LOG.warning("v2.7 inputs memo: not persisted (%s: %s)", type(exc).__name__, exc)
        return None
    return {"format": MEMO_FORMAT, "commit": status["commit"], "python": sys.version, "distributions": versions,
            "codebook_sha256": codebook}


def _memo_digest(key: Mapping[str, Any]) -> str:
    return hashlib.sha256(json.dumps(key, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()


def _write_memo(path: Path, raw: bytes) -> None:
    """Atomic: a temporary file (fsynced), then ``os.replace``; a crash leaves no partial entry under ``path``."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f"{path.name}.tmp.{os.getpid()}")
    try:
        with tmp.open("wb") as stream:
            stream.write(raw)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(tmp, path)
    finally:
        if tmp.exists():
            tmp.unlink()


class PerPageInputs(Iterable[pp.PerPageInstitution]):
    """The default builder's output: lazy and re-iterable, one institution at a time.

    Each iteration walks the sample afresh and reads one institution's stored
    pages from ``scraped`` only when that institution is reached, so (as
    :class:`~g3o.run.presweep.stage_scrape.ScrapedPages` intends) only one
    institution's page text is live at a time. Re-iterable so a cheap first pass
    (:func:`require_complete`, which keeps no page text) can refuse incomplete
    inputs, and every builder error, before the per-page stage's first paid call;
    the second pass then feeds the stage. Each pass re-reads the artifacts and
    rebuilds every ``PageInput``, page key and identity check.

    Speed (procedural; no value changes): the :class:`PageSourceFields` (A3 lingua and A4
    MinHash, nearly all of the build time) are kept per institution once computed, pickled
    (no page text), with a fingerprint of the page inputs they come from
    (:data:`FIELD_INPUTS`). A later pass reuses them only when the pages it read give the same
    fingerprint, and otherwise recomputes them as before. The first pass may compute them
    ahead in a bounded process pool (``workers``, :func:`prepass_workers`); every check and
    every exception stays in this process, in sample order: a worker's result is only a
    precomputed value, used when its fingerprint matches.

    RC-D-053 s61 (b, c): an institution with no stored page is never queued to a pool after the
    pass that found it empty, so the run pass, with every other institution memoised, starts no
    second pool. The memo is also persisted in the run folder (:data:`MEMO_DIR`, keyed by
    :func:`memo_key`), so a resume on the same clean commit reads it instead of recomputing; a
    missing, unreadable or mismatched entry is recomputed serially, exactly as before, and rewritten.
    Read order: the in-process memo, the disk, the pool's result, the serial computation.
    """

    def __init__(self, run_dir: Path, sample: Sequence[Mapping[str, Any]], scraped: Mapping[str, Any],
                 run_id: str, uids: Mapping[str, str], workers: int = 1) -> None:
        self._run_dir, self._sample, self._scraped = run_dir, sample, scraped
        self._run_id, self._uids = run_id, uids
        self._workers = workers
        self._memo: dict[str, tuple[bytes, bytes]] = {}
        #: RC-D-053 s61 (b): institutions whose stored page list was empty on a pass
        self._empty: set[str] = set()
        self._disk: tuple[dict[str, Any], Path] | None | bool = False  # False: not yet resolved

    def _memo_store(self) -> tuple[dict[str, Any], Path] | None:
        """RC-D-053 s61 (c): ``(key, folder)`` of the persisted memo, or None (off for this process)."""
        if self._disk is False:
            key = memo_key()
            self._disk = None if key is None else (key, self._run_dir / MEMO_DIR / _memo_digest(key)[:12])
        return self._disk  # type: ignore[return-value]

    def _memo_path(self, inst_id: str) -> Path | None:
        store = self._memo_store()
        if store is None or not _MEMO_NAME.fullmatch(inst_id):
            return None
        return store[1] / f"{inst_id}.bin"

    def _read_memo(self, inst_id: str, fp: bytes) -> tuple[bytes, bytes] | None:
        """A persisted entry for ``inst_id`` matching the key and ``fp``, unpickled once to check it; else None."""
        path = self._memo_path(inst_id)
        if path is None or not path.exists():
            return None
        try:
            raw = path.read_bytes()
            head, blob = raw.split(b"\n", 1)
            header = json.loads(head.decode("utf-8"))
            store = self._memo_store()
            if (store is None or header.get("format") != MEMO_FORMAT or header.get("key") != store[0]
                    or header.get("inst_id") != inst_id or header.get("fingerprint_hex") != fp.hex()
                    or header.get("fields_sha256") != hashlib.sha256(blob).hexdigest()):
                raise ValueError("header does not match this process's key, the pages read or the stored bytes")
            pickle.loads(blob)
        except Exception as exc:  # noqa: BLE001 -- an optimisation, never a gate: recomputed serially
            _LOG.warning("v2.7 inputs memo: %s not used (%s: %s); recomputing", path.name, type(exc).__name__, exc)
            return None
        return fp, blob

    def _write_memo_entry(self, inst_id: str, hit: tuple[bytes, bytes]) -> None:
        path = self._memo_path(inst_id)
        store = self._memo_store()
        if path is None or store is None:
            return
        header = {"format": MEMO_FORMAT, "key": store[0], "inst_id": inst_id, "fingerprint_hex": hit[0].hex(),
                  "fields_sha256": hashlib.sha256(hit[1]).hexdigest()}
        try:
            _write_memo(path, json.dumps(header, sort_keys=True, ensure_ascii=False).encode("utf-8") + b"\n" + hit[1])
        except OSError as exc:  # never a gate
            _LOG.warning("v2.7 inputs memo: %s not written (%s)", path.name, exc)

    def _persisted(self, inst_id: str) -> bool:
        path = self._memo_path(inst_id)
        return path is not None and path.exists()

    def _prefetch(self) -> _Prefetch | None:
        if self._workers < 2:
            return None
        todo: list[str] = []
        queued: set[str] = set()
        for row in self._sample:
            try:
                inst_id = institution_record(dict(row))["institution_id"]
            except Exception:  # noqa: BLE001 -- the pass itself raises it when it reaches this row
                break
            if inst_id in self._empty or self._persisted(inst_id):  # RC-D-053 s61 (b, c): nothing to compute
                continue
            if inst_id not in self._memo and inst_id not in queued:  # a repeat is served from the memo
                queued.add(inst_id)
                todo.append(inst_id)
        if len(todo) < PARALLEL_MIN_INSTITUTIONS:
            return None
        try:
            blob = pickle.dumps(self._scraped, pickle.HIGHEST_PROTOCOL)
        except Exception as exc:  # noqa: BLE001 -- e.g. an injected mapping that cannot cross processes
            _LOG.warning("v2.7 inputs pre-pass: scraped pages not picklable (%s); serial", exc)
            return None
        return _Prefetch(todo, blob, self._workers)

    def _fields(self, inst_id: str, ids: list[str], pages: list[Any],
                prefetch: _Prefetch | None) -> list[PageSourceFields]:
        fp = _fingerprint(inst_id, ids, pages)
        hit = self._memo.get(inst_id)
        if hit is not None and hit[0] == fp:
            return pickle.loads(hit[1])
        hit = self._read_memo(inst_id, fp)  # RC-D-053 s61 (c): a persisted entry, checked
        if hit is not None:
            self._memo[inst_id] = hit
            return pickle.loads(hit[1])
        if prefetch is not None:
            hit = prefetch.result(inst_id)
        if hit is not None and hit[0] == fp:
            self._memo[inst_id] = hit
            self._write_memo_entry(inst_id, hit)
            return pickle.loads(hit[1])
        fields = _fields_of(inst_id, ids, pages)  # the serial path: raises exactly as before
        self._memo[inst_id] = (fp, pickle.dumps(fields, pickle.HIGHEST_PROTOCOL))
        self._write_memo_entry(inst_id, self._memo[inst_id])
        return fields

    def __iter__(self) -> Iterator[pp.PerPageInstitution]:
        run_dir, uids = self._run_dir, self._uids
        prefetch = self._prefetch()
        try:
            for row in self._sample:
                inst_id = institution_record(dict(row))["institution_id"]
                pages = list(self._scraped.get(inst_id) or ())  # ScrapedPages parses on access: read once
                if not pages:  # ruling 37 a: skipped here; its outcome is decided from the run folder, as v2.5
                    self._empty.add(inst_id)  # RC-D-053 s61 (b): never queued to a later pass's pool
                    if prefetch is not None:
                        prefetch.skip(inst_id)
                    continue
                if inst_id not in uids:
                    raise MissingUpstreamError("run manifest (institution_uids)", [inst_id])
                inputs = [page_input(p, row, institution_id=inst_id) for p in pages]
                ids = [i.page_id for i in inputs]
                if len(set(ids)) != len(ids):
                    raise ValueError(f"{inst_id}: two stored pages share a URL (page_id = url_hash(url))")
                fields = self._fields(inst_id, ids, pages, prefetch)
                specs = [pp.PageSpec(i, pp.PageUpstream(followed=False,  # searched (ruling 61 a)
                                                        page_fields=f))
                         for i, f in zip(inputs, fields, strict=True)]
                identity = _identity(run_dir, row, inst_id)
                yield pp.PerPageInstitution(self._run_id, uids[inst_id], identity, identity["country"], specs,
                                            pp.InstitutionUpstream(independence_groups=None, merged_values=None))
        finally:
            if prefetch is not None:
                prefetch.close()


def build_perpage_inputs(run_dir: Path, sample: Sequence[Mapping[str, Any]], scraped: Mapping[str, Any],
                         bound: Any = None, instrument: Any = None) -> PerPageInputs:
    """Every scraped institution's :class:`~g3o.run.presweep.stage_perpage_v27.PerPageInstitution`, lazily.

    Builds what D1 a and the A producers settle and leaves every other upstream
    value ``None`` (refused downstream). An institution with no stored page is
    not built (nothing to code; ruling 37 a: its outcome is decided afterwards
    from the run folder, as v2.5 does). The run manifest (``run_id``, ``institution_uids``)
    is read here; each institution's pages only when :class:`PerPageInputs` is
    iterated. ``bound`` / ``instrument`` are accepted for the ``perpage_inputs``
    signature and not read.
    """
    del bound, instrument
    manifest = json.loads((run_dir / MANIFEST_NAME).read_text(encoding="utf-8"))
    run_id = manifest.get("run_id")
    if not run_id:
        raise MissingUpstreamError("run manifest (run_id)", [str(run_dir)])
    return PerPageInputs(run_dir, sample, scraped, str(run_id), institution_uid_map(run_dir),
                         workers=prepass_workers())


#: The ``PageSourceFields`` values the T-015 assembler reads, with the item each must carry.
PAGE_FIELD_ITEMS = (("url", sf.URL), ("access_date", sf.ACCESS_DATE), ("language", sf.LANGUAGE),
                    ("syndication_group", sf.SYNDICATION), ("text_source", sf.TEXT_SOURCE))


def page_fields_gaps(fields: Any) -> list[str]:
    """The wiring gaps of one page's ``PageSourceFields`` (PI ruling 97 b with 40 a), as the T-015 assembler
    would refuse them after coding: a value that is absent or not a ``FieldValue`` of its item
    (``source_row_v27._field``), and an ``archive_address`` that is not a bool (``source_type_value``)."""
    gaps = [f"{attr} ({item})" for attr, item in PAGE_FIELD_ITEMS
            if not isinstance(getattr(fields, attr, None), sf.FieldValue) or getattr(fields, attr).item_id != item]
    if not isinstance(getattr(fields, "archive_address", None), bool):
        gaps.append(f"archive_address ({sf.SOURCE_TYPE})")
    return gaps


def require_complete(institutions: Iterable[pp.PerPageInstitution],
                     keys: list[tuple[str, str]] | None = None) -> int:
    """Raise the per-page stage's ``MissingUpstreamError`` for values no producer supplies yet.

    The per-page stage refuses these only after coding a page (``failed_page`` /
    ``produce_page``); refusing here keeps the same refusal and spends nothing.
    One pass that keeps only page keys, never page text. Returns the page count.

    A None-only pre-check: ``followed`` must not be ``None``, and the row values
    must be injected (``activity_values``, ``source_values`` and ``codes`` not
    ``None``) or left wholly to the T-015 source-row assembler (all three ``None``
    with ``page_fields`` set; PI ruling 35 a), which is refused while the assembler
    still refuses an unproduced row item
    (:func:`g3o.run.presweep.source_row_v27.entry_refused_items`, named in the error;
    PI ruling 97 b: an item refused only on some pages' data holds that institution in
    the stage instead). Which keys injected values must cover (one per coded
    activity, or :data:`~g3o.run.presweep.stage_perpage_v27.NO_ACTIVITY`) is known
    only after coding, so key coverage is still checked by ``produce_page``.

    PI ruling 97 b with 40 a: a page left to the assembler must also carry every wiring
    input the assembler stops the stage on (:func:`page_fields_gaps`: the ``PageSourceFields``
    values, ``text_source`` included, and a bool ``archive_address``), since those refusals are
    no longer covered by the entry gate; a gap is refused here, before any paid call. (The run's
    official sites, the other wiring input, are loaded by ``run_perpage_v27`` before its first
    call, and its load refuses an unreadable record.)

    ``keys``, when given, receives ``(institution_id, page_id)`` for every page, in
    the order seen (the dispatch checks the run pass against it).
    """
    follow, values, fields = [], [], []
    n_pages = 0
    for inst in institutions:
        for spec in inst.pages:
            n_pages += 1
            if keys is not None:
                keys.append((inst.institution_id, spec.page.page_id))
            key = f"{inst.institution_id}/{spec.page.page_id}"
            up = spec.upstream
            if up.followed is None:
                follow.append(key)
            given = (up.activity_values, up.source_values, up.codes)
            assembled = up.page_fields is not None and all(v is None for v in given)  # ruling 35 a path
            if assembled:
                fields.extend(f"{key}:{gap}" for gap in page_fields_gaps(up.page_fields))
            if (assembled and srow.entry_refused_items()) or (not assembled and any(v is None for v in given)):
                values.append(key)
    if follow:
        raise MissingUpstreamError(pp.FOLLOW_PRODUCER, follow)
    if fields:
        raise MissingUpstreamError(f"{srow.PAGE_FIELDS} (wiring inputs of the T-015 assembler; PI rulings 97 b, "
                                   "40 a)", fields)
    if values:
        label = VALUES_MISSING if srow.entry_refused_items() else \
            f"{pp.VALUES_PRODUCER} (activity_values, source_values, codes)"
        raise MissingUpstreamError(label, values)
    return n_pages


def default_perpage_inputs(run_dir: Path, sample: Sequence[Mapping[str, Any]], scraped: Mapping[str, Any],
                           bound: Any, instrument: Any) -> PerPageInputs:
    """The v2.7 dispatch's default ``perpage_inputs`` (D1 a): the lazy :class:`PerPageInputs`.

    :func:`require_complete` is not run here: ``run_v27_dispatch`` runs it on the
    output of whichever builder is used (PI ruling 40 a), as a first pass over
    the lazy inputs (no page text kept) before any paid call, then iterates
    again to code.
    """
    return build_perpage_inputs(run_dir, sample, scraped, bound, instrument)


__all__ = ["DEFAULT_PREPASS_WORKERS", "FIELD_INPUTS", "IDENTITY_COLUMNS", "MISSING_PRODUCERS",
           "VALUES_MISSING", "WORKERS_ENV", "PageSourceFields", "prepass_workers",
           "PerPageInputs", "build_perpage_inputs", "default_perpage_inputs",
           "page_input", "page_source_fields", "rendered_page_input", "require_complete"]
