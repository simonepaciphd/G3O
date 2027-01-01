"""Back-fill folders (manifest ``run_kind: "backfill"``) in the reports that describe a search."""

from __future__ import annotations

import json
from pathlib import Path

from g3o.report import compute_health_report, compute_language_breakdown, render_text_report
from g3o.report.site_overlay import build_overlay
from g3o.run.orchestrate.harvest import harvest_official_sites
from tests.test_site_overlay import make_run, site


def _mark_backfill(run_dir: Path) -> None:
    path = run_dir / "manifest.json"
    manifest = json.loads(path.read_text(encoding="utf-8"))
    path.write_text(json.dumps({**manifest, "layout_version": 2, "run_kind": "backfill"}), encoding="utf-8")


def _two_runs(runs: Path) -> list[Path]:
    found = [{"uid": "G3O-I-00000001", "iid": "INST-0000001", "site": site("https://a.gov/")}]
    search = make_run(runs, "r1", "2026-09-01", found)
    backfill = make_run(runs, "r2", "2027-01-01", found)
    _mark_backfill(backfill)
    return [search, backfill]


def test_the_overlay_skips_and_counts_a_backfill(tmp_path: Path) -> None:
    runs = _two_runs(tmp_path)
    rows, stats = build_overlay(runs)
    assert [r["run_id"] for r in rows] == ["r1"]
    assert rows[0]["n_run_observations"] == "1"
    assert stats["backfill_runs_skipped"] == 1
    assert [r["run_id"] for r in stats["runs"]] == ["r1"]


def test_the_harvest_reports_the_count_and_does_not_empty_the_overlay(tmp_path: Path) -> None:
    search, _ = _two_runs(tmp_path)
    result = harvest_official_sites(tmp_path)
    assert result.green and result.runs_scanned == 1
    assert result.to_dict()["backfill_runs_skipped"] == 1
    overlay = Path(result.overlay_path).read_bytes()
    _mark_backfill(search)
    only_backfills = harvest_official_sites(tmp_path)
    assert not only_backfills.green
    assert Path(result.overlay_path).read_bytes() == overlay


def test_the_funnel_report_says_it_does_not_apply(tmp_path: Path) -> None:
    _, backfill = _two_runs(tmp_path)
    report = compute_health_report(backfill)
    assert report["overall_flag"] == "not_applicable"
    text = render_text_report(report)
    assert "does not apply" in text and "FAIL" not in text
    assert compute_language_breakdown(backfill)["overall_flag"] == "not_applicable"
