"""Stage 7 and the outcome report at full size: one institution in memory at a time, and
all three CSVs or none."""

from __future__ import annotations

import csv
import json
import os
import tracemalloc
from pathlib import Path

import pytest

from g3o.common import attrition
from g3o.common.institution_report import write_institution_report
from g3o.common.paths import institution_dir
from g3o.persist import writer
from g3o.persist.integrity import IntegrityError, validate_run_csvs
from tests._layout import layout_manifest
from tests.test_persist import _institution, _meta, _source, _stage_run_dir, _yes_response

OUTPUTS = ("g3o_activities_v1.csv", "g3o_activity_sources_v1.csv", "g3o_institution_summary_v1.csv")
#: One long cell per institution. Longer than the csv module's own 131,072-character limit,
#: which the integrity check must lift to read back what Stage 7 wrote.
CELL = 300_000


def _run(tmp_path: Path, n: int, *, cell: int = 10) -> Path:
    run_dir = tmp_path / "run"
    ids = [f"INST-{i:04d}" for i in range(1, n + 1)]
    run_dir.mkdir()
    _stage_run_dir(run_dir, {
        i: _yes_response(consolidation_metadata=_meta(institution_id=i),
                         institution=_institution(institution_id=i),
                         sources=[_source(source_url="https://example.gov/" + "x" * cell)])
        for i in ids
    })
    return run_dir


def _persist(run_dir: Path, **kw):
    return writer.write_run_csvs(run_dir, run_id="R1", run_model="m", run_date="2026-11-01", **kw)


def _final_files(run_dir: Path) -> dict[str, bytes]:
    return {p.name: p.read_bytes() for p in (run_dir / "final").iterdir()}


@pytest.mark.parametrize("reader", [_persist, write_institution_report])
def test_memory_does_not_hold_the_run(tmp_path: Path, reader) -> None:
    """The run is 40 institutions of 0.3 MB. Holding the payloads, the rows, or the CSV
    read back costs 12 MB or more; one institution at a time costs about 2 MB."""
    run_dir = _run(tmp_path, 40, cell=CELL)
    warm = tmp_path / "warm"
    warm.mkdir()
    reader(_run(warm, 1))  # imports and caches are not the run's
    tracemalloc.start()
    try:
        result = reader(run_dir)
        peak = tracemalloc.get_traced_memory()[1]
    finally:
        tracemalloc.stop()
    assert result["n_institutions"] == 40
    assert peak < 6_000_000, f"peak {peak / 1e6:.1f} MB for a run of {40 * CELL / 1e6:.0f} MB"


def test_an_error_late_in_the_run_leaves_the_published_csvs_alone(tmp_path: Path) -> None:
    run_dir = _run(tmp_path, 3)
    _persist(run_dir)
    before = _final_files(run_dir)
    assert set(before) == set(OUTPUTS)
    (institution_dir(run_dir, "INST-0003") / "6_storage.json").write_text("{", encoding="utf-8")
    with pytest.raises(ValueError):
        _persist(run_dir, overwrite=True)
    assert _final_files(run_dir) == before


def test_a_refused_first_persist_leaves_no_trace(tmp_path: Path) -> None:
    run_dir = _run(tmp_path, 3)
    (institution_dir(run_dir, "INST-0003") / "6_storage.json").write_text("{", encoding="utf-8")
    with pytest.raises(ValueError):
        _persist(run_dir)
    assert not (run_dir / "final").exists()


def test_integrity_failure_publishes_nothing(tmp_path: Path) -> None:
    """Two folders holding the same institution: the check fails and no CSV appears, so a
    retry cannot take the invalid files for a finished persist."""
    run_dir = _run(tmp_path, 3)
    payload = (institution_dir(run_dir, "INST-0001") / "6_validate.json").read_bytes()
    (institution_dir(run_dir, "INST-0002") / "6_validate.json").write_bytes(payload)
    with pytest.raises(IntegrityError, match="institution_id_uniqueness"):
        _persist(run_dir)
    assert not (run_dir / "final").exists()


@pytest.mark.parametrize("fail_at", range(1, 7))
def test_publishing_is_all_or_nothing(tmp_path: Path, monkeypatch, fail_at: int) -> None:
    """Six renames replace a set (three out, three in). One that fails puts the old set back."""
    run_dir = _run(tmp_path, 2)
    _persist(run_dir)
    before = _final_files(run_dir)
    path = institution_dir(run_dir, "INST-0002") / "6_validate.json"
    path.write_text(path.read_text(encoding="utf-8").replace("Testland", "Elsewhere"), encoding="utf-8")
    real, calls = os.replace, []

    def replace(src, dst):
        calls.append(Path(dst).name)
        if len(calls) == fail_at:
            raise PermissionError("file in use")
        real(src, dst)

    monkeypatch.setattr(writer.os, "replace", replace)
    with pytest.raises(PermissionError):
        _persist(run_dir, overwrite=True)
    assert _final_files(run_dir) == before
    monkeypatch.undo()
    _persist(run_dir, overwrite=True)
    after = _final_files(run_dir)
    assert set(after) == set(OUTPUTS)
    assert all(after[name] != before[name] for name in (OUTPUTS[0], OUTPUTS[2]))


def test_a_process_killed_while_publishing_never_leaves_a_summary(tmp_path: Path, monkeypatch) -> None:
    """Every reader of ``final/`` needs the summary: it leaves first and arrives last."""
    run_dir = _run(tmp_path, 2)
    _persist(run_dir)
    seen: list[tuple[str, ...]] = []
    real = os.replace

    def replace(src, dst):
        real(src, dst)
        seen.append(tuple(n for n in OUTPUTS if (run_dir / "final" / n).exists()))

    monkeypatch.setattr(writer.os, "replace", replace)
    _persist(run_dir, overwrite=True)
    assert len(seen) == 6 and seen[-1] == OUTPUTS
    assert all(OUTPUTS[2] not in state for state in seen[:-1])


def test_a_load_refusal_is_reported_before_an_earlier_institutions_row_error(tmp_path: Path) -> None:
    """Loading used to finish before any row was built; the operator still sees that order."""
    run_dir = _run(tmp_path, 3)
    manifest_path = run_dir / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["institution_uids"]["INST-0001"] = "not-a-uid"
    manifest_path.write_text(json.dumps(layout_manifest(manifest)), encoding="utf-8")
    with pytest.raises(ValueError, match="cannot derive a sweep_uid"):
        _persist(run_dir)
    del manifest["institution_uids"]["INST-0003"]
    manifest_path.write_text(json.dumps(layout_manifest(manifest)), encoding="utf-8")
    with pytest.raises(RuntimeError, match="carry no institution_uid"):
        _persist(run_dir)


def test_repeated_row_ids_are_named(tmp_path: Path) -> None:
    run_dir = _run(tmp_path, 3)
    _persist(run_dir)
    path = run_dir / "final" / OUTPUTS[1]
    with path.open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    for row in rows[1:]:
        row["global_row_id"] = rows[0]["global_row_id"]
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    warnings = validate_run_csvs(run_dir).warnings
    assert warnings == ["global_row_id not unique: 1 duplicates found (e.g., R1::INST-0001::S1)"]


def test_reading_back_restores_the_csv_cell_limit(tmp_path: Path) -> None:
    before = csv.field_size_limit()
    assert before < CELL
    assert _persist(_run(tmp_path, 1, cell=CELL))["integrity"]["is_valid"]
    assert csv.field_size_limit() == before


def test_iter_records_reads_the_ledger_as_read_records_does(tmp_path: Path) -> None:
    lines = ['{"reason": "a", "detail": "é"}', "", '  {"reason": "b"}  ', '{"reason": "c"}']
    attrition.ledger_path(tmp_path).write_bytes("\r\n".join(lines).encode("utf-8"))
    assert [r["reason"] for r in attrition.iter_records(tmp_path)] == ["a", "b", "c"]
    assert list(attrition.iter_records(tmp_path)) == attrition.read_records(tmp_path)
    assert list(attrition.iter_records(tmp_path / "absent")) == []
