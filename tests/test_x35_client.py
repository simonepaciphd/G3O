"""The X35 entailment client (PI ruling 139 a) and its two gates. Fake SDK clients only."""
from __future__ import annotations

import json
import sys
import types
from types import SimpleNamespace
from typing import Any

import pytest

from g3o.common import support_check as sc
from g3o.common.support_check import Entailment, SupportGateError
from g3o.extract import x35_client as xc

USAGE = {"input_tokens": 300, "output_tokens": 40, "cache_read_input_tokens": 0, "cache_creation_input_tokens": 0}
QUESTION = "Does the text state that CivicBot is a chatbot?"
WINDOW = "The city launched CivicBot, a chatbot {with braces} for residents."


def _message(payload: Any, *, stop: str = "end_turn", usage: dict | None = None) -> SimpleNamespace:
    text = payload if isinstance(payload, str) else json.dumps(payload)
    return SimpleNamespace(model="claude-haiku-5-5", id="msg-1", _request_id="req-1", stop_reason=stop,
                           usage=dict(USAGE if usage is None else usage),
                           content=[{"type": "thinking", "thinking": "..."}, {"type": "text", "text": text}])


class FakeSDK:
    def __init__(self, *replies: Any) -> None:
        self.replies = list(replies)
        self.params: list[dict[str, Any]] = []
        self.messages = SimpleNamespace(create=self._create)

    def _create(self, **params: Any) -> Any:
        self.params.append(params)
        return self.replies.pop(0)


def _client(*replies: Any) -> tuple[xc.AnthropicX35Client, FakeSDK]:
    sdk = FakeSDK(*replies)
    return xc.AnthropicX35Client(sdk, model="claude-haiku-5-5", probability_source="stated"), sdk


def test_probability_source_is_ruled_stated_and_wording_approved():
    assert xc.X35_PROBABILITY_SOURCE == "stated"  # PI ruling Q159 a (2026-11-16)
    assert xc.X35_INSTRUCTION_APPROVED_SHA256 == "6f048d6018bba9cb8ebc9027a45ece29a80b8b9de5ae19173d3f67580900861c"  # PI Q160
    assert xc.x35_instruction_sha256() == xc.X35_INSTRUCTION_APPROVED_SHA256  # the pin is the wording
    assert xc.X35_PROBABILITY_SOURCES == frozenset({"stated"})
    assert xc.X35_EFFORT == "medium"
    assert isinstance(xc.X35_MAX_TOKENS, int) and xc.X35_MAX_TOKENS > 0


def test_params_shape_model_schema_effort_and_exact_question():
    client, sdk = _client(_message({"answer": "true", "probability": 0.93}))
    client(QUESTION, WINDOW)
    (params,) = sdk.params
    assert params["model"] == "claude-haiku-5-5"
    assert params["max_tokens"] == xc.X35_MAX_TOKENS
    assert params["system"] == xc.X35_SYSTEM_DRAFT
    assert params["output_config"] == {"effort": xc.X35_EFFORT,
                                       "format": {"type": "json_schema", "schema": xc.X35_OUTPUT_SCHEMA}}
    assert xc.X35_OUTPUT_SCHEMA["properties"]["answer"]["enum"] == ["true", "false"]
    assert set(xc.X35_OUTPUT_SCHEMA["required"]) == {"answer", "probability"}
    (msg,) = params["messages"]
    assert msg["role"] == "user"
    assert msg["content"] == xc.X35_USER_TEMPLATE_DRAFT.format(text=WINDOW, question=QUESTION)
    assert msg["content"].endswith("\n\n" + QUESTION)  # the question exactly as given
    assert WINDOW in msg["content"]  # the window whole, never truncated
    assert not any(k in params for k in ("thinking", "temperature", "top_p"))


def test_model_is_the_one_passed_and_required():
    client, sdk = _client(_message({"answer": "false", "probability": 0.7}))
    client2 = xc.AnthropicX35Client(sdk, model="pinned-x35", probability_source="stated")
    assert client2.params(QUESTION, WINDOW)["model"] == "pinned-x35"
    with pytest.raises(ValueError, match="x35 model"):
        xc.AnthropicX35Client(sdk, model="", probability_source="stated")
    with pytest.raises(ValueError, match="not implemented"):
        xc.AnthropicX35Client(sdk, model="m", probability_source="logprobs")
    with pytest.raises(ValueError, match="injected"):
        xc.AnthropicX35Client(None, model="m", probability_source="stated")
    assert "key" not in repr(client).lower()


@pytest.mark.parametrize("answer,prob,expected", [
    ("true", 0.93, Entailment("true", 0.93)),
    ("false", 0.81, Entailment("false", 0.81)),
    ("true", 1, Entailment("true", 1.0)),
    ("true", 0, Entailment("true", 0.0)),
])
def test_parses_answer_and_stated_probability(answer, prob, expected):
    client, _ = _client(_message({"answer": answer, "probability": prob}))
    ent, usage = client.entail_with_usage(QUESTION, WINDOW)
    assert ent == expected and usage == USAGE


@pytest.mark.parametrize("payload", [
    {"answer": "true"},
    {"answer": "true", "probability": None},
    {"answer": "true", "probability": "0.9"},
    {"answer": "true", "probability": True},
    {"answer": "true", "probability": 1.2},
    {"answer": "true", "probability": -0.1},
    '{"answer": "true", "probability": NaN}',
])
def test_missing_or_invalid_probability_is_none_and_fails_the_bar(payload):
    client, _ = _client(_message(payload))
    ent = client(QUESTION, WINDOW)
    assert ent == Entailment("true", None)
    flags: list[str] = []
    assert sc._entailment_fails(ent, 0.8, flags) is True
    assert flags == [sc.ENTAILMENT_PROBABILITY_UNAVAILABLE]


@pytest.mark.parametrize("reply,match", [
    (_message({"answer": "maybe", "probability": 0.9}), "'true' or 'false'"),
    (_message("not json"), "not JSON"),
    (_message([1, 2]), "not a JSON object"),
    (_message({"answer": "true", "probability": 0.9}, stop="refusal"), "refusal"),
    (_message({"answer": "true", "probability": 0.9}, stop="max_tokens"), "max_tokens"),
])
def test_no_usable_answer_raises_with_the_billed_usage(reply, match):
    client, _ = _client(reply)
    with pytest.raises(xc.X35ResponseError, match=match) as err:
        client(QUESTION, WINDOW)
    assert err.value.usage == USAGE


def _settings(model: str = "claude-haiku-5-5") -> SimpleNamespace:
    return SimpleNamespace(x35_model=model)


def _creds(key: str | None = "anthropic-test") -> SimpleNamespace:
    return SimpleNamespace(anthropic_api_key=key)


def test_x35_entail_fn_module_defaults_open_x35_and_a_changed_wording_shuts_it(monkeypatch):
    """Q159 a and Q160: the module defaults return the lazy client; a wording off the pin refuses."""
    from g3o.run.presweep import v27_entry

    fn = v27_entry.x35_entail_fn(_settings(), _creds())
    assert isinstance(fn, v27_entry.LazyX35) and not fn.constructed
    monkeypatch.setattr(xc, "X35_SYSTEM_DRAFT", xc.X35_SYSTEM_DRAFT + " ")  # the hash reads it at call time
    assert xc.x35_instruction_sha256() != xc.X35_INSTRUCTION_APPROVED_SHA256
    fn = v27_entry.x35_entail_fn(_settings(), _creds())
    assert fn is sc.run_entailment
    with pytest.raises(SupportGateError, match="Q160"):
        fn(QUESTION, WINDOW)


def test_stated_probability_meets_the_r081_bar_exactly_as_jev_would():
    """Q159 a: the 0.8 bar applies to the stated number, nothing else about it changes."""
    for ent, fails in ((Entailment("true", 0.8), False), (Entailment("true", 0.79), True),
                       (Entailment("false", 0.99), True)):
        flags: list[str] = []
        assert sc._entailment_fails(ent, 0.8, flags) is fails and flags == []


def test_x35_entail_fn_returns_the_lazy_client_once_source_and_wording_are_approved(monkeypatch):
    from g3o.run.presweep import v27_entry

    built: list[dict[str, Any]] = []
    sdk = FakeSDK(_message({"answer": "true", "probability": 0.9}))

    class Anthropic:
        def __init__(self, **kw: Any) -> None:
            built.append(kw)
            self.messages = sdk.messages

    module = types.ModuleType("anthropic")
    module.Anthropic = Anthropic  # type: ignore[attr-defined]
    monkeypatch.setitem(sys.modules, "anthropic", module)
    monkeypatch.setattr(xc, "X35_PROBABILITY_SOURCE", "stated")
    monkeypatch.setattr(xc, "X35_INSTRUCTION_APPROVED_SHA256", xc.x35_instruction_sha256())  # review O2 M2

    fn = v27_entry.x35_entail_fn(_settings("pinned-x35"), _creds())
    assert isinstance(fn, v27_entry.LazyX35) and fn is not sc.run_entailment
    assert not fn.constructed and built == []  # nothing built before the first call
    assert "anthropic-test" not in repr(fn)
    ent, usage = fn.entail_with_usage(QUESTION, WINDOW)
    assert ent == Entailment("true", 0.9) and usage == USAGE
    assert built == [{"api_key": "anthropic-test", "max_retries": 0}]  # PI ruling 135 a
    assert sdk.params[0]["model"] == "pinned-x35"  # the pinned x35_model (RC-D-033 C1 a)


def test_wording_hash_is_sha256_of_system_nul_user_template():
    import hashlib

    expected = hashlib.sha256((xc.X35_SYSTEM_DRAFT + "\0" + xc.X35_USER_TEMPLATE_DRAFT).encode("utf-8")).hexdigest()
    assert xc.x35_instruction_sha256() == expected and len(expected) == 64
    assert xc.x35_instruction_sha256(xc.X35_SYSTEM_DRAFT + " ") != expected  # any wording change moves the hash
    assert xc.X35_INSTRUCTION_APPROVED_SHA256 == expected  # PI Q160: the approved wording is pinned


@pytest.mark.parametrize("source,approved", [
    ("stated", None),  # the probability source alone opens nothing
    (None, "draft"),  # the approved wording alone opens nothing
    ("stated", "0" * 64),  # an approved hash of other wording: the DRAFT is not it
])
def test_x35_entail_fn_needs_both_gates(monkeypatch, source, approved):
    from g3o.run.presweep import v27_entry

    monkeypatch.setattr(xc, "X35_PROBABILITY_SOURCE", source)
    monkeypatch.setattr(xc, "X35_INSTRUCTION_APPROVED_SHA256",
                        xc.x35_instruction_sha256() if approved == "draft" else approved)
    assert v27_entry.x35_entail_fn(_settings(), _creds()) is sc.run_entailment


def test_journal_records_x35_usage_per_request_and_replays_without_it(tmp_path):
    from g3o.run.presweep.stage_validate_v27 import RequestJournal

    path = tmp_path / "journal.jsonl"
    journal = RequestJournal(path)
    _, wrap_entail = journal.seams({"x35_model": "claude-haiku-5-5"})
    client, _ = _client(_message({"answer": "true", "probability": 0.9}),
                        _message({"answer": "true", "probability": 0.9}, stop="refusal",
                                 usage={**USAGE, "output_tokens": 5}))
    entail = wrap_entail(client)
    assert entail(QUESTION, WINDOW) == Entailment("true", 0.9)
    # PI ruling Q169 b: the billed refusal is an answer with no probability, returned, not raised
    assert entail(QUESTION, WINDOW + " more") == Entailment(sc.X35_NON_ANSWER, None)
    assert journal.x35_usages() == [USAGE, {**USAGE, "output_tokens": 5}]
    assert journal.usage()["x35_calls"] == 2 and journal.usage()["x35_failed"] == 0
    entries = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
    assert entries[0]["kind"] == "x35" and entries[0]["response"] == {"value": "true", "probability": 0.9,
                                                                       "usage": USAGE}
    assert entries[1]["kind"] == "x35" and entries[1]["response"]["value"] == sc.X35_NON_ANSWER
    assert entries[1]["response"]["probability"] is None and "refusal" in entries[1]["response"]["non_answer"]
    assert entries[1]["response"]["usage"] == {**USAGE, "output_tokens": 5}

    reloaded = RequestJournal(path, read_only=True)
    _, wrap_again = reloaded.seams({"x35_model": "claude-haiku-5-5"})

    def no_call(*_a: Any) -> Entailment:
        raise AssertionError("a recorded X35 answer must be replayed")

    assert wrap_again(no_call)(QUESTION, WINDOW) == Entailment("true", 0.9)  # usage key not passed on
    assert wrap_again(no_call)(QUESTION, WINDOW + " more") == Entailment(sc.X35_NON_ANSWER, None)
    assert reloaded.x35_usages() == [USAGE, {**USAGE, "output_tokens": 5}]


def test_journal_of_a_plain_entail_fn_records_no_usage(tmp_path):
    from g3o.run.presweep.stage_validate_v27 import RequestJournal

    path = tmp_path / "journal.jsonl"
    journal = RequestJournal(path)
    _, wrap_entail = journal.seams({"x35_model": "fake"})
    assert wrap_entail(lambda q, t: Entailment("false", 0.95))(QUESTION, WINDOW) == Entailment("false", 0.95)
    entry = json.loads(path.read_text(encoding="utf-8").splitlines()[0])
    assert entry["response"] == {"value": "false", "probability": 0.95}
    assert journal.x35_usages() == [None]


def test_journal_does_not_record_a_responseless_x35_failure_q163c(tmp_path):
    """PI ruling Q163 c (2026-11-16; supersedes the review O2 M1 ``usage_absent: no_response`` marker):
    an exception raised before any response came back is not journaled, exactly as an extractor call
    under 131.1 b, so it is neither counted, nor priced, nor makes the X35 part unpriced, and a resume
    asks it again. A billed non-answer is kept (Q169 b)."""
    from g3o.run.presweep.stage_validate_v27 import RequestJournal

    path = tmp_path / "journal.jsonl"
    journal = RequestJournal(path)
    _, wrap_entail = journal.seams({"x35_model": "claude-haiku-5-5"})

    def transport_error(*_a: Any) -> Entailment:
        raise ConnectionError("simulated connection reset before any response")

    with pytest.raises(ConnectionError):
        wrap_entail(transport_error)(QUESTION, WINDOW)
    client, _ = _client(_message({"answer": "true", "probability": 0.9}, stop="refusal"))
    # PI ruling Q169 b: a billed non-answer is a replayed x35 answer, not a failure
    assert wrap_entail(client)(QUESTION, WINDOW + " other") == Entailment(sc.X35_NON_ANSWER, None)
    entries = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
    assert [e["kind"] for e in entries] == ["x35"]  # Q163 c: the responseless failure is not journaled
    assert "usage_absent" not in entries[0]["response"] and entries[0]["response"]["usage"] == USAGE
    assert journal.usage()["x35_failed"] == 0 and journal.usage()["x35_calls"] == 1  # uncounted
    assert journal.x35_usages() == [USAGE]  # the responseless failure is not priced (never $0, never None)
    assert RequestJournal(path, read_only=True).x35_usages() == [USAGE]

    # a resume asks the responseless request again (nothing to replay)
    asked: list[str] = []
    resumed = RequestJournal(path)
    _, wrap_again = resumed.seams({"x35_model": "claude-haiku-5-5"})
    assert wrap_again(lambda q, t: asked.append(t) or Entailment("true", 0.9))(QUESTION, WINDOW) == Entailment(
        "true", 0.9)
    assert asked == [WINDOW] and resumed.live == 1


def test_journal_reads_an_old_no_response_entry_as_absent_q163c(tmp_path):
    """PI ruling Q163 c, backward compatibility: a journal written before Q163 c may hold an ``x35_failed``
    entry marked ``usage_absent: no_response``. It loads without error and is read as absent: not counted
    in ``usage()``, not in ``x35_usages()``, not timed, not towards the O2 M4 cap, and the request is asked
    again. The line itself stays on disk (it is never rewritten)."""
    from g3o.run.presweep.stage_validate_v27 import (
        EXTRACT_REJECT_CAP,
        X35_NO_RESPONSE,
        X35_USAGE_ABSENT,
        RequestJournal,
    )

    path = tmp_path / "journal.jsonl"
    probe = RequestJournal(tmp_path / "probe.jsonl")
    _, wrap_probe = probe.seams({"x35_model": "fake"})
    wrap_probe(lambda q, t: Entailment("true", 0.9))(QUESTION, WINDOW)
    key = json.loads((tmp_path / "probe.jsonl").read_text(encoding="utf-8").splitlines()[0])["key"]
    old = [{"kind": "x35_failed", "key": key, "n": n, "elapsed_ms": 1000,
            "response": {"error": "ConnectionError: reset", X35_USAGE_ABSENT: X35_NO_RESPONSE}}
           for n in range(EXTRACT_REJECT_CAP + 1)]
    path.write_bytes(b"".join(json.dumps(e).encode("utf-8") + b"\n" for e in old))
    before = path.read_bytes()

    for journal in (RequestJournal(path, read_only=True), RequestJournal(path)):
        assert journal.usage()["x35_failed"] == 0 and journal.usage()["request_ms"] == 0
        assert journal.x35_usages() == []
        assert journal.x35_failures(key) == 0
    assert path.read_bytes() == before
    journal = RequestJournal(path)
    _, wrap_entail = journal.seams({"x35_model": "fake"})
    assert wrap_entail(lambda q, t: Entailment("false", 0.95))(QUESTION, WINDOW) == Entailment("false", 0.95)
    assert journal.live == 1 and journal.x35_usages() == [None]


def test_x35_non_answer_is_replayed_on_resume_and_never_rebilled_q169b(tmp_path):
    """PI ruling Q169 b: a non-answer (refusal, max_tokens stop, unparseable output) is journaled once as
    an x35 answer with no probability and its billed usage; every later run replays it, with no call."""
    from g3o.run.presweep.stage_validate_v27 import EXTRACT_REJECT_CAP, RequestJournal

    calls: list[tuple[str, str]] = []

    def non_answer(question: str, text: str) -> Entailment:
        calls.append((question, text))
        raise xc.X35ResponseError("X35 output is not JSON: Expecting value", usage=dict(USAGE))

    path = tmp_path / "journal.jsonl"
    for run in range(EXTRACT_REJECT_CAP + 2):  # more resumes than the old cap allowed
        journal = RequestJournal(path)
        _, wrap_entail = journal.seams({"x35_model": "fake"})
        assert wrap_entail(non_answer)(QUESTION, WINDOW) == Entailment(sc.X35_NON_ANSWER, None)
        assert (journal.live, journal.replayed) == ((1, 0) if run == 0 else (0, 1))
        assert journal.x35_usages() == [USAGE]  # billed once, priced once
    assert len(calls) == 1
    lines = path.read_text(encoding="utf-8").splitlines()
    assert len(lines) == 1 and json.loads(lines[0])["kind"] == "x35"


def test_x35_cap_is_an_inert_backstop_for_other_billed_exceptions(tmp_path):
    """Review O2 M4 cap, kept after PI ruling Q169 b as a backstop: X35 non-answers no longer reach it;
    only a billed exception that is not an X35ResponseError (the production client raises none) counts.
    After the cap the journal refuses the live call (X35FailCapReached), also after a reload, until a PI
    release names the key. Responseless failures are not journaled (PI Q163 c) and never count towards it."""
    from g3o.run.presweep.stage_validate_v27 import (
        EXTRACT_REJECT_CAP,
        RequestJournal,
        X35FailCapReached,
    )

    calls: list[tuple[str, str]] = []

    class BilledOther(RuntimeError):
        def __init__(self, message: str, usage: dict[str, Any]) -> None:
            super().__init__(message)
            self.usage = usage

    def billed_refusal(question: str, text: str) -> Entailment:
        calls.append((question, text))
        raise BilledOther("billed, not a non-answer", usage=dict(USAGE))

    def transport_error(question: str, text: str) -> Entailment:
        calls.append((question, text))
        raise ConnectionError("no response")

    path = tmp_path / "journal.jsonl"
    journal = RequestJournal(path)
    _, wrap_entail = journal.seams({"x35_model": "fake"})
    for _ in range(EXTRACT_REJECT_CAP + 1):  # responseless failures never reach the cap
        with pytest.raises(ConnectionError):
            wrap_entail(transport_error)(QUESTION, WINDOW)
    for _ in range(EXTRACT_REJECT_CAP):
        with pytest.raises(BilledOther):
            wrap_entail(billed_refusal)(QUESTION, WINDOW)
    assert len(calls) == 2 * EXTRACT_REJECT_CAP + 1
    with pytest.raises(X35FailCapReached) as capped:
        wrap_entail(billed_refusal)(QUESTION, WINDOW)
    assert isinstance(capped.value, RuntimeError) and capped.value.failures == EXTRACT_REJECT_CAP
    assert len(calls) == 2 * EXTRACT_REJECT_CAP + 1  # no live call was made
    assert wrap_entail(lambda q, t: Entailment("true", 0.9))(QUESTION, WINDOW + " other") == Entailment("true", 0.9)

    reloaded = RequestJournal(path)  # the cap holds on every later load
    _, wrap_again = reloaded.seams({"x35_model": "fake"})
    with pytest.raises(X35FailCapReached):
        wrap_again(billed_refusal)(QUESTION, WINDOW)
    assert len(calls) == 2 * EXTRACT_REJECT_CAP + 1
    reloaded.record_release({"keys": [capped.value.key], "all": False, "released_by": "PI", "date": "2026-11-16",
                             "file_sha256": "f" * 64})
    assert wrap_again(lambda q, t: Entailment("false", 0.95))(QUESTION, WINDOW) == Entailment("false", 0.95)


@pytest.mark.parametrize("key", ["", None])
def test_lazy_x35_refuses_an_empty_key(key):
    """Review O2 L2: never an SDK client built with ``api_key=""``."""
    from g3o.run.presweep import v27_entry

    with pytest.raises(ValueError, match="non-empty Anthropic API key"):
        v27_entry.LazyX35(key, "claude-haiku-5-5", "stated")  # type: ignore[arg-type]


def test_x35_transient_error_response_is_retried(monkeypatch):
    """The wave-6b 529 crash (2026-12-05): an overloaded X35 call is asked again, bounded."""
    from g3o.extract import anthropic_client as ac

    class Overloaded(Exception):
        status_code = 529
        request_id = "req_529"

    waits: list[int] = []
    monkeypatch.setattr(ac, "_retry_sleep", waits.append)
    client, sdk = _client(Overloaded(), _message({"answer": "true", "probability": 0.9}))

    def create(**params: Any) -> Any:
        sdk.params.append(params)
        reply = sdk.replies.pop(0)
        if isinstance(reply, Exception):
            raise reply
        return reply

    sdk.messages = SimpleNamespace(create=create)
    answer, usage = client.entail_with_usage(QUESTION, WINDOW)
    assert answer.value == "true" and usage == USAGE
    assert len(sdk.params) == 2 and sdk.params[0] == sdk.params[1] and waits == [1]
