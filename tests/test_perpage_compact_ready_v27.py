"""``CompactReady``: the per-page stage's Stage 6 inputs held compressed (procedural, no value change).

Wave 6b grew the orchestrator by ~0.4 MB per finished institution because the ready list kept every
``Stage6Institution`` live until Stage 6. The container must round-trip each institution exactly, keep
append order, compare equal to the list it replaces, and give Stage 6 byte-identical artifacts.
"""
from __future__ import annotations

import pickle

from g3o.common.paths import institution_dir
from g3o.run.presweep.stage_perpage_v27 import CompactReady
from tests.test_e2e_stage6_v27 import (  # noqa: F401 - fixtures the builder relies on
    FakeQuotes,
    _institutions,
    _run,
    _setup,
)

STAGE6_FILES = ("6_storage.json", "6_support_provenance.json")


def test_round_trip_order_len_and_equality(tmp_path):
    run_dir, bound, instrument = _setup(tmp_path)
    insts = _institutions(run_dir, bound, instrument)
    ready = CompactReady()
    for inst in insts:
        ready.append(inst)
    assert len(ready) == len(insts) == 2
    assert list(ready) == insts and ready == insts and insts == list(ready)
    assert ready[0] == insts[0] and ready[-1] == insts[-1] and ready[0:2] == insts
    assert [i.institution_id for i in ready] == ["INST-0000001", "INST-0000002"]
    assert CompactReady(insts) == ready and CompactReady() == [] and ready != insts[:1]
    assert ready[0] is not ready[0]  # rebuilt on access: nothing kept live


def test_held_bytes_are_smaller_than_the_pickled_institutions(tmp_path):
    run_dir, bound, instrument = _setup(tmp_path)
    insts = _institutions(run_dir, bound, instrument)
    ready = CompactReady(insts)
    held = sum(len(b) for b in ready._blobs)
    raw = sum(len(pickle.dumps(i, pickle.HIGHEST_PROTOCOL)) for i in insts)
    assert held < raw


def test_stage6_walks_it_twice_without_copying_and_writes_identical_artifacts(tmp_path):
    run_a, bound_a, instrument_a = _setup(tmp_path, "list")
    run_b, bound_b, instrument_b = _setup(tmp_path, "compact")
    as_list = _institutions(run_a, bound_a, instrument_a)

    walks = []

    class Counting(CompactReady):
        __slots__ = ()

        def __iter__(self):
            walks.append(1)
            return super().__iter__()

    compact = Counting(_institutions(run_b, bound_b, instrument_b))
    _, m_list = _run(run_a, bound_a, instrument_a, as_list, FakeQuotes())
    _, m_compact = _run(run_b, bound_b, instrument_b, compact, FakeQuotes())
    assert len(walks) == 2  # ruling 32 b pre-check, then the run: no list() copy of every institution
    assert m_list.written == m_compact.written == ["INST-0000001", "INST-0000002"]
    assert m_list.held == m_compact.held and m_list.failed == m_compact.failed
    for inst_id in m_list.written:
        for name in STAGE6_FILES:
            a = (institution_dir(run_a, inst_id) / name).read_bytes()
            b = (institution_dir(run_b, inst_id) / name).read_bytes()
            assert a.replace(str(run_a).encode(), b"") == b.replace(str(run_b).encode(), b""), name


def test_a_plain_iterator_is_still_accepted(tmp_path):
    run_dir, bound, instrument = _setup(tmp_path)
    insts = _institutions(run_dir, bound, instrument)
    _, metrics = _run(run_dir, bound, instrument, iter(insts), FakeQuotes())
    assert metrics.written == ["INST-0000001", "INST-0000002"]
