"""Institution-level final outcome ledger — persistence for
:mod:`g3o.report.outcomes`.

Writes ``runs/<run_id>/institution_report.jsonl`` (one JSON object per line,
one line per institution) and ``runs/<run_id>/institution_report.csv``
(flattened, for spreadsheet use).

Unlike :mod:`g3o.common.attrition`'s true incremental append-as-you-go
ledger, an institution's ``final_status`` is only knowable once the run has
advanced far enough to decide it (it needs a full pass over that
institution's on-disk artifacts, the attrition ledger, and the run's
``--stop-after`` config), so this module recomputes the full report via
:func:`g3o.report.outcomes.iter_institution_report` and rewrites both
files atomically (temp-file + ``os.replace``) each time it is called. The
JSONL *format* matches ``_attrition.jsonl`` (one record per line); the write
pattern is "regenerate the current, complete set" rather than a literal
single-line append, because there is no earlier partial version of an
institution's final status to append after.
"""

from __future__ import annotations

import csv
import json
import os
from collections.abc import Iterator
from pathlib import Path
from typing import Any

from g3o.common.paths import require_layout
from g3o.common.schema import INSTITUTION_REPORT_COLUMNS
from g3o.report.outcomes import iter_institution_report

REPORT_JSONL_NAME = "institution_report.jsonl"
REPORT_CSV_NAME = "institution_report.csv"


def report_jsonl_path(run_dir: Path) -> Path:
    return run_dir / REPORT_JSONL_NAME


def report_csv_path(run_dir: Path) -> Path:
    return run_dir / REPORT_CSV_NAME


def write_institution_report(run_dir: str | Path) -> dict[str, Any]:
    """Compute and persist ``institution_report.{jsonl,csv}``.

    Returns a small summary: total institution count, counts per
    ``final_status`` bucket, and the full list of records.
    """
    run_dir = Path(run_dir)
    require_layout(run_dir)  # before the temp files are opened in it
    records: list[dict[str, Any]] = []
    counts: dict[str, int] = {}
    # Each record goes to both files as it is computed (no newline translation);
    # neither file is replaced before the last record is written.
    targets = (report_jsonl_path(run_dir), report_csv_path(run_dir))
    jsonl_tmp, csv_tmp = (path.with_name(path.name + ".tmp") for path in targets)
    try:
        with (open(jsonl_tmp, "w", encoding="utf-8", newline="") as jsonl_file,
              open(csv_tmp, "w", encoding="utf-8", newline="") as csv_file):
            writer = csv.DictWriter(csv_file, fieldnames=INSTITUTION_REPORT_COLUMNS, extrasaction="raise")
            writer.writeheader()
            for r in iter_institution_report(run_dir):
                records.append(r)
                counts[r["final_status"]] = counts.get(r["final_status"], 0) + 1
                jsonl_file.write(json.dumps(r, ensure_ascii=False) + "\n")
                writer.writerow({col: r.get(col) for col in INSTITUTION_REPORT_COLUMNS})
        for tmp, path in zip((jsonl_tmp, csv_tmp), targets, strict=True):
            os.replace(tmp, path)
    finally:
        for tmp in (jsonl_tmp, csv_tmp):
            tmp.unlink(missing_ok=True)

    return {
        "n_institutions": len(records),
        "counts_by_final_status": counts,
        "records": records,
    }


def iter_report_records(run_dir: str | Path) -> Iterator[dict[str, Any]]:
    """The records of ``institution_report.jsonl``, one at a time; nothing if absent."""
    path = report_jsonl_path(Path(run_dir))
    if not path.exists():
        return
    with path.open(encoding="utf-8") as f:
        for physical in f:
            for line in physical.splitlines():  # as read_text().splitlines() splits it
                line = line.strip()
                if line:
                    yield json.loads(line)


def read_institution_report(run_dir: str | Path) -> list[dict[str, Any]]:
    """Read back ``institution_report.jsonl`` (test/inspection helper)."""
    return list(iter_report_records(run_dir))


__all__ = [
    "REPORT_CSV_NAME",
    "REPORT_JSONL_NAME",
    "iter_report_records",
    "read_institution_report",
    "report_csv_path",
    "report_jsonl_path",
    "write_institution_report",
]
