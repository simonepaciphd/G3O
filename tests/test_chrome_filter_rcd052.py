"""RC-D-052: chrome sent to models filtered to name and contact windows, 18,000-token backstop,
coder/extractor sentence, full chrome stored, per-page overhead guard (mocked jev; no network).

Test numbers follow the delta's test plan (``deltas/RC-D-052.md``, "Test plan").
"""

from __future__ import annotations

import importlib.util
import json
import math
import os
import sys
from dataclasses import replace
from pathlib import Path
from types import SimpleNamespace

import pytest

from g3o.classify import chrome_filter as cf
from g3o.classify import jev_page_code as jpc
from g3o.classify.questions.v27 import load_set
from g3o.common import attrition
from g3o.common import page_chunks as pch
from g3o.common import support_check as sc
from g3o.common.page_chunks import JEV_STATE_TOKEN_LIMIT, TokenEstimator
from g3o.extract import request_v27 as rq
from g3o.persist.page_artifact import build_page_artifact
from g3o.persist.stage6_adapters import PageArtifact
from g3o.run.presweep import source_row_v27 as srow
from g3o.run.presweep import stage_page_code as spc
from g3o.validate import stage6_quote
from tests.test_jev_page_code import CONTACT, DEFAULTS, FakeJev, cfg, rules  # noqa: F401

EST = TokenEstimator()
W = cf.CHROME_WINDOW_WORDS

#: The signed coder and extractor sentence (FINAL-TEXT-for-signoff.md item 4; RULINGS-1128 s51).
SIGNED_NOTE = ("chrome_text holds only excerpts of this page's header and footer, the passages around the "
               "institution's name and around contact details (other parts may be left out), followed by any "
               "e-mail addresses linked on the page.")
#: Signed shown_text of chrome_text (item 3a) and the B-Q4 append (item 3b).
SIGNED_SHOWN = ("verbatim excerpts of the stored chrome_text: every passage within 30 words of the institution's "
                "name (loose match) or of a contact signal, overlapping passages merged, one passage per line, cut "
                "at a word boundary, or at a character when there is none, to its first 18,000 estimated tokens; "
                "followed by extracted emails; the same "
                "excerpts accompany every part; omitted if not measured, or if no passage is kept and the page has "
                "no extracted email; the stored page record keeps the full chrome (RC-D-052)")
SIGNED_BQ4_APPEND = ('; narrowed by RC-D-052 (PI 2026-11-28 "B with 30 words", "1c, 2a 3a 4a 5b 6a 7b 8b", '
                     '"all as rec"): excerpts around name and contact signals, 18,000-token backstop, full chrome '
                     'stored')


def filler(n, word="lorem"):
    return [f"{word}{i}" for i in range(n)]


def mk(text="The council launched a ChatGPT pilot for staff.", chrome="Contact: ai@city.example",
       institution="City", emails=None, **kw):
    return jpc.PageInput(page_id="inst1:u1", institution_id="inst1", institution=institution, country="X",
                         level_of_government="local", url="https://city.example/ai", title="AI",
                         text=text, chrome_text=chrome, email_links=emails, **kw)


def ref_char_cut(text, limit=cf.CHROME_BACKSTOP_TOKENS):
    """The reference's character cut (filters.head_cap): longest head whose estimate is <= limit."""
    acc = 0.0
    for i, ch in enumerate(text):
        acc += EST.raw(ch)
        if math.ceil(acc - 1e-9) > limit:
            return text[:i]
    return text


# -- 1. windows ----------------------------------------------------------------------------------


def test_windows_merge():
    words = filler(200)
    near = list(words)
    near[50], near[60] = "contact", "contact"
    text = " ".join(near)
    assert cf.window_filter(text, "Nowhere") == " ".join(near[50 - W:60 + W + 1])  # one merged window
    far = list(words)
    far[50], far[150] = "contact", "contact"
    text = " ".join(far)
    out = cf.window_filter(text, "Nowhere")
    first, second = " ".join(far[50 - W:50 + W + 1]), " ".join(far[150 - W:150 + W + 1])
    assert out == first + "\n" + second
    for piece in out.split("\n"):  # each window an exact slice of the input
        assert piece in text
    # touching windows merge (word 50 + 30 = 80, word 111 - 30 = 81)
    touch = list(words)
    touch[50], touch[111] = "contact", "contact"
    assert "\n" not in cf.window_filter(" ".join(touch), "Nowhere")


# -- 2. loose name ---------------------------------------------------------------------------------


@pytest.mark.parametrize("seen", ["BUHL", "bühl", "Bühl-Information", "Stadt Bühl"])
def test_loose_name(seen):
    text = " ".join(filler(40) + [seen] + filler(40, "ipsum"))
    out = cf.filter_chrome(text, "Gemeinde Bühl")
    assert out and seen in out
    assert "Gemeinde Bühl" not in text  # an exact-only match would keep nothing


def test_loose_name_prefixes_longest_first_and_repeated():
    assert "springfield" in cf.name_variants("The City of Springfield")
    assert "buhl" in cf.name_variants("Landkreis Stadt Bühl")
    assert "cultura" in cf.name_variants("Ministero della Cultura")
    assert "ouro preto" in cf.name_variants("Prefeitura Municipal de Ouro Preto")
    # a variant under 3 characters is not searched
    assert "au" not in cf.name_variants("Stadt Au")
    assert cf.filter_chrome(" ".join(filler(20) + ["Au"] + filler(20)), "Stadt Au") == ""


# -- 3. unspaced scripts -------------------------------------------------------------------------


def test_unspaced_scripts_per_character():
    assert cf.NO_SPACE.pattern == sc._NO_SPACE.pattern
    han = "测" * 100 + "联系" + "测" * 100
    assert cf.window_filter(han, None) == han[100 - W:102 + W]  # 30 characters each side
    thai = "ก" * 100 + " tel " + "ก" * 100
    out = cf.window_filter(thai, None)
    start = 100 - W
    assert out == thai[start:105 + W]  # 30 Thai characters, " tel ", 30 Thai characters
    hangul = " ".join(["가나"] * 100 + ["연락처"] + ["가나"] * 100)  # Hangul is spaced: words by spaces
    assert cf.window_filter(hangul, None) == " ".join(["가나"] * W + ["연락처"] + ["가나"] * W)


# -- 4. contact signals ----------------------------------------------------------------------------


@pytest.mark.parametrize("kw", list(cf.CONTACT_KEYWORDS) + ["Tel.:", "FAX", "x@y.example", "+49 7223 9350",
                                                             "1234567"])
def test_contact_signals_kept(kw):
    text = " ".join(filler(50) + [kw] + filler(50, "ipsum"))
    assert kw in cf.filter_chrome(text, None)


@pytest.mark.parametrize("non", ["Hotel", "Telltale", "123456", "Telefax"])
def test_contact_signals_not_anchors(non):
    assert cf.filter_chrome(" ".join(filler(50) + [non] + filler(50, "ipsum")), None) == ""


def test_approved_lists_unchanged():
    assert len(cf.CONTACT_KEYWORDS) == 26 and "dirección" in cf.CONTACT_KEYWORDS and "e-mail" in cf.CONTACT_KEYWORDS
    assert len(cf.GENERIC_PREFIXES) == 61 and "prefeitura municipal de" in cf.GENERIC_PREFIXES
    assert cf.CHROME_WINDOW_WORDS == 30 and cf.CHROME_BACKSTOP_TOKENS == 18_000


# -- 5 / 12 / 14. empty result, emails only, chrome_status ---------------------------------------


NO_ANCHOR = "Home News Gallery Events Mayor History Culture Sport"


def test_empty_result_sends_no_chrome(rules):  # noqa: F811
    p = mk(chrome=NO_ANCHOR, emails=None)
    assert jpc.sent_chrome(p) == ""
    fake = FakeJev(dict(DEFAULTS))
    res = jpc.code_page(p, fake, cfg(rules))
    assert all(jpc.CHROME_STATE_FIELD not in s and jpc.CHROME_NOTE_FIELD not in s for s, _ in fake.calls)
    main_with_contact = [q for s, q in fake.calls if set(q) & set(CONTACT)]
    assert main_with_contact and all("core.page_verdict" in q or len(q) > 2 for q in main_with_contact)
    assert res.chrome_status == "no_excerpt"


def test_emails_only_when_no_excerpt(rules, monkeypatch):  # noqa: F811
    p = mk(chrome=NO_ANCHOR, emails=("a@x.example", "b@y.example"))
    assert jpc.sent_chrome(p) == "a@x.example\nb@y.example"
    fake = FakeJev(dict(DEFAULTS))
    res = jpc.code_page(p, fake, cfg(rules))
    chrome_calls = [(s, q) for s, q in fake.calls if jpc.CHROME_STATE_FIELD in s]
    assert chrome_calls and all(sorted(q) == sorted(CONTACT) for _, q in chrome_calls)
    for s, _ in chrome_calls:
        assert s[jpc.CHROME_STATE_FIELD] == "a@x.example\nb@y.example" and s[jpc.CHROME_NOTE_FIELD] == SIGNED_NOTE
    assert not any(set(q) & set(CONTACT) for s, q in fake.calls if jpc.CHROME_STATE_FIELD not in s)
    assert res.chrome_status == "no_excerpt"
    # extractor <chrome> block holds the same emails
    p1 = jpc.to_pass1_page(res, p)
    p1 = replace(p1, codes=(rq.PageCode("core.content_contact_named", res.chunks[0].chunk_id, "yes"),))
    msg = rq.build_user_message(p1, rq.select_requests(p1))
    assert f'<chrome id="{p1.chrome_id}">\na@x.example\nb@y.example\n</chrome>' in msg
    # CX-53 input is empty: the emails reach it as email_links
    seen = {}
    real = sc.extract_contact_emails

    def spy(contact, main, *, header_text=None, **kw):
        seen["header"] = header_text
        return real(contact, main, header_text=header_text, **kw)

    monkeypatch.setattr(sc, "extract_contact_emails", spy)
    value = srow.content_contact_emails("yes", p).value
    assert seen["header"] == "" and value == ["a@x.example", "b@y.example"]


def test_chrome_status_values(rules):  # noqa: F811
    fake = FakeJev(dict(DEFAULTS))
    c = cfg(rules)
    assert jpc.code_page(mk(chrome=NO_ANCHOR, emails=("a@x.example",)), fake, c).chrome_status == "no_excerpt"
    assert jpc.code_page(mk(chrome=NO_ANCHOR), fake, c).chrome_status == "no_excerpt"
    assert jpc.code_page(mk(chrome="   "), fake, c).chrome_status == "empty"
    assert jpc.code_page(mk(chrome=""), fake, c).chrome_status == "empty"
    assert jpc.code_page(mk(chrome="Contact: ai@city.example"), fake, c).chrome_status == "sent"
    assert jpc.code_page(mk(chrome=None), fake, c).chrome_status == "not_measured"
    assert jpc.sent_chrome(mk(chrome=None, emails=("a@x.example",))) is None


# -- 6 / 15. backstop ------------------------------------------------------------------------------


def test_backstop():
    chrome = " ".join(["Contact office hours phone"] * 30_000)
    filtered = cf.filter_chrome(chrome, None)
    assert EST.tokens(cf.window_filter(chrome, None)) > cf.CHROME_BACKSTOP_TOKENS
    assert EST.tokens(filtered) <= cf.CHROME_BACKSTOP_TOKENS
    assert EST.tokens(filtered) > cf.CHROME_BACKSTOP_TOKENS - 10
    assert chrome.startswith(filtered)  # head kept
    p = mk(chrome=chrome, emails=("a@x.example", "b@y.example"))
    sent = jpc.sent_chrome(p)
    assert sent == filtered + "\na@x.example\nb@y.example"  # emails appended whole and last


def _email_straddling_text():
    w = EST._weight("latin")
    m0 = int(cf.CHROME_BACKSTOP_TOKENS / (2 * w))
    email = "info@stadt.bayern"
    for m in range(m0 - 30, m0 + 30):
        text = "a " * m + email + " b"
        cut = ref_char_cut(text)
        if 2 * m < len(cut) < 2 * m + len(email) - 1:
            return text, 2 * m, cut
    raise AssertionError("no straddling fixture")


def test_backstop_whitespace_cut():
    text, email_start, ref = _email_straddling_text()
    assert "@" in ref and not ref.endswith("bayern")  # the reference's character cut splits the address
    out = cf.backstop_cut(text)
    assert out == text[:email_start].rstrip() and not out.endswith(" ") and "@" not in out
    # a CJK fixture is cut between two characters, not at the last ASCII space
    cjk = "abc " + "测" * 20_000
    out = cf.backstop_cut(cjk)
    assert EST.tokens(out) <= cf.CHROME_BACKSTOP_TOKENS < EST.tokens(cjk[:len(out) + 1])
    assert len(out) > 1000 and cjk.startswith(out)


def test_backstop_no_word_boundary_cuts_at_a_character():
    """RULINGS-1128 s51 1a: no word boundary before the cap -> cut at a character."""
    text = "x" * 200_000
    out = cf.backstop_cut(text)
    assert out and text.startswith(out)
    assert EST.tokens(out) <= cf.CHROME_BACKSTOP_TOKENS < EST.tokens(text[:len(out) + 1])
    assert out == ref_char_cut(text)
    # a boundary exists only after the cap: still a character cut of the first run
    text2 = "y" * 200_000 + " contact"
    assert cf.backstop_cut(text2) == ref_char_cut(text2)
    assert cf.backstop_cut("short text") == "short text"


# -- 7. oversized non-Latin page (shape of the wave-6 crash pages) ----------------------------------


def oversized_cyrillic_page():
    """Built from the shape of the real oversized pages (wave 6, e.g. a Ukrainian hromada site): a long
    Cyrillic navigation menu, one item per line, a contact item and a phone every few lines; ~60,000+
    characters, two T-014 emails."""
    lines = []
    i = 0
    while sum(len(x) + 1 for x in lines) < 62_000:
        lines += [f"Оголошення про проведення громадського обговорення {i}", "Новини громади", "Контакти",
                  f"Графік прийому громадян тел. (0412) 42-{i % 100:02d}-{(i * 7) % 100:02d}",
                  "Структура апарату ради", "Фотогалерея"]
        i += 1
    chrome = "\n".join(lines)
    return jpc.PageInput(page_id="INST-0637413:p", institution_id="INST-0637413",
                         institution="Клесівська селищна громада", country="Ukraine", level_of_government="local",
                         url="https://klesivska.example/ai", title="Новини",
                         text="Селищна рада запустила чат-бот на основі ChatGPT для мешканців громади.",
                         chrome_text=chrome, email_links=("rada@klesiv.example", "info@klesiv.example"))


def test_oversized_non_latin_fixture(rules):  # noqa: F811
    p = oversized_cyrillic_page()
    assert len(p.chrome_text) > 60_000
    assert EST.tokens(jpc.contact_text(p)) > JEV_STATE_TOKEN_LIMIT  # the unfiltered chrome alone is over budget
    fake = FakeJev(dict(DEFAULTS))
    res = jpc.code_page(p, fake, cfg(rules))
    assert res.status == "coded" and res.chrome_status == "sent"
    sent = [s[jpc.CHROME_STATE_FIELD] for s, _ in fake.calls if jpc.CHROME_STATE_FIELD in s]
    assert sent and all(x.endswith("\nrada@klesiv.example\ninfo@klesiv.example") for x in sent)
    assert EST.tokens(cf.filter_chrome(p.chrome_text, p.institution)) <= cf.CHROME_BACKSTOP_TOKENS


# -- 8. per-page overhead guard ----------------------------------------------------------------------


def test_prepare_raises_typed_overhead_errors():
    with pytest.raises(pch.RequestOverheadOverLimit) as ei:
        pch.prepare_page_requests("pg", "some text", serialize_request=lambda c: "x " * 100_000 + c.text,
                                  reserved_tokens=0)
    assert isinstance(ei.value, ValueError) and ei.value.page_id == "pg"
    assert ei.value.empty_estimate >= ei.value.budget == JEV_STATE_TOKEN_LIMIT
    with pytest.raises(pch.RequestOverheadOverLimit) as ei:  # fits empty, not even at one character
        pch.prepare_page_requests("pg", "ab", serialize_request=lambda c: "a" * 5 if not c.text else "a" * 200_000,
                                  reserved_tokens=0)
    assert ei.value.page_id == "pg" and ei.value.empty_estimate < ei.value.budget


def _pages_one_oversized_fixed_part():
    good = jpc.PageInput(page_id="i0:u", institution_id="i0", institution="City", country="X",
                         level_of_government="local", url="https://c0.example/ai", title="AI",
                         text="The council launched a ChatGPT pilot.", chrome_text=None)
    bad = replace(good, page_id="i0:v", url="https://c0.example/huge", title="Title " * 40_000)
    return [bad, good]


@pytest.fixture
def _fresh_ledger():
    attrition._reset_cache()
    yield
    attrition._reset_cache()


def test_overhead_guard_page_failed(tmp_path, rules, _fresh_ledger):  # noqa: F811
    bad, good = _pages_one_oversized_fixed_part()
    with pytest.raises(jpc.PageFailed) as ei:
        jpc.code_page(bad, FakeJev(dict(DEFAULTS)), cfg(rules))
    assert ei.value.reason == jpc.OVERHEAD_OVER_LIMIT == "jev_request_overhead_over_limit"
    m = spc.run_page_code_stage(tmp_path, [bad, good], ask_fn=FakeJev(dict(DEFAULTS)), config=cfg(rules),
                                concurrency=1)
    assert (m.n_coded, m.n_failed) == (1, 1)
    recs = attrition.read_records(tmp_path)
    assert [(r["reason"], r["url"]) for r in recs] == [(jpc.OVERHEAD_OVER_LIMIT, bad.url)]


def test_unrelated_value_error_propagates(tmp_path, rules, monkeypatch, _fresh_ledger):  # noqa: F811
    def boom(*a, **k):
        raise ValueError("something else")

    monkeypatch.setattr(jpc, "prepare_page_requests", boom)
    with pytest.raises(ValueError, match="something else"):
        spc.run_page_code_stage(tmp_path, _pages_one_oversized_fixed_part()[1:], ask_fn=FakeJev(dict(DEFAULTS)),
                                config=cfg(rules), concurrency=1)


# -- 9. readers: filtered vs full ---------------------------------------------------------------------


def long_chrome_page():
    chrome = (" ".join(filler(400, "head")) + " Kontakt: Rathaus City, Tel. 07223 935 0, info@city.example "
              + " ".join(filler(400, "foot")))
    return mk(chrome=chrome, emails=("press@city.example",))


def test_readers_filtered_vs_full(rules, monkeypatch, tmp_path):  # noqa: F811
    p = long_chrome_page()
    full, sent = jpc.contact_text(p), jpc.sent_chrome(p)
    filt = cf.filter_chrome(p.chrome_text, p.institution)
    assert sent == filt + "\npress@city.example" and len(sent) < len(full) and "head0 " not in sent
    # every payload the plan_layout probe measures carries the filtered text, never the full chrome
    c = cfg(rules)
    probes = []
    real_ser = jpc.serialize_request

    def spy(state, questions):
        out = real_ser(state, questions)
        probes.append(out)
        return out

    monkeypatch.setattr(jpc, "serialize_request", spy)
    jpc.plan_layout(p, c, jpc._setup(c))
    monkeypatch.setattr(jpc, "serialize_request", real_ser)
    chrome_probes = [x for x in probes if '"chrome_text"' in x]
    assert chrome_probes and all(json.dumps(sent, ensure_ascii=False) in x and "head0 " not in x
                                 for x in chrome_probes)
    fake = FakeJev(dict(DEFAULTS))
    res = jpc.code_page(p, fake, c)
    # build_state chrome field
    states = [s for s, _ in fake.calls if jpc.CHROME_STATE_FIELD in s]
    assert states and all(s[jpc.CHROME_STATE_FIELD] == sent for s in states)
    # extractor: chrome_shown filtered, chrome_text full; allow_chrome; message carries the filtered text
    p1 = jpc.to_pass1_page(res, p)
    assert p1.chrome_shown == sent and p1.chrome_text == full
    p1 = replace(p1, codes=(rq.PageCode("core.content_contact_details", res.chunks[0].chunk_id, "yes"),))
    plan = rq.select_requests(p1)
    assert plan.quote_tasks[0].allow_chrome
    msg = rq.build_user_message(p1, plan)
    assert sent in msg and full not in msg and "head0 " not in msg
    # every full-text reader: PageSources (both constructors), _quote_source, artifact verify, Stage 6 source
    ps = sc.PageSources.from_page(p1)
    assert ps.chrome_text == full
    item = {"input_text": "main_plus_chrome"}
    ev = sc.CodeEvidence(item_id="core.content_contact_details", value="yes", chunk_id=res.chunks[0].chunk_id,
                         quote="head0 head1", quote_chunk_id=p1.chrome_id, entailment=None)
    assert sc._quote_source(ev, item, ps) == full
    text, segments = build_page_artifact(p.page_id, p.text, res.chunks, jpc.contact_text(p))
    PageArtifact("s1", "a.txt", text, segments).verify(ps)  # passes on the full chrome
    with pytest.raises(ValueError, match="differs"):
        PageArtifact("s1", "a.txt", text, segments).verify(replace(ps, chrome_text=sent))
    src = SimpleNamespace(quote_chunk_id=p1.chrome_id, producing_chunk_id=res.chunks[0].chunk_id, sources=ps)
    assert stage6_quote._source_text(item, src) == full


def test_cx53_reads_filtered_chrome_after_backstop(monkeypatch):
    early = "Contact office@city.example"
    late = "late@city.example"
    chrome = early + " " + " ".join(["Contact phone hours"] * 30_000) + " " + late
    p = mk(chrome=chrome, emails=("press@city.example",))
    seen = {}
    real = sc.extract_contact_emails

    def spy(contact, main, *, header_text=None, **kw):
        seen["header"] = header_text
        return real(contact, main, header_text=header_text, **kw)

    monkeypatch.setattr(sc, "extract_contact_emails", spy)
    value = srow.content_contact_emails("yes", p).value
    assert seen["header"] == cf.filter_chrome(chrome, "City")  # after the backstop, no appended emails
    assert "press@city.example" not in seen["header"]
    assert value == ["office@city.example", "press@city.example"]  # the address beyond the cut is lost


# -- 10. chrome_note and question set -----------------------------------------------------------------


def test_chrome_note(rules):  # noqa: F811
    assert cf.CHROME_NOTE == SIGNED_NOTE
    p = mk()
    fake = FakeJev(dict(DEFAULTS))
    res = jpc.code_page(p, fake, cfg(rules))
    for s, q in fake.calls:
        if set(q) & set(CONTACT):
            keys = list(s)
            assert keys[-2:] == [jpc.CHROME_NOTE_FIELD, jpc.CHROME_STATE_FIELD] and s[jpc.CHROME_NOTE_FIELD] == SIGNED_NOTE
        else:
            assert jpc.CHROME_NOTE_FIELD not in s and jpc.CHROME_STATE_FIELD not in s
    p1 = jpc.to_pass1_page(res, p)
    with_task = replace(p1, codes=(rq.PageCode("core.content_contact_named", res.chunks[0].chunk_id, "yes"),))
    lines = rq.build_user_message(with_task, rq.select_requests(with_task)).split("\n")
    i = lines.index(f'<chrome id="{p1.chrome_id}">')
    assert lines[i - 1] == SIGNED_NOTE and lines.count(SIGNED_NOTE) == 1
    no_task = replace(p1, codes=())
    assert SIGNED_NOTE not in rq.build_user_message(no_task, rq.select_requests(no_task))


def test_question_set_declares_rcd052():
    doc = load_set("page")
    fields = [f["name"] for f in doc["state"]["fields"]]
    assert fields[-3:] == ["page_text", "chrome_note", "chrome_text"]
    by = {f["name"]: f for f in doc["state"]["fields"]}
    assert by["chrome_text"]["shown_text"] == SIGNED_SHOWN
    assert by["chrome_note"]["shown_text"] == SIGNED_NOTE
    assert by["chrome_note"]["value"] == "builder text (RC-D-052 4 a), only in the chrome request when chrome is sent"
    bq4 = next(nv for nv in doc["non_verbatim"] if nv["packet_item"] == "B-Q4")
    assert bq4["approval_record"] == ('PI 2026-11-07 recovery reply "1a": chrome_text verbatim then emails in the '
                                      'same chrome_text field; full chrome, not footer-only' + SIGNED_BQ4_APPEND)


# -- 11. reference parity (offline; the reference lives outside the repo) -----------------------------


def _reference():
    d = os.environ.get("G3O_CHROME_REFERENCE_DIR")
    if not d or not (Path(d) / "filters.py").exists():
        pytest.skip("reference filter not available (set G3O_CHROME_REFERENCE_DIR)")
    spec = importlib.util.spec_from_file_location("chrome_reference_filters", Path(d) / "filters.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


def test_reference_parity():
    ref = _reference()
    assert cf.GENERIC_PREFIXES == tuple(ref.GENERIC_PREFIXES) and cf.CONTACT_KEYWORDS == tuple(ref.KEYWORDS)
    cases = [
        (" ".join(filler(80) + ["Gemeinde", "Bühl"] + filler(80) + ["Tel.", "07223", "935-0"] + filler(80)),
         "Gemeinde Bühl"),
        (long_chrome_page().chrome_text, "City"),
        (oversized_cyrillic_page().chrome_text[:20_000], "Клесівська селищна громада"),
        ("测" * 100 + "联系" + "测" * 100 + " fax " + "ก" * 90, "Nowhere"),
        (NO_ANCHOR, "City"),
    ]
    for text, name in cases:
        assert cf.window_filter(text, name) == ref.window_filter(text, name, "loose", 30)


# -- 13. trailing ", <prefix>" dropped (O-4 a) ---------------------------------------------------------


@pytest.mark.parametrize("name,seen", [("Horn-Bad Meinberg, Stadt", "Horn-Bad Meinberg"),
                                       ("Bühl, Stadt", "Bühl"), ("Bühl, Gemeinde", "Bühl")])
def test_trailing_prefix_suffix_dropped(name, seen):
    text = " ".join(filler(40) + ["Willkommen", "in", seen] + filler(40, "ipsum"))
    assert seen in cf.filter_chrome(text, name)


def test_trailing_suffix_not_on_list_kept():
    assert "halle" not in cf.name_variants("Halle, Saale")
    assert cf.filter_chrome(" ".join(filler(40) + ["Halle"] + filler(40)), "Halle, Saale") == ""
    assert cf.filter_chrome(" ".join(filler(40) + ["Au"] + filler(40)), "Au, Stadt") == ""
    assert "au" not in cf.name_variants("Au, Stadt")
