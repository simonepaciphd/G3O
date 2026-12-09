"""Speed of the v2.7 per-page inputs pre-pass (procedural; no produced value may change).

``run_v27_dispatch`` walks the default builder's :class:`PerPageInputs` once in
``require_complete`` and again in every per-page wave. The expensive part of an
institution's build (A3 language detection and the A4 MinHash grouping inside
:func:`page_source_fields`) is now computed once and reused on later passes,
guarded by a fingerprint of the page inputs those values are computed from; the
first pass may run that part in a bounded process pool. These tests pin:

- every pass (serial, parallel, memoised) yields values equal to a fresh serial
  build, on fixtures with several languages, near-duplicate, short and archive pages;
- a later pass does not recompute an unchanged institution, and does recompute
  one whose stored page changed (as before the change);
- the run-pass guard (``orchestrator._same_pages`` / ``V27InputsChanged``) still
  fires when the builder's pages change between passes;
- an exception raised while building is raised unchanged (type, message, position)
  in the parallel mode, and an unpicklable ``scraped`` falls back to the serial path.
"""
from __future__ import annotations

from collections.abc import Mapping

import pytest

from g3o.common.artifact_io import write_artifact
from g3o.extract.batch import url_hash
from g3o.run.presweep import orchestrator as orch
from g3o.run.presweep import perpage_inputs_v27 as pin
from g3o.run.presweep.stage_scrape import ScrapedPages
from g3o.scrape.render import FetchMetadata, RenderedPage
from tests.test_perpage_inputs_v27 import (
    ACCESS,
    EN,
    I1,
    I2,
    I3,
    P_ARCHIVE,
    P_DUP,
    P_META,
    P_SHORT,
    P_URL,
    ROWS,
    _page,
    _run_dir,
)

WORKERS_ENV = "G3O_V27_INPUT_WORKERS"

ES = ("El ministerio anunció hoy que comenzará un piloto de un asistente de inteligencia artificial generativa "
      "para ayudar a los residentes a encontrar información sobre trámites, permisos y servicios locales. El "
      "personal revisará cada respuesta antes de publicarla y el piloto durará seis meses.")
DE = ("Der Stadtrat hat heute angekündigt, dass er ein Pilotprojekt mit einem generativen Assistenten für "
      "künstliche Intelligenz beginnen wird, um den Bürgerinnen und Bürgern bei Fragen zur Müllabfuhr, zu "
      "Genehmigungen und zu örtlichen Dienstleistungen zu helfen. Jede Antwort wird vorher geprüft.")
P_ES = _page("https://dos.example.gub.uy/noticias/ia", ES, title="IA", metadata_dates=[])
P_ES_DUP = _page("https://dos.example.gub.uy/prensa/ia", ES + " Más detalles.", title="Prensa", metadata_dates=[])
P_MIXED = _page("https://one.example.gov/news/multilingual", EN + " " + ES + " " + DE, title="Mixed",
                metadata_dates=[])
P_DE = _page("https://drei.example.gov/aktuelles/ki", DE, title="KI", metadata_dates=[])

SCRAPED_ML = {I1: [P_META, P_URL, P_DUP, P_MIXED], I2: [P_ARCHIVE, P_SHORT, P_ES, P_ES_DUP, P_DE], I3: []}


@pytest.fixture(autouse=True)
def _serial_by_default(monkeypatch):
    monkeypatch.setenv(WORKERS_ENV, "1")


def _count_builds(monkeypatch):
    """Count the main-process calls of the two expensive producers (spawned workers are not counted)."""
    calls = {"group": 0, "fields": 0}
    group, fields = pin.group_rendered_pages, pin.page_source_fields

    def counted_group(*a, **k):
        calls["group"] += 1
        return group(*a, **k)

    def counted_fields(*a, **k):
        calls["fields"] += 1
        return fields(*a, **k)

    monkeypatch.setattr(pin, "group_rendered_pages", counted_group)
    monkeypatch.setattr(pin, "page_source_fields", counted_fields)
    return calls


def _same(a, b):
    assert a == b
    assert repr(a) == repr(b)  # every value, nested FieldValue details included


def _serial(tmp_path, scraped, rows=ROWS):
    """A fresh serial build: the reference the other modes must equal."""
    return list(pin.build_perpage_inputs(_run_dir(tmp_path / "ref"), rows, scraped))


# ---------------------------------------------------------------------------
# (a) memoised later passes
# ---------------------------------------------------------------------------


def test_later_passes_reuse_the_first_pass_fields(tmp_path, monkeypatch):
    ref = _serial(tmp_path, SCRAPED_ML)
    calls = _count_builds(monkeypatch)
    built = pin.build_perpage_inputs(_run_dir(tmp_path), ROWS, SCRAPED_ML)
    first = list(built)
    once = dict(calls)
    assert once == {"group": 2, "fields": len(SCRAPED_ML[I1]) + len(SCRAPED_ML[I2])}
    second, third = list(built), list(built)
    assert calls == once  # nothing recomputed on the run pass or a later wave
    _same(first, ref)
    _same(second, ref)
    _same(third, ref)
    # Each pass hands out its own objects (no aliasing of a mutable detail across passes).
    assert second[0].pages[0].upstream.page_fields is not third[0].pages[0].upstream.page_fields


class ChangingScraped(Mapping):
    """Pages as stored on the first read of each institution, ``later`` on every read after it."""

    def __init__(self, first, later):
        self.first, self.later, self.seen = first, later, set()

    def __getitem__(self, inst_id):
        pages = self.later[inst_id] if inst_id in self.seen else self.first[inst_id]
        self.seen.add(inst_id)
        return list(pages)

    def __iter__(self):
        return iter(self.first)

    def __len__(self):
        return len(self.first)


def test_a_changed_stored_page_is_recomputed_as_before(tmp_path, monkeypatch):
    """Same URL, other text on the run pass: the fingerprint misses and the fields are rebuilt from the
    page the pass read (the pre-change behaviour); the unchanged institution is still reused."""
    edited = _page(P_ES.url, DE, title="IA", metadata_dates=[])
    later = {**SCRAPED_ML, I2: [p if p is not P_ES else edited for p in SCRAPED_ML[I2]]}
    ref_later = _serial(tmp_path, later)
    calls = _count_builds(monkeypatch)
    built = pin.build_perpage_inputs(_run_dir(tmp_path), ROWS, ChangingScraped(SCRAPED_ML, later))
    list(built)
    assert calls["group"] == 2
    second = list(built)
    assert calls["group"] == 3  # I2 only
    _same(second, ref_later)
    lang = {s.page.page_id: s.upstream.page_fields.language.value for s in second[1].pages}
    assert lang[url_hash(P_ES.url)] == "de"


def test_fingerprint_covers_every_page_attribute_the_fields_read(tmp_path):
    """The memo is keyed on the inputs ``group_rendered_pages`` and ``page_source_fields`` read; a page
    proxy that records attribute reads shows they read nothing outside :data:`pin.FIELD_INPUTS`."""
    read: set[str] = set()

    class Proxy:
        def __init__(self, page):
            object.__setattr__(self, "_page", page)

        def __getattr__(self, name):
            read.add(name)
            return getattr(self._page, name)

    pages = [Proxy(p) for p in SCRAPED_ML[I1]]
    ids = [url_hash(p.url) for p in SCRAPED_ML[I1]]
    read.clear()
    pin._fields_of(I1, ids, pages)
    assert read <= set(pin.FIELD_INPUTS)
    assert {"text", "url", "fetch_metadata", "metadata_dates"} <= read


# ---------------------------------------------------------------------------
# The run-pass guard still fires
# ---------------------------------------------------------------------------


def test_inputs_changed_guard_still_fires_on_a_memoised_builder(tmp_path):
    dropped = {**SCRAPED_ML, I1: SCRAPED_ML[I1][:-1]}
    built = pin.build_perpage_inputs(_run_dir(tmp_path), ROWS, ChangingScraped(SCRAPED_ML, dropped))
    keys = [(i.institution_id, s.page.page_id) for i in built for s in i.pages]
    with pytest.raises(orch.V27InputsChanged, match="changed between passes"):
        list(orch._same_pages(built, keys))
    reordered = {**SCRAPED_ML, I2: list(reversed(SCRAPED_ML[I2]))}
    built = pin.build_perpage_inputs(_run_dir(tmp_path / "r"), ROWS, ChangingScraped(SCRAPED_ML, reordered))
    keys = [(i.institution_id, s.page.page_id) for i in built for s in i.pages]
    with pytest.raises(orch.V27InputsChanged, match="changed between passes"):
        list(orch._same_pages(built, keys))


# ---------------------------------------------------------------------------
# (b) the bounded process pool on the first pass
# ---------------------------------------------------------------------------


def _parallel(monkeypatch, workers=2):
    monkeypatch.setenv(WORKERS_ENV, str(workers))
    monkeypatch.setattr(pin, "PARALLEL_MIN_INSTITUTIONS", 1, raising=False)


def test_parallel_first_pass_equals_the_serial_build(tmp_path, monkeypatch):
    ref = _serial(tmp_path, SCRAPED_ML)
    _parallel(monkeypatch)
    calls = _count_builds(monkeypatch)
    built = pin.build_perpage_inputs(_run_dir(tmp_path), ROWS, SCRAPED_ML)
    first = list(built)
    assert calls == {"group": 0, "fields": 0}  # computed in the workers, not here
    _same(first, ref)
    _same(list(built), ref)  # the run pass, from the memo
    assert calls == {"group": 0, "fields": 0}


def test_parallel_over_stored_artifacts_equals_serial(tmp_path, monkeypatch):
    """The production ``scraped``: a ScrapedPages over gzipped artifacts on disk, many institutions."""
    rows = [{**ROWS[i % 2], "master_row_id": str(100 + i), "institution_name": f"Inst {i}"} for i in range(9)]
    from g3o.run.presweep.records import institution_record

    pages_by = {}
    art = {}
    pool = [P_META, P_URL, P_DUP, P_MIXED, P_ARCHIVE, P_SHORT, P_ES, P_ES_DUP, P_DE]
    for i, row in enumerate(rows):
        inst = institution_record(row)["institution_id"]
        pages = pool[i % 4: i % 4 + 1 + i % 5] if i != 4 else []
        pages_by[inst] = pages
        paths = []
        for j, p in enumerate(pages):
            path = tmp_path / "art" / inst / f"{j:02d}.json"
            path.parent.mkdir(parents=True, exist_ok=True)
            write_artifact(path, p.model_dump_json())
            paths.append(path.with_suffix(".json.gz"))
        art[inst] = paths
    scraped = ScrapedPages(art)

    def run_dir(sub):
        import json

        from g3o.common.paths import institution_dir
        from g3o.run.presweep.config import PIPELINE_V27
        from tests._layout import write_manifest

        d = tmp_path / sub
        ids = [institution_record(r)["institution_id"] for r in rows]
        write_manifest(d, {"run_id": "R-PREPASS", "institutions": ids, "config": {"pipeline_version": PIPELINE_V27}})
        for r in rows:
            rec = institution_record(r)
            idir = institution_dir(d, rec["institution_id"])
            idir.mkdir(parents=True, exist_ok=True)
            rec["institution_search_languages"] = "en"
            (idir / "institution.json").write_text(json.dumps(rec), encoding="utf-8")
        return d

    ref = list(pin.build_perpage_inputs(run_dir("ref"), rows, scraped))
    assert [len(i.pages) for i in ref] == [len(p) for p in pages_by.values() if p]
    _parallel(monkeypatch, workers=3)
    calls = _count_builds(monkeypatch)
    built = pin.build_perpage_inputs(run_dir("par"), rows, scraped)
    _same(list(built), ref)
    _same(list(built), ref)
    assert calls == {"group": 0, "fields": 0}


BAD = RenderedPage.model_construct(url="https://dos.example.gub.uy/broken", text=None, title="", content_type="html",
                                   fetch_metadata=FetchMetadata(access_date=ACCESS, fetch_method="html"),
                                   chrome_text=None, links=None, email_links=None, metadata_dates=[])


def _until_error(built):
    got = []
    with pytest.raises(Exception) as info:
        for inst in built:
            got.append(inst.institution_id)
    return got, type(info.value), str(info.value)


def test_parallel_raises_the_serial_exception_at_the_same_point(tmp_path, monkeypatch):
    scraped = {**SCRAPED_ML, I2: [P_ES, BAD]}
    serial = _until_error(pin.build_perpage_inputs(_run_dir(tmp_path / "s"), ROWS, scraped))
    assert serial[0] == [I1] and serial[1] is TypeError and "main text must be a string" in serial[2]
    _parallel(monkeypatch)
    assert _until_error(pin.build_perpage_inputs(_run_dir(tmp_path / "p"), ROWS, scraped)) == serial


def test_parallel_keeps_the_builders_own_refusals_in_order(tmp_path, monkeypatch):
    """A refusal the builder raises in the main process (two pages sharing a URL) is unchanged."""
    scraped = {**SCRAPED_ML, I2: [P_ES, P_ES]}
    _parallel(monkeypatch)
    got = _until_error(pin.build_perpage_inputs(_run_dir(tmp_path), ROWS, scraped))
    assert got[0] == [I1] and got[1] is ValueError and "share a URL" in got[2]


class Unpicklable(dict):
    def __reduce__(self):
        raise TypeError("not picklable")


def test_unpicklable_scraped_falls_back_to_serial(tmp_path, monkeypatch):
    ref = _serial(tmp_path, SCRAPED_ML)
    _parallel(monkeypatch)
    calls = _count_builds(monkeypatch)
    built = pin.build_perpage_inputs(_run_dir(tmp_path), ROWS, Unpicklable(SCRAPED_ML))
    _same(list(built), ref)
    assert calls["group"] == 2


def test_prefetch_submits_each_institution_once(tmp_path, monkeypatch):
    """A sample row repeated later is served from the memo; submitting it again would leave an unread
    result holding a slot of the pool's window for the rest of the pass."""
    seen = {}

    class Capture:
        def __init__(self, inst_ids, blob, workers):
            seen["ids"] = list(inst_ids)

        def result(self, inst_id):
            return None

        def skip(self, inst_id):
            pass

        def close(self):
            pass

    _parallel(monkeypatch)
    monkeypatch.setattr(pin, "_Prefetch", Capture)
    rows = [*ROWS, ROWS[0]]
    list(pin.build_perpage_inputs(_run_dir(tmp_path), rows, SCRAPED_ML))
    assert len(seen["ids"]) == len(set(seen["ids"])) == len(ROWS)


def test_small_samples_stay_serial(tmp_path, monkeypatch):
    monkeypatch.setenv(WORKERS_ENV, "3")
    calls = _count_builds(monkeypatch)
    list(pin.build_perpage_inputs(_run_dir(tmp_path), ROWS, SCRAPED_ML))
    assert calls["group"] == 2  # under PARALLEL_MIN_INSTITUTIONS: no pool is started


@pytest.mark.parametrize("value", ["0", "-1", "two"])
def test_worker_count_must_be_a_positive_integer(tmp_path, monkeypatch, value):
    monkeypatch.setenv(WORKERS_ENV, value)
    with pytest.raises(ValueError, match=WORKERS_ENV):
        pin.build_perpage_inputs(_run_dir(tmp_path), ROWS, SCRAPED_ML)


def test_worker_count_default(monkeypatch):
    monkeypatch.delenv(WORKERS_ENV, raising=False)
    assert pin.prepass_workers() == pin.DEFAULT_PREPASS_WORKERS == 1  # opt-in pool (review a1b415f item 3)


def test_memoised_inputs_are_built_on_the_calling_thread_under_parallel_per_page_workers(tmp_path, monkeypatch):
    """Combined head: the per-page stage's thread pool (``G3O_V27_PERPAGE_WORKERS``) draws the
    default builder's :class:`PerPageInputs` on the calling thread only, so the in-RAM memo is never
    touched by a worker thread; the run pass is served from the memo (nothing recomputed) and each
    ``_InstitutionPass`` receives exactly the serial build's institution, in input order."""
    import threading

    from g3o.run.presweep import stage_perpage_v27 as sp

    ref = _serial(tmp_path, SCRAPED_ML)
    run_dir = _run_dir(tmp_path)
    built = pin.build_perpage_inputs(run_dir, ROWS, SCRAPED_ML)
    list(built)  # the require_complete pass fills the memo
    calls = _count_builds(monkeypatch)
    memo_threads: list[str] = []
    fields = pin.PerPageInputs._fields

    def recorded(self, *a):
        memo_threads.append(threading.current_thread().name)
        return fields(self, *a)

    monkeypatch.setattr(pin.PerPageInputs, "_fields", recorded)
    seen: list[tuple[object, str]] = []
    lock = threading.Lock()

    def one(inst):
        with lock:
            seen.append((inst, threading.current_thread().name))
        return sp.PerPageMetrics(), None

    sp._run_parallel(run_dir, built, one, 3, sp.PerPageMetrics(), [])
    caller = threading.current_thread().name
    assert memo_threads and set(memo_threads) == {caller}
    assert calls == {"group": 0, "fields": 0}  # memo hits on the run pass
    assert all(name != caller and name.startswith("perpage_v27") for _, name in seen)
    _same(sorted((i for i, _ in seen), key=ref.index), ref)


# ---------------------------------------------------------------------------
# RC-D-053 (RULINGS-1209 s61 b, c): no second pool for page-less institutions; the persisted memo
# ---------------------------------------------------------------------------


def _deployed(monkeypatch, commit="c" * 40, dirty=False):
    monkeypatch.setattr(pin.deployment, "deployment_status", lambda check_remote=True: {"commit": commit,
                                                                                         "dirty": dirty})


@pytest.fixture(autouse=True)
def _not_persisted_by_default(monkeypatch):
    """Every test here runs as from a dirty checkout (no persisted memo) unless it asks for one, so the
    counts above do not depend on whether the test tree happens to be clean."""
    _deployed(monkeypatch, dirty=True)


@pytest.fixture
def persisted(monkeypatch):
    """A clean deployed commit: the memo is persisted (the default fixture state is a test checkout)."""
    _deployed(monkeypatch)


def _memo_files(run_dir):
    root = run_dir / pin.MEMO_DIR
    return sorted(p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file()) if root.exists() else []


def test_t16_a_new_process_reads_the_persisted_memo(tmp_path, monkeypatch, persisted):
    ref = _serial(tmp_path, SCRAPED_ML)
    run_dir = _run_dir(tmp_path)
    _same(list(pin.build_perpage_inputs(run_dir, ROWS, SCRAPED_ML)), ref)
    files = _memo_files(run_dir)
    assert [f.split("/", 1)[1] for f in files] == [f"{I1}.bin", f"{I2}.bin"]  # I3 has no page: nothing to keep
    calls = _count_builds(monkeypatch)
    fresh = pin.build_perpage_inputs(run_dir, ROWS, SCRAPED_ML)  # another process: an empty in-RAM memo
    _same(list(fresh), ref)
    assert calls == {"group": 0, "fields": 0}  # read from disk, nothing recomputed
    raw = (run_dir / pin.MEMO_DIR / files[0]).read_bytes()
    header = __import__("json").loads(raw.split(b"\n", 1)[0])
    assert header["format"] == pin.MEMO_FORMAT and header["inst_id"] == I1 and header["key"]["commit"] == "c" * 40
    assert set(header["key"]["distributions"]) == set(pin.MEMO_DISTRIBUTIONS) and header["key"]["codebook_sha256"]


def _damage(path, how):
    raw = path.read_bytes()
    head, blob = raw.split(b"\n", 1)
    if how == "corrupt":
        path.write_bytes(b"\x00garbage\xff" + raw[10:])
    elif how == "truncated":
        path.write_bytes(raw[: len(raw) // 2])
    elif how == "fields_sha256":
        import json as _json
        doc = _json.loads(head)
        doc["fields_sha256"] = "0" * 64
        path.write_bytes(_json.dumps(doc, sort_keys=True).encode() + b"\n" + blob)
    elif how == "blob":  # a well-formed header over bytes that are not the pickled fields
        path.write_bytes(head + b"\n" + blob[:-3] + b"xyz")


@pytest.mark.parametrize("how", ["corrupt", "truncated", "fields_sha256", "blob"])
def test_t17_a_damaged_entry_is_recomputed_and_rewritten(tmp_path, monkeypatch, persisted, how):
    ref = _serial(tmp_path, SCRAPED_ML)
    run_dir = _run_dir(tmp_path)
    list(pin.build_perpage_inputs(run_dir, ROWS, SCRAPED_ML))
    path = run_dir / pin.MEMO_DIR / _memo_files(run_dir)[0]
    _damage(path, how)
    calls = _count_builds(monkeypatch)
    _same(list(pin.build_perpage_inputs(run_dir, ROWS, SCRAPED_ML)), ref)
    assert calls["group"] == 1  # only the damaged institution, serially
    calls.update(group=0, fields=0)
    _same(list(pin.build_perpage_inputs(run_dir, ROWS, SCRAPED_ML)), ref)
    assert calls == {"group": 0, "fields": 0}  # rewritten: valid again


def test_t17_changed_page_text_misses_by_fingerprint(tmp_path, monkeypatch, persisted):
    run_dir = _run_dir(tmp_path)
    list(pin.build_perpage_inputs(run_dir, ROWS, SCRAPED_ML))
    changed = {**SCRAPED_ML, I1: [_page(P_META.url, P_META.text + " Updated.", title=P_META.title,
                                        metadata_dates=P_META.metadata_dates), *SCRAPED_ML[I1][1:]]}
    ref = _serial(tmp_path, changed)
    calls = _count_builds(monkeypatch)
    _same(list(pin.build_perpage_inputs(run_dir, ROWS, changed)), ref)
    assert calls["group"] == 1  # I1 recomputed, I2 read from disk


@pytest.mark.parametrize("change", ["commit", "lingua", "pydantic", "codebook"])
def test_t17_a_changed_key_component_is_a_miss(tmp_path, monkeypatch, persisted, change):
    ref = _serial(tmp_path, SCRAPED_ML)
    run_dir = _run_dir(tmp_path)
    list(pin.build_perpage_inputs(run_dir, ROWS, SCRAPED_ML))
    before = _memo_files(run_dir)
    if change == "commit":
        _deployed(monkeypatch, commit="d" * 40)
    elif change == "codebook":
        monkeypatch.setattr(pin, "_codebook_sha256", lambda: "e" * 64)
    else:
        name = {"lingua": "lingua-language-detector", "pydantic": "pydantic"}[change]
        real = pin._dist_version
        monkeypatch.setattr(pin, "_dist_version", lambda dist: "0.0.0-other" if dist == name else real(dist))
    calls = _count_builds(monkeypatch)
    _same(list(pin.build_perpage_inputs(run_dir, ROWS, SCRAPED_ML)), ref)
    assert calls["group"] == 2  # both recomputed under the new key
    after = _memo_files(run_dir)
    assert set(before) < set(after) and len(after) == 4  # a new key folder; the old one is left alone


@pytest.mark.parametrize("status", [{"commit": "c" * 40, "dirty": True}, {"commit": None, "dirty": None},
                                    {"commit": "c" * 40, "dirty": None}])
def test_t17_dirty_or_unknown_commit_reads_and_writes_nothing(tmp_path, monkeypatch, status):
    ref = _serial(tmp_path, SCRAPED_ML)
    run_dir = _run_dir(tmp_path)
    _deployed(monkeypatch)
    list(pin.build_perpage_inputs(run_dir, ROWS, SCRAPED_ML))
    before = {p: (run_dir / pin.MEMO_DIR / p).read_bytes() for p in _memo_files(run_dir)}
    _deployed(monkeypatch, **status)
    calls = _count_builds(monkeypatch)
    _same(list(pin.build_perpage_inputs(run_dir, ROWS, SCRAPED_ML)), ref)
    assert calls["group"] == 2  # nothing read
    assert {p: (run_dir / pin.MEMO_DIR / p).read_bytes() for p in _memo_files(run_dir)} == before  # nothing written
    other = _run_dir(tmp_path / "other")
    list(pin.build_perpage_inputs(other, ROWS, SCRAPED_ML))
    assert _memo_files(other) == []


def test_t17_the_default_test_checkout_does_not_persist(tmp_path, monkeypatch):
    """Persistence needs a clean deployed commit: an installed package (no git) gets none."""
    monkeypatch.setattr(pin.deployment, "deployment_status",
                        lambda check_remote=True: {"commit": None, "dirty": None, "note": "not a git checkout"})
    assert pin.memo_key() is None


@pytest.mark.parametrize(("status", "reason"), [
    ({"commit": None, "dirty": None}, "no deployed commit"),
    ({"commit": "abc123", "dirty": True}, "dirty"),
    ({"commit": "abc123", "dirty": None}, "dirty state unknown"),
])
def test_s74_a_disabled_memo_logs_its_reason(monkeypatch, caplog, status, reason):
    """s74: when the persisted memo is off, one WARNING line says why."""
    monkeypatch.setattr(pin.deployment, "deployment_status", lambda check_remote=True: status)
    with caplog.at_level("WARNING", logger=pin.__name__):
        assert pin.memo_key() is None
    lines = [r.getMessage() for r in caplog.records if "inputs memo: not persisted" in r.getMessage()]
    assert len(lines) == 1 and reason in lines[0]


def test_t18_a_crash_before_the_replace_leaves_no_entry_used(tmp_path, monkeypatch, persisted):
    ref = _serial(tmp_path, SCRAPED_ML)
    run_dir = _run_dir(tmp_path)

    def crash(src, dst):
        raise OSError("simulated crash between the temporary write and the replace")
    monkeypatch.setattr(pin.os, "replace", crash)
    _same(list(pin.build_perpage_inputs(run_dir, ROWS, SCRAPED_ML)), ref)  # a write error is never a gate
    monkeypatch.undo()
    _deployed(monkeypatch)
    assert not [f for f in _memo_files(run_dir) if f.endswith(".bin")]
    key_dir = run_dir / pin.MEMO_DIR / pin._memo_digest(pin.memo_key())[:12]
    key_dir.mkdir(parents=True, exist_ok=True)
    (key_dir / f"{I1}.bin.tmp.99999").write_bytes(b"partial")  # a crashed writer's leftover: never read
    calls = _count_builds(monkeypatch)
    _same(list(pin.build_perpage_inputs(run_dir, ROWS, SCRAPED_ML)), ref)
    assert calls["group"] == 2 and (key_dir / f"{I1}.bin").exists() and (key_dir / f"{I2}.bin").exists()


def test_t19_no_second_pool_for_institutions_with_no_page(tmp_path, monkeypatch):
    """The run pass after a full first pass starts no pool, even with 64 or more page-less institutions."""
    inits = []

    class Capture:
        def __init__(self, inst_ids, blob, workers):
            inits.append(list(inst_ids))

        def result(self, inst_id):
            return None

        def skip(self, inst_id):
            pass

        def close(self):
            pass

    monkeypatch.setenv(WORKERS_ENV, "2")  # PARALLEL_MIN_INSTITUTIONS stays at its value (64)
    monkeypatch.setattr(pin, "_Prefetch", Capture)
    empty = [{**ROWS[2], "master_row_id": str(100 + k)} for k in range(pin.PARALLEL_MIN_INSTITUTIONS + 6)]
    rows = [*ROWS, *empty]
    built = pin.build_perpage_inputs(_run_dir(tmp_path), rows, SCRAPED_ML)
    first = list(built)
    assert len(inits) == 1 and len(inits[0]) == len(rows)  # the first pass: one pool
    second = list(built)
    assert len(inits) == 1  # the run pass: no pool
    _same(second, first)
