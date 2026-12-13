"""Blocked sources (PI ruling 2026-12-13, Q-023), offline.

A source whose terms forbid automation, or whose host blocks automated
requests, carries a `blocked` field on its config row. The CLI refuses to run
it, with no override, and lists the blocked sources from the rows. No network.
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

from pipeline.cli import blocked_info, build_parser, load_source_config, main

ROOT = Path(__file__).parents[1]
REAL_CONFIG = ROOT / "config" / "sources.yaml"
URY = "ury_compras_estatales_arce_open_contracting_ocds"

VALID = ("    blocked:\n"
         "      date: '2026-01-31'\n"
         "      finding: robots.txt returned 403 Forbidden.\n"
         "      evidence: source-check/robots.png\n"
         "      ruling: PI 2026-02-01\n")


def _config(tmp_path, blocked_yaml: str = "", status: str = "verified") -> str:
    path = tmp_path / "sources.yaml"
    path.write_text(
        "sources:\n"
        "  - source_id: fixture_open\n"
        "    access_mode: api\n"
        "    country_iso3: AAA\n"
        "    verification_status: verified\n"
        "  - source_id: fixture_blocked\n"
        "    access_mode: api\n"
        "    country_iso3: BBB\n"
        f"    verification_status: {status}\n"
        f"{blocked_yaml}",
        encoding="utf-8",
    )
    return str(path)


def _no_network(monkeypatch):
    """Fail loudly if anything reaches for an adapter, hence the network."""
    def boom(config):
        raise AssertionError("build_adapter reached for a blocked source")
    monkeypatch.setattr("pipeline.cli.build_adapter", boom)


# --------------------------------------------------------------------------- #
# loader
# --------------------------------------------------------------------------- #

def test_loader_accepts_valid_blocked_mapping(tmp_path):
    config = load_source_config(_config(tmp_path, VALID), "fixture_blocked")
    assert blocked_info(config) == {
        "date": "2026-01-31",
        "finding": "robots.txt returned 403 Forbidden.",
        "evidence": "source-check/robots.png",
        "ruling": "PI 2026-02-01",
    }


def test_ruling_is_optional_and_unquoted_date_is_accepted(tmp_path):
    blocked = ("    blocked:\n      date: 2026-01-31\n      finding: Terms forbid robots.\n"
               "      evidence: https://example.gov/terms\n")
    config = load_source_config(_config(tmp_path, blocked), "fixture_blocked")
    assert blocked_info(config) == {"date": "2026-01-31", "finding": "Terms forbid robots.",
                                    "evidence": "https://example.gov/terms"}


def test_row_without_field_is_not_blocked(tmp_path):
    assert blocked_info(load_source_config(_config(tmp_path, VALID), "fixture_open")) is None


@pytest.mark.parametrize("blocked_yaml, message", [
    ("    blocked: true\n", "must be a mapping"),
    ("    blocked: yes, robots.txt\n", "must be a mapping"),
    ("    blocked:\n", "must be a mapping"),
    ("    blocked: {}\n", "blocked.date"),
    ("    blocked:\n      finding: f\n      evidence: e\n", "blocked.date"),
    ("    blocked:\n      date: '2026-01-31'\n      evidence: e\n", "blocked.finding"),
    ("    blocked:\n      date: '2026-01-31'\n      finding: f\n", "blocked.evidence"),
    ("    blocked:\n      date: '2026-01-31'\n      finding: ''\n      evidence: e\n", "blocked.finding"),
    ("    blocked:\n      date: 31/01/2026\n      finding: f\n      evidence: e\n", "YYYY-MM-DD"),
    ("    blocked:\n      date: '2026-01-31'\n      finding: f\n      evidence: e\n      ruling: 3\n",
     "blocked.ruling"),
    ("    blocked:\n      date: '2026-01-31'\n      finding: f\n      evidence: e\n      reason: x\n",
     "unknown key"),
])
def test_loader_rejects_malformed_blocked(tmp_path, blocked_yaml, message):
    path = _config(tmp_path, blocked_yaml)
    with pytest.raises(SystemExit, match=message) as err:
        load_source_config(path, "fixture_blocked")
    assert "fixture_blocked" in str(err.value)
    # the listing reads every row, so it stops on the same error
    with pytest.raises(SystemExit, match=message):
        main(["sources", "--config", path])


# --------------------------------------------------------------------------- #
# run guard
# --------------------------------------------------------------------------- #

def test_run_refuses_blocked_source(tmp_path, monkeypatch):
    _no_network(monkeypatch)
    path = _config(tmp_path, VALID)
    with pytest.raises(SystemExit) as err:
        main(["run", "fixture_blocked", "--config", path, "--limit", "5",
              "--out-dir", str(tmp_path / "out")])
    message = str(err.value)
    assert "fixture_blocked" in message
    assert "2026-01-31" in message
    assert "robots.txt returned 403 Forbidden." in message
    assert "manual group" in message
    assert not (tmp_path / "out").exists()


def test_no_run_flag_overrides_the_block(tmp_path, monkeypatch):
    """Every boolean flag `run` has, all at once, on an unverified blocked row."""
    _no_network(monkeypatch)
    path = _config(tmp_path, VALID, status="unverified_snapshot")
    run = build_parser()._subparsers._group_actions[0].choices["run"]
    flags = [a.option_strings[0] for a in run._actions
             if a.nargs == 0 and a.option_strings[0] not in ("-h",)]
    assert "--allow-unverified" in flags
    assert not [f for f in flags if "block" in f or "force" in f or "override" in f]
    with pytest.raises(SystemExit, match="blocked source") as err:
        main(["run", "fixture_blocked", "--config", path, "--limit", "5",
              "--out-dir", str(tmp_path / "out"), *flags])
    assert "no override" in str(err.value)


def test_unblocked_source_still_reaches_the_adapter(tmp_path, monkeypatch):
    def reached(config):
        raise RuntimeError("adapter reached")
    monkeypatch.setattr("pipeline.cli.build_adapter", reached)
    with pytest.raises(RuntimeError, match="adapter reached"):
        main(["run", "fixture_open", "--config", _config(tmp_path, VALID), "--limit", "5",
              "--queries", str(ROOT / "config" / "genai_queries.yaml"),
              "--out-dir", str(tmp_path / "out")])


# --------------------------------------------------------------------------- #
# listing
# --------------------------------------------------------------------------- #

def test_blocked_listing_has_only_rows_with_the_field(tmp_path, capsys):
    assert main(["sources", "--blocked", "--config", _config(tmp_path, VALID)]) == 0
    out = capsys.readouterr().out
    assert out.splitlines() == [
        "fixture_blocked  BBB  2026-01-31",
        "    finding: robots.txt returned 403 Forbidden.",
        "    evidence: source-check/robots.png",
    ]


def test_normal_listing_marks_blocked_rows_and_keeps_the_others(tmp_path, capsys):
    assert main(["sources", "--config", _config(tmp_path, VALID)]) == 0
    open_line, blocked_line = capsys.readouterr().out.splitlines()
    assert open_line == f"{'fixture_open':<70} {'api':<7} {'':<5} AAA"      # format unchanged
    assert blocked_line == f"{'fixture_blocked':<70} {'api':<7} {'':<5} BBB  BLOCKED (manual group)"


# --------------------------------------------------------------------------- #
# the real config
# --------------------------------------------------------------------------- #

def test_real_config_loads_with_exactly_one_blocked_source():
    rows = yaml.safe_load(REAL_CONFIG.read_text(encoding="utf-8"))["sources"]
    blocked = {r["source_id"]: blocked_info(r) for r in rows if blocked_info(r) is not None}
    assert list(blocked) == [URY]
    info = blocked[URY]
    assert info["date"] == "2026-11-09"
    assert "403 Forbidden" in info["finding"] and "robots.txt" in info["finding"]
    assert info["evidence"] == "uruguay-source-check/2026-11-09-uy-arce-robots-txt-forbidden.png"
    assert info["ruling"].startswith("PI 2026-12-13")
    assert "Q-023" in info["ruling"]
    for row in rows:                                   # every row still loads
        load_source_config(str(REAL_CONFIG), row["source_id"])


def test_real_blocked_listing_is_uruguay_only(capsys):
    assert main(["sources", "--blocked", "--config", str(REAL_CONFIG)]) == 0
    out = capsys.readouterr().out.splitlines()
    assert len(out) == 3
    assert out[0] == f"{URY}  URY  2026-11-09"
    assert out[2] == "    evidence: uruguay-source-check/2026-11-09-uy-arce-robots-txt-forbidden.png"
    assert main(["sources", "--config", str(REAL_CONFIG)]) == 0
    marked = [line for line in capsys.readouterr().out.splitlines() if "BLOCKED" in line]
    assert len(marked) == 1 and marked[0].startswith(URY)


def test_real_uruguay_run_is_refused_even_as_a_bounded_probe(tmp_path, monkeypatch):
    _no_network(monkeypatch)
    with pytest.raises(SystemExit, match="blocked source") as err:
        main(["run", URY, "--config", str(REAL_CONFIG), "--allow-unverified", "--limit", "5",
              "--out-dir", str(tmp_path / "out")])
    assert URY in str(err.value) and "2026-11-09" in str(err.value)
