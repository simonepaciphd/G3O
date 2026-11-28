"""Institution-level parallelism of the v2.7 per-page stage (``run_perpage_v27(workers=N)``).

A procedural change only: with N > 1 every per-institution artifact, journal,
``held.json``, the attrition ledger (line order included), the metrics, the
ready list and its order must equal the serial (N = 1) run's, up to timestamps.
The fakes answer after a random delay so the workers really interleave.
"""
from __future__ import annotations

import gzip
import json
import random
import threading
import time
from dataclasses import replace
from pathlib import Path

import pytest

from g3o.common import attrition
from g3o.common.instrument import load_instrument
from g3o.common.jev_client import JevAccountError
from g3o.common.paths import institution_dir
from g3o.extract.batch import url_hash
from g3o.extract.parser_v27 import Pass1Extraction, SelectedLink
from g3o.run.presweep import stage_page_code
from g3o.run.presweep import stage_perpage_v27 as pp
from g3o.run.presweep.instrument_binding import bind_runtime
from tests._layout import uid_for
from tests.test_e2e_perpage_v27 import (  # noqa: F401 - _paragraph_layout is an autouse fixture
    ANSWERS,
    CHROME,
    E1,
    E2,
    E3,
    EMAILS,
    P1,
    P2,
    P3,
    P4,
    P5,
    RELATIONS,
    RUN_ID,
    SETTINGS,
    FakeJev,
    OwnGroup,
    Page,
    World,
    _fail_verdict,
    _paragraph_layout,
)
from tests.test_follow_v27 import FakeFetch, FollowProviders, WorldLeg

from g3o.classify import jev_page_code as jpc

#: The real layout (RC-D-052 overhead guard inside), captured before the e2e fixture's autouse
#: ``_paragraph_layout`` replaces it for the test's duration.
_REAL_PLAN_LAYOUT = jpc.plan_layout

COPIES = 4  # x 3 institutions (A, B, C patterns) + one all-pages-failed institution


class SlowJev:
    """A thread-safe wrapper over ``FakeJev``: a random delay before each answer.

    ``max_active``: the most calls in progress at once (> 1 only when institutions run side by side; the
    pages of one institution are coded one at a time)."""

    def __init__(self, inner, *, max_delay=0.004, fail=None):
        self.inner, self.max_delay, self.fail = inner, max_delay, fail
        self.lock = threading.Lock()
        self.active = self.max_active = 0
        self.calls = 0

    def __call__(self, state, questions):
        with self.lock:
            self.active += 1
            self.max_active = max(self.max_active, self.active)
        try:
            return self._answer(state, questions)
        finally:
            with self.lock:
                self.active -= 1

    def _answer(self, state, questions):
        time.sleep(random.random() * self.max_delay)
        with self.lock:
            self.calls += 1
            n = self.calls
        if self.fail is not None:
            exc = self.fail(state, questions, n)
            if exc is not None:
                raise exc
        with self.lock:  # FakeJev's bookkeeping is not thread-safe; its answers do not depend on order
            return self.inner(state, questions)


def _inst_id(n):
    return f"INST-{n:07d}"


def _pages():
    out = []
    for k in range(COPIES):
        a, b, c = (_inst_id(3 * k + i) for i in (1, 2, 3))
        out += [Page(a, f"p1k{k}", ["Council information.", P1], [("a1", "Copilot drafting", "Copilot", P1, None)],
                     chrome=CHROME, emails=EMAILS),
                Page(a, f"p2k{k}", [P2], [("a1", "Copilot drafting", "Copilot", P2, None)]),
                Page(a, f"p3k{k}", [P3, P4], [("a1", "Chatbot policy", "Policy", P3, None),
                                              ("a2", "Resident chatbot", "Binbot", P4, None)]),
                Page(b, f"b1k{k}", [P5], [("a1", "Bin rules", "Rulebook", P5, None)]),
                Page(b, f"b2k{k}", [E1, E2, E3], [("a1", "Eval bot", "Evalbot", E1, E3)]),
                Page(c, f"c1k{k}", ["FAIL one.", "FAIL two.", "Council text.", P1],
                     [("a1", "Copilot drafting", "Copilot", P1, None)]),
                Page(c, f"c2k{k}", ["FAIL one.", "FAIL two.", "FAIL three.", "Council text."])]
    # every page fails: a NO_PAGE_CODED hold (held.json + attrition)
    out.append(Page(_inst_id(99), "d1", ["FAIL one.", "FAIL two.", "FAIL three.", "Council text."]))
    return out


def _withhold():
    return {(pid, "a1", item, f"{pid}#p0") for k in range(COPIES)
            for pid, item in ((f"b1k{k}", "core.activity_type"), (f"b2k{k}", "core.evaluation_documented"))}


PRODUCER_HELD = _inst_id(4)  # copy 1's A: a producer error holds it
RELEASE_HELD = _inst_id(8)  # copy 2's B: a malformed pi_release.json holds it


def _setup(root: Path):
    run_dir = root / "run"
    bound = bind_runtime(run_dir, SETTINGS)
    instrument = load_instrument(run_dir / "final" / "instruments", bound.instrument_id)
    world = World(run_dir, bound, instrument, _pages(), withhold=_withhold())
    ids = sorted({p.inst for p in world.pages.values()}, key=lambda i: (i == _inst_id(99), i))
    insts = [world.institution(i) for i in ids]
    release = institution_dir(run_dir, RELEASE_HELD) / pp.PI_RELEASE_FILE
    release.parent.mkdir(parents=True, exist_ok=True)
    release.write_bytes(b'{"released_by": "PI", "date": "not a date", "all": true}')
    return run_dir, bound, instrument, world, insts


@pytest.fixture
def producer_hold(monkeypatch):
    real = pp.produce_page

    def flaky(**kw):
        if kw["spec"].page.institution_id == PRODUCER_HELD:
            raise ValueError("simulated producer refusal")
        return real(**kw)
    monkeypatch.setattr(pp, "produce_page", flaky)


def _run(run_dir, bound, instrument, world, insts, jev, workers, **kw):
    return pp.run_perpage_v27(run_dir, insts, ask_fn=jev, providers=world.providers(),
                              page_config=bound.page_config, activity_config=bound.activity_config,
                              instrument=instrument, test_only_unbound_providers=True, workers=workers, **kw)


# --- comparing two run folders, up to timestamps ------------------------------------------------------------

# wall-clock values: the attrition ``ts``, timing.json, a journaled call's ``elapsed_ms`` and their sum
# ``request_ms``, the done marker's ``fetched_at``
_TIME_KEYS = {"ts", "start_time", "end_time", "duration_seconds", "total_duration_seconds", "elapsed_ms", "request_ms",
              "fetched_at"}


def _strip_times(doc):
    if isinstance(doc, dict):
        return {k: _strip_times(v) for k, v in doc.items() if k not in _TIME_KEYS}
    if isinstance(doc, (list, tuple)):
        return [_strip_times(v) for v in doc]
    return doc


def _content(path: Path):
    raw = path.read_bytes()
    if raw[:2] == b"\x1f\x8b":
        raw = gzip.decompress(raw)
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        return raw
    try:
        return _strip_times(json.loads(text))
    except json.JSONDecodeError:
        pass
    lines = [ln for ln in text.splitlines() if ln.strip()]
    try:
        return [_strip_times(json.loads(ln)) for ln in lines]
    except json.JSONDecodeError:
        return text


def _snapshot(run_dir: Path) -> dict[str, object]:
    return {p.relative_to(run_dir).as_posix(): _content(p) for p in sorted(run_dir.rglob("*")) if p.is_file()}


def _metrics(m: pp.PerPageMetrics) -> dict[str, object]:
    return {"ready": m.ready, "held": m.held, "failed": m.failed, "failed_pages": m.failed_pages,
            "live": m.live_requests, "replayed": m.replayed_requests, "batched": m.batched_requests,
            "checkpoints": m.checkpoint_writes, "usage": _strip_times(list(m.usage.items())),
            "downgrades": list(m.verdict_downgrades.items())}


def _serial_and_parallel(tmp_path, workers=4, **kw):
    out = {}
    for name, n in (("serial", 1), ("parallel", workers)):
        run_dir, bound, instrument, world, insts = _setup(tmp_path / name)
        jev = SlowJev(FakeJev(ANSWERS, RELATIONS, _fail_verdict))
        ready, metrics = _run(run_dir, bound, instrument, world, insts, jev, n, **kw)
        out[name] = (run_dir, ready, metrics, jev)
    return out


# --- tests ----------------------------------------------------------------------------------------------------


def test_parallel_outputs_equal_serial_outputs(tmp_path, producer_hold):
    runs = _serial_and_parallel(tmp_path)
    s_dir, s_ready, s_m, s_jev = runs["serial"]
    p_dir, p_ready, p_m, p_jev = runs["parallel"]
    assert s_jev.max_active == 1 and p_jev.max_active > 1  # the workers really ran side by side
    # the fixture covers what it claims: ready, a producer hold, a PI-release hold, a no-page-coded hold, failures
    assert PRODUCER_HELD in s_m.held and RELEASE_HELD in s_m.held and _inst_id(99) in s_m.held
    assert s_m.ready and s_m.failed_pages
    assert _metrics(p_m) == _metrics(s_m)
    assert [i.institution_id for i in p_ready] == [i.institution_id for i in s_ready] == s_m.ready
    assert p_ready == s_ready  # Stage 6 inputs, value for value
    s_snap, p_snap = _snapshot(s_dir), _snapshot(p_dir)
    assert sorted(p_snap) == sorted(s_snap)
    for path in s_snap:
        assert p_snap[path] == s_snap[path], path
    # the ledger's line order is the serial one (institution by institution)
    s_led, p_led = attrition.read_records(s_dir), attrition.read_records(p_dir)
    assert [_strip_times(r) for r in p_led] == [_strip_times(r) for r in s_led]
    assert any(r["reason"] == pp.HELD_REASON for r in s_led)


def test_parallel_resume_after_a_finished_pass_equals_serial_resume(tmp_path, producer_hold):
    """A second pass (every answer replayed; the holds re-written, the released hold cleared) is equal too."""
    runs = _serial_and_parallel(tmp_path)
    for name, n in (("serial", 1), ("parallel", 4)):
        run_dir = runs[name][0]
        (institution_dir(run_dir, RELEASE_HELD) / pp.PI_RELEASE_FILE).unlink()  # the PI withdraws the bad file
        bound = bind_runtime(run_dir, SETTINGS)
        instrument = load_instrument(run_dir / "final" / "instruments", bound.instrument_id)
        world = World(run_dir, bound, instrument, _pages(), withhold=_withhold())
        insts = [world.institution(i.institution_id) for i in _setup(tmp_path / f"ids-{name}")[4]]
        jev = SlowJev(FakeJev(ANSWERS, RELATIONS, _fail_verdict))
        runs[name] = (run_dir, *_run(run_dir, bound, instrument, world, insts, jev, n), jev)
    (s_dir, s_ready, s_m, _), (p_dir, p_ready, p_m, _) = runs["serial"], runs["parallel"]
    assert RELEASE_HELD in s_m.ready and s_m.replayed_requests > 0
    assert _metrics(p_m) == _metrics(s_m) and p_ready == s_ready
    s_snap, p_snap = _snapshot(s_dir), _snapshot(p_dir)
    assert sorted(p_snap) == sorted(s_snap)
    for path in s_snap:
        assert p_snap[path] == s_snap[path], path


def test_workers_default_is_serial_and_bad_values_are_refused(tmp_path):
    run_dir, bound, instrument, world, insts = _setup(tmp_path)
    jev = SlowJev(FakeJev(ANSWERS, RELATIONS, _fail_verdict), max_delay=0)
    pp.run_perpage_v27(run_dir, insts[:2], ask_fn=jev, providers=world.providers(), page_config=bound.page_config,
                       activity_config=bound.activity_config, instrument=instrument,
                       test_only_unbound_providers=True)
    assert jev.max_active == 1
    for bad in (0, -1, 1.5, "4", True):
        with pytest.raises(ValueError, match="workers"):
            _run(run_dir, bound, instrument, world, insts, jev, bad)


def _raise_in_produce(monkeypatch, errors, delay=None):
    """``produce_page`` raises ``errors[institution_id]`` (after ``delay[institution_id]`` seconds) while
    ``errors`` holds it: an error the per-institution handlers do not catch (a stage stop or a bug). An
    exception raised by ``ask_fn`` would mostly be a failed part vote instead (``code_page``)."""
    real = pp.produce_page

    def produce(**kw):
        inst = kw["spec"].page.institution_id
        if inst in errors:
            time.sleep((delay or {}).get(inst, 0))
            raise errors[inst]
        return real(**kw)
    monkeypatch.setattr(pp, "produce_page", produce)


@pytest.mark.parametrize("how", ["jev_account", "stage_stopped"])
def test_stop_mid_run_stops_new_work_drains_and_resumes_like_serial(tmp_path, monkeypatch, how):
    stopper = _inst_id(7)  # copy 2's A
    ref_dir, bound, instrument, world, insts = _setup(tmp_path / "reference")
    _run(ref_dir, bound, instrument, world, insts, SlowJev(FakeJev(ANSWERS, RELATIONS, _fail_verdict)), 1)

    errors = {}
    _raise_in_produce(monkeypatch, errors)
    exc_type = JevAccountError if how == "jev_account" else stage_page_code.StageStopped

    def account_stop(state, questions, n):  # every verdict request of the stopper's first page
        return JevAccountError("simulated account stop") if "/p1k2" in json.dumps(state) else None

    runs = {}
    for name, n in (("serial", 1), ("parallel", 3)):
        run_dir, bound, instrument, world, insts = _setup(tmp_path / name)
        if how == "stage_stopped":
            errors[stopper] = stage_page_code.StageStopped("simulated stop")
        fail = account_stop if how == "jev_account" else None
        jev = SlowJev(FakeJev(ANSWERS, RELATIONS, _fail_verdict), fail=fail)
        with pytest.raises(exc_type, match="simulated"):
            _run(run_dir, bound, instrument, world, insts, jev, n)
        errors.clear()
        runs[name] = run_dir
        assert not (run_dir / "_state" / ".done" / f"{pp.DONE_MARKER}.json").exists()
        # stopped before the end: the last institutions never started (no work folder)
        assert not (institution_dir(run_dir, _inst_id(99)) / pp.WORK_DIR).exists()
        assert not (institution_dir(run_dir, _inst_id(12)) / pp.WORK_DIR).exists()
        ledger = attrition.read_records(run_dir)
        assert {_inst_id(3), _inst_id(6)} <= {r["institution_id"] for r in ledger}  # committed before the stop
    # the parallel ledger starts with exactly the serial one (it may add institutions that were in flight)
    s_led = [_strip_times(r) for r in attrition.read_records(runs["serial"])]
    p_led = [_strip_times(r) for r in attrition.read_records(runs["parallel"])]
    assert s_led and p_led[:len(s_led)] == s_led
    # both resume to the uninterrupted reference
    for name, n in (("serial", 1), ("parallel", 3)):
        run_dir = runs[name]
        bound = bind_runtime(run_dir, SETTINGS)
        instrument = load_instrument(run_dir / "final" / "instruments", bound.instrument_id)
        world = World(run_dir, bound, instrument, _pages(), withhold=_withhold())
        insts = [world.institution(i.institution_id) for i in _setup(tmp_path / f"ids-{name}")[4]]
        _run(run_dir, bound, instrument, world, insts, SlowJev(FakeJev(ANSWERS, RELATIONS, _fail_verdict)), n)
    ref = _snapshot(ref_dir)
    for name in ("serial", "parallel"):
        snap = _snapshot(runs[name])
        assert sorted(snap) == sorted(ref), name
        snap.pop("_attrition.jsonl")  # a stopped pass's records stay (deduped on resume): order differs
        for path, value in snap.items():
            if "/" + pp.WORK_DIR + "/" + pp.JOURNAL in "/" + path:
                continue  # a resumed journal also keeps the stopped request's record
            assert value == ref[path], (name, path)


class Boom(Exception):
    """An error no handler of the stage expects (a bug)."""


def test_an_unexpected_exception_propagates_and_is_not_swallowed(tmp_path, monkeypatch):
    _raise_in_produce(monkeypatch, {_inst_id(4): Boom("simulated bug")})
    run_dir, bound, instrument, world, insts = _setup(tmp_path)
    with pytest.raises(Boom, match="simulated bug"):
        _run(run_dir, bound, instrument, world, insts, SlowJev(FakeJev(ANSWERS, RELATIONS, _fail_verdict)), 4)
    assert not (run_dir / "_state" / ".done" / f"{pp.DONE_MARKER}.json").exists()


def test_the_first_failure_in_input_order_is_raised(tmp_path, monkeypatch):
    """Two institutions fail; the later one fails first in time; the earlier institution's error is raised."""
    _raise_in_produce(monkeypatch, {_inst_id(1): Boom("early institution"),
                                    _inst_id(2): JevAccountError("late institution")},
                      delay={_inst_id(1): 0.5})
    run_dir, bound, instrument, world, insts = _setup(tmp_path)
    with pytest.raises(Boom, match="early institution"):
        _run(run_dir, bound, instrument, world, insts, SlowJev(FakeJev(ANSWERS, RELATIONS, _fail_verdict)), 4)


def test_an_inputs_error_after_the_last_institution_is_raised_after_every_commit(tmp_path):
    """A lazy input iterator that raises at its end (orchestrator._same_pages) raises once every institution
    before it is committed, as in the serial loop."""
    class InputsChanged(ValueError):
        pass

    ledgers = {}
    for name, n in (("serial", 1), ("parallel", 4)):
        run_dir, bound, instrument, world, insts = _setup(tmp_path / name)

        def gen(insts=insts):
            yield from insts[:6]
            raise InputsChanged("the builder's output changed")
        with pytest.raises(InputsChanged):
            _run(run_dir, bound, instrument, world, gen(), SlowJev(FakeJev(ANSWERS, RELATIONS, _fail_verdict)), n)
        ledgers[name] = [_strip_times(r) for r in attrition.read_records(run_dir)]
        assert not (run_dir / "_state" / ".done" / f"{pp.DONE_MARKER}.json").exists()
    assert {r["institution_id"] for r in ledgers["serial"]} >= {_inst_id(3), _inst_id(6)}  # C patterns' failures
    assert ledgers["parallel"] == ledgers["serial"]


def test_failure_reason_reads_the_ledger_as_the_serial_loop_would(tmp_path, monkeypatch):
    """``_failure_reason`` runs on a worker: it sees the earlier institutions' records and its own deferred ones."""
    seen = {}
    real = pp._failure_reason

    def spy(run_dir, page):
        insts = [r["institution_id"] for r in attrition.read_records(run_dir)]
        seen[page.page_id] = insts
        return real(run_dir, page)
    monkeypatch.setattr(pp, "_failure_reason", spy)
    out = {}
    for name, n in (("serial", 1), ("parallel", 4)):
        seen.clear()
        run_dir, bound, instrument, world, insts = _setup(tmp_path / name)
        _run(run_dir, bound, instrument, world, insts, SlowJev(FakeJev(ANSWERS, RELATIONS, _fail_verdict)), n)
        out[name] = dict(seen)
    assert out["parallel"] == out["serial"] and out["serial"]


# --- follow rounds ---------------------------------------------------------------------------------------------

SEARCHED = "FOLLOW The council deployed Copilot for drafting letters. See the full report."
REPORT = "The report describes how staff draft letters with Copilot."


class StableWorld(World):
    """``World`` whose fake upstream request ids depend on the page, not on call order. The follow leg builds a
    followed page's upstream when it is fetched (``WorldLeg.followed_upstream``); ``World`` numbers them with one
    counter, a fixture artifact that would differ with the order institutions are fetched in."""

    _lock = threading.Lock()

    def upstream(self, pid):
        with self._lock:
            self.n = 1000 * (sorted(self.pages).index(pid) + 1)
            return super().upstream(pid)


def _follow_setup(root: Path, n_insts=5):
    from g3o.classify.jev_page_code import COMPLETE

    run_dir = root / "run"
    bound = bind_runtime(run_dir, SETTINGS)
    instrument = load_instrument(run_dir / "final" / "instruments", bound.instrument_id)
    pages, extractions, urls = [], {}, {}
    for k in range(1, n_insts + 1):
        inst = _inst_id(k)
        url = f"https://{inst.lower()}.example.gov/report"
        searched = Page(inst, f"s{k}", [SEARCHED], [("a1", "Copilot drafting", "Copilot", SEARCHED, None)])
        searched.input = replace(searched.input, links=({"href": url, "text": "full report"},))
        report = Page(inst, "r", [REPORT])
        rid = url_hash(url)
        report.pid, report.url = rid, url
        report.input = replace(report.input, page_id=rid, url=url, title="Followed")
        pages += [searched, report]
        urls[inst] = url
        link = SelectedLink("L001", url, f"s{k}#p0", "See the full report.")
        extractions[f"s{k}"] = Pass1Extraction(page_id=f"s{k}", custom_id=f"x-s{k}", quotes=(), links=(link,),
                                               activities=(), publication_date=None, link_status=None)
    world = StableWorld(run_dir, bound, instrument, pages)
    insts = []
    for k in range(1, n_insts + 1):
        inst = _inst_id(k)
        identity = {"institution_id": inst, "institution_name": f"Council {inst}", "country": "Australia",
                    "branch_of_government": "executive", "level_of_government": "local",
                    "institution_search_languages": "en"}
        insts.append(pp.PerPageInstitution(RUN_ID, uid_for(inst), identity, "Australia",
                                           [pp.PageSpec(world.pages[f"s{k}"].input, world.upstream(f"s{k}"))],
                                           pp.InstitutionUpstream(OwnGroup(), None)))
    base = world.providers()
    providers = FollowProviders(base.page_support, base.activity_input, base.activity_support, base.pair_support,
                                extractions.get)
    complete = lambda st: "yes" if "FOLLOW" in st.get("page_text", "") else None  # noqa: E731
    verdict = lambda st: "confirms_activity" if "FOLLOW" in st.get("page_text", "") else "no_genai"  # noqa: E731
    answers = {**ANSWERS, COMPLETE: complete, pp.jpc.VERDICT: verdict}
    fetch = FakeFetch({u: REPORT for i, u in urls.items() if i != _inst_id(2)}, fail={urls[_inst_id(2)]})
    return run_dir, bound, instrument, world, insts, providers, answers, fetch


def test_parallel_follow_rounds_equal_serial(tmp_path):
    out = {}
    for name, n in (("serial", 1), ("parallel", 4)):
        run_dir, bound, instrument, world, insts, providers, answers, fetch = _follow_setup(tmp_path / name)
        jev = SlowJev(FakeJev(answers, RELATIONS))
        ready, metrics = pp.run_perpage_v27(run_dir, insts, ask_fn=jev, providers=providers,
                                            page_config=bound.page_config, activity_config=bound.activity_config,
                                            instrument=instrument, test_only_unbound_providers=True,
                                            follow=WorldLeg(fetch, world=world), workers=n)
        out[name] = (run_dir, ready, metrics, sorted(fetch.calls))
    (s_dir, s_ready, s_m, s_calls), (p_dir, p_ready, p_m, p_calls) = out["serial"], out["parallel"]
    assert s_m.ready and any(p.followed for st in s_ready for p in st.pages)
    assert p_calls == s_calls and _metrics(p_m) == _metrics(s_m) and p_ready == s_ready
    s_snap, p_snap = _snapshot(s_dir), _snapshot(p_dir)
    assert sorted(p_snap) == sorted(s_snap)
    for path in s_snap:
        assert p_snap[path] == s_snap[path], path


# --- the merge of per-institution metrics ---------------------------------------------------------------------


def test_metrics_merge_covers_every_field():
    a, b = pp.PerPageMetrics(), pp.PerPageMetrics()
    for i, m in enumerate((a, b)):
        m.ready.append(f"r{i}")
        m.held.append(f"h{i}")
        m.failed.append(f"f{i}")
        m.failed_pages.append(f"fp{i}")
        m.live_requests, m.replayed_requests, m.batched_requests, m.checkpoint_writes = i + 1, i + 2, i + 3, i + 4
        m.usage[f"u{i}"] = {"n": i}
        m.verdict_downgrades[f"v{i}"] = "x"
    total = pp.PerPageMetrics()
    pp._merge_metrics(total, a)
    pp._merge_metrics(total, b)
    assert total == pp.PerPageMetrics(["r0", "r1"], ["h0", "h1"], ["f0", "f1"], ["fp0", "fp1"], 3, 5, 7, 9,
                                      {"u0": {"n": 0}, "u1": {"n": 1}}, {"v0": "x", "v1": "x"})


# --- the setting -------------------------------------------------------------------------------------------------


def test_worker_count_comes_from_the_environment_and_defaults_to_serial(monkeypatch):
    from g3o.run.presweep import orchestrator as orch
    from g3o.run.presweep import v27_entry

    monkeypatch.delenv(v27_entry.PERPAGE_WORKERS_ENV_VAR, raising=False)
    assert v27_entry.perpage_workers() == 1
    assert orch.V27Dispatch(None, None, None, None).perpage_workers == 1
    monkeypatch.setenv(v27_entry.PERPAGE_WORKERS_ENV_VAR, " 6 ")
    assert v27_entry.perpage_workers() == 6
    for bad in ("0", "-2", "two", "1.5"):
        monkeypatch.setenv(v27_entry.PERPAGE_WORKERS_ENV_VAR, bad)
        with pytest.raises(ValueError, match=v27_entry.PERPAGE_WORKERS_ENV_VAR):
            v27_entry.perpage_workers()


def test_worker_count_is_not_part_of_the_instrument_or_the_config_snapshot():
    """Procedural: neither the instrument payload nor the presweep config knows the setting."""
    import inspect

    from g3o.run.presweep import config as presweep_config
    from g3o.run.presweep import instrument_binding

    assert "worker" not in inspect.getsource(instrument_binding._prepare)
    assert not any("perpage_workers" in f for f in presweep_config.PresweepConfig.__dataclass_fields__)


#: One page per copy whose request cannot fit any text (the RC-D-052 per-page overhead guard).
OVERSIZED = {"p2k0", "b1k1", "p3k2", "b2k3"}


def test_parallel_overhead_guard_page_failures_equal_serial(tmp_path, monkeypatch):
    """Interaction of RC-D-052 with the parallel pass: a page the real ``plan_layout`` guard fails
    (``PageFailed(jev_request_overhead_over_limit)``, recorded by ``run_page_code_stage`` inside a
    worker's deferred attrition buffer) is recorded exactly as in the serial run: same ledger lines in
    the same order, same failed pages, holds and outputs."""
    paragraph = jpc.plan_layout  # the autouse fixture's paragraph layout

    def layout(page, config, s):
        if page.page_id in OVERSIZED:  # the real guard, on a fixed part too large for any text
            return _REAL_PLAN_LAYOUT(replace(page, title="Title " * 40_000), config, s)
        return paragraph(page, config, s)
    monkeypatch.setattr(jpc, "plan_layout", layout)
    runs = _serial_and_parallel(tmp_path)
    s_dir, s_ready, s_m, s_jev = runs["serial"]
    p_dir, p_ready, p_m, p_jev = runs["parallel"]
    assert p_jev.max_active > 1
    s_led, p_led = attrition.read_records(s_dir), attrition.read_records(p_dir)
    over = [(r["institution_id"], r["url"].rsplit("/", 1)[-1]) for r in s_led
            if r["reason"] == jpc.OVERHEAD_OVER_LIMIT]
    assert sorted(pid for _, pid in over) == sorted(OVERSIZED)
    assert [_strip_times(r) for r in p_led] == [_strip_times(r) for r in s_led]
    assert _metrics(p_m) == _metrics(s_m) and p_ready == s_ready
    s_snap, p_snap = _snapshot(s_dir), _snapshot(p_dir)
    assert sorted(p_snap) == sorted(s_snap)
    for path in s_snap:
        assert p_snap[path] == s_snap[path], path
