"""Minimal per-run attrition ledger (Session F.2, 2026-06-10, review F4/F15).

A flat, append-only JSONL at ``runs/<run_id>/_attrition.jsonl`` recording one
record per (institution, stage, reason) wherever the pipeline drops or degrades
an institution or page: Serper request failures (review F1), scrape failures,
empty/near-empty page drops (review F5), Stage 2/3/5 parse failures (review
F15), and page-text truncations (review F3). Run-scoped and underscore-prefixed
like ``_state/`` (researcher-confirmed path, 2026-06-10).

This is the F4/F15 *accounting floor* only, and the ledger remains a side-table
rather than part of the public CSV contract.

What was Decision D2 (Phase 2) — how never-reached institutions are represented
in the output CSVs — was ruled by the PI on 2026-08-25 and is now asserted in
``docs/data_dictionary.md`` under "Grain": such an institution has **no row in
any of the three Stage-7 CSVs**, and is carried downstream by
``institution_report.csv``'s ``final_status`` instead. That makes this ledger the
explanation of *where* coverage was lost, not the record of *whether* it was —
which is the role the data dictionary points readers here for.

Idempotence (resume): records are deduplicated on the stable key
``(institution_id, stage, reason, url)``. A stage that re-runs on resume (e.g.
``build_extract_jobs`` rebuilding the job list for chunk reconciliation) re-emits
the same truncation/empty-drop records; the dedup guard makes the second write a
no-op so the ledger never double-counts. The per-record ``detail`` (free text,
e.g. an exception string) is intentionally outside the dedup key so a varying
message cannot defeat deduplication.
"""

from __future__ import annotations

import json
import sys
import threading
from collections.abc import Iterator
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

LEDGER_NAME = "_attrition.jsonl"

# Per-run dedup cache: str(run_dir) -> set of (institution_id, stage, reason, url)
# keys already on disk. Lazily seeded from the existing file on first touch so
# the guard survives a process restart (resume).
_seen: dict[str, set[tuple[str, str, str, str]]] = {}

# Stage-4 concurrency thread-safety (2026-07): record() is called from worker
# threads. Without a lock two races corrupt the ledger — the lazy _load_seen
# seeding (two threads both build and assign _seen[key]) and record()'s
# check-then-act (two threads both pass `key not in seen`, both append →
# double-count). A single re-entrant module lock serializes the seed, the dedup
# check, the file append, and the seen.add so each record is atomic. Attrition
# writes are rare next to network I/O, so serializing them is free in practice.
_lock = threading.RLock()

# Deferred institutions (per-page stage parallelism, 2026-11-28): while an
# institution is registered here (``defer``), ``record`` holds its records in
# memory instead of appending them, and ``flush`` appends them later, in the
# order they were recorded. The per-page stage registers each institution it
# runs on a worker thread and flushes them in input order, so the ledger's
# line order is the serial path's whatever order the workers finish in. Keyed
# by (run_dir, institution_id), not by thread: the stage's own helper threads
# (e.g. ``run_page_code_stage``'s pool) record on that institution's behalf.
# Nothing is registered outside that stage, so every other caller is unchanged.
_deferred: dict[tuple[str, str], Deferred] = {}
# The reading side is per thread (``reading_as``): ``read_records`` on that
# thread sees its institution's held records too, after ``before_read``.
_reader = threading.local()


def ledger_path(run_dir: Path) -> Path:
    return run_dir / LEDGER_NAME


def _dedup_key(institution_id: str, stage: str, reason: str, url: str | None) -> tuple[str, str, str, str]:
    return (institution_id, stage, reason, url or "")


def _iter_lines(path: Path) -> Iterator[str]:
    """The ledger's non-empty lines, stripped, one at a time; nothing if the file is absent.

    Splits exactly where ``read_text().splitlines()`` does, without holding the file.
    """
    if not path.exists():
        return
    with path.open(encoding="utf-8") as f:
        for physical in f:
            for line in physical.splitlines():
                line = line.strip()
                if line:
                    yield line


def _shared(value: Any) -> Any:
    """One copy per distinct string: a ledger repeats its ids, stages and reasons many times."""
    return sys.intern(value) if type(value) is str else value


def _load_seen(run_dir: Path) -> set[tuple[str, str, str, str]]:
    key = str(run_dir)
    with _lock:
        cached = _seen.get(key)
        if cached is not None:
            return cached
        seen: set[tuple[str, str, str, str]] = set()
        for line in _iter_lines(ledger_path(run_dir)):
            try:
                rec = json.loads(line)
            except json.JSONDecodeError:
                continue
            seen.add(
                _dedup_key(
                    _shared(rec.get("institution_id", "")),
                    _shared(rec.get("stage", "")),
                    _shared(rec.get("reason", "")),
                    rec.get("url"),
                )
            )
        _seen[key] = seen
        return seen


def _utc_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def record(
    run_dir: Path,
    *,
    institution_id: str,
    stage: str,
    reason: str,
    url: str | None = None,
    detail: str | None = None,
    **extra: Any,
) -> bool:
    """Append one attrition record; return True if written, False if deduped.

    ``reason`` must be a stable short code (e.g. ``"serper_request_failed"``,
    ``"empty_page_dropped"``, ``"page_text_truncated"``, ``"parse_failed"``) —
    it participates in the dedup key. ``detail`` carries variable text (an
    exception string, the original length, etc.) and does not.

    Append-only: a single JSONL line written under ``open(..., "a")`` is atomic
    enough for this accounting side-table (it is never read back to drive resume
    correctness). The dedup guard prevents resume double-counting.
    """
    run_dir = Path(run_dir)
    key = _dedup_key(institution_id, stage, reason, url)
    with _lock:
        held = _deferred.get((str(run_dir), institution_id))
        if held is not None:  # a deferred institution: kept for ``flush``, deduped as if written
            if key in _load_seen(run_dir) or key in held.keys:
                return False
            rec = _record_doc(institution_id, stage, reason, url, detail, extra)
            # serialized now, as the direct path writes it (a later change to ``extra`` is not seen)
            held.records.append((key, json.dumps(rec, ensure_ascii=False) + "\n"))
            held.keys.add(key)
            return True
    # Hold the module lock across the whole check-then-act: dedup check, file
    # append, and seen.add must be atomic so concurrent workers cannot both pass
    # the `key not in seen` guard and double-write (see _lock).
    with _lock:
        seen = _load_seen(run_dir)
        if key in seen:
            return False
        rec = _record_doc(institution_id, stage, reason, url, detail, extra)
        run_dir.mkdir(parents=True, exist_ok=True)
        with open(ledger_path(run_dir), "a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        seen.add(key)
        return True


def _record_doc(institution_id: str, stage: str, reason: str, url: str | None, detail: str | None,
                extra: dict[str, Any]) -> dict[str, Any]:
    rec: dict[str, Any] = {
        "ts": _utc_iso(),
        "institution_id": institution_id,
        "stage": stage,
        "reason": reason,
    }
    if url is not None:
        rec["url"] = url
    if detail is not None:
        rec["detail"] = detail
    rec.update(extra)
    return rec


class Deferred:
    """One institution's records held back by :func:`defer` until :func:`flush`."""

    def __init__(self, run_dir: Path, institution_id: str) -> None:
        self.run_dir = Path(run_dir)
        self.institution_id = institution_id
        self.records: list[tuple[tuple[str, str, str, str], str]] = []  # (dedup key, ledger line)
        self.keys: set[tuple[str, str, str, str]] = set()


def defer(run_dir: Path, institution_id: str) -> Deferred:
    """Hold this institution's records (``record``) in memory until :func:`flush` appends them.

    Used by the per-page stage when it runs institutions in parallel, so the
    ledger keeps the serial line order. Refuses an institution already held.
    """
    held = Deferred(run_dir, institution_id)
    with _lock:
        slot = (str(held.run_dir), institution_id)
        if slot in _deferred:
            raise RuntimeError(f"attrition records of {institution_id} are already deferred")
        _deferred[slot] = held
    return held


def flush(held: Deferred) -> None:
    """Append ``held``'s records in recorded order (deduped against the ledger) and stop deferring it."""
    with _lock:
        _deferred.pop((str(held.run_dir), held.institution_id), None)
        if not held.records:
            return
        seen = _load_seen(held.run_dir)
        lines = []
        for key, line in held.records:
            if key not in seen:
                lines.append(line)
                seen.add(key)
        held.records = []
        if lines:
            held.run_dir.mkdir(parents=True, exist_ok=True)
            with open(ledger_path(held.run_dir), "a", encoding="utf-8") as f:
                f.write("".join(lines))


class reading_as:  # noqa: N801 - a context manager used as a statement
    """On this thread, :func:`read_records` also returns ``held``'s records, after ``before_read()``.

    ``before_read`` lets the caller wait until every record the serial path would
    already have written is on disk (the per-page stage waits for the earlier
    institutions to be flushed).
    """

    def __init__(self, held: Deferred, before_read: Any = None) -> None:
        self.held, self.before_read = held, before_read

    def __enter__(self) -> Deferred:
        self._previous = getattr(_reader, "ctx", None)
        _reader.ctx = self
        return self.held

    def __exit__(self, *exc: Any) -> None:
        _reader.ctx = self._previous


def ensure_ledger(run_dir: Path) -> Path:
    """Create an empty ledger file if absent so its presence is guaranteed.

    A live run always has an attrition ledger; an empty file means "this run
    reached the ledger-aware code and dropped/degraded nothing", which is a
    different (and more trustworthy) signal than a missing file from pre-ledger
    code. Idempotent; seeds the dedup cache for the run.
    """
    run_dir = Path(run_dir)
    path = ledger_path(run_dir)
    if not path.exists():
        run_dir.mkdir(parents=True, exist_ok=True)
        path.touch()
    _load_seen(run_dir)
    return path


def iter_records(run_dir: Path) -> Iterator[dict[str, Any]]:
    """The records on disk, one at a time, in ledger order (for readers of a whole run).

    Unlike :func:`read_records` this never holds the ledger in memory, and it does
    not see records deferred by :func:`defer`: it is for reading a run from outside.
    """
    for line in _iter_lines(ledger_path(Path(run_dir))):
        yield json.loads(line)


def read_records(run_dir: Path) -> list[dict[str, Any]]:
    """Read all ledger records (test/inspection helper). Empty list if absent.

    On a thread inside :class:`reading_as` for this run, the deferred
    institution's records not yet flushed follow the ledger's.
    """
    ctx = getattr(_reader, "ctx", None)
    if ctx is not None and ctx.held.run_dir == Path(run_dir):
        if ctx.before_read is not None:
            ctx.before_read()
    else:
        ctx = None
    out: list[dict[str, Any]] = list(iter_records(run_dir))
    if ctx is not None:
        with _lock:
            out.extend(json.loads(line) for _key, line in ctx.held.records)
    return out


def _reset_cache() -> None:
    """Clear the dedup cache (test isolation only)."""
    with _lock:
        _seen.clear()


__all__ = ["LEDGER_NAME", "Deferred", "defer", "ensure_ledger", "flush", "iter_records", "ledger_path",
           "read_records", "reading_as", "record"]
