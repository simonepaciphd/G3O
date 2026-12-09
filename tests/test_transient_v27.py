"""RC-D-053 (PI ruling s57): transient Anthropic error classification and the retry policy (T1, T2).

Fakes only (``tests/_fake_anthropic_errors``); one check uses the real SDK classes when the SDK is
installed (constructed locally, no client, no network).
"""
from __future__ import annotations

import pytest

from g3o.extract import transient as tr
from tests import _fake_anthropic_errors as fe


@pytest.mark.parametrize("exc", [
    fe.RateLimitError("rate"), fe.InternalServerError("500"), fe.APIStatusError("503", status_code=503),
    fe.OverloadedError("Overloaded"), fe.APIConnectionError(), fe.APITimeoutError(),
])
def test_t1_transient_classes(exc):
    assert tr.is_transient(exc)


@pytest.mark.parametrize("exc", [
    fe.BadRequestError("bad"), fe.too_long(), fe.AuthenticationError("401"), fe.PermissionDeniedError("403"),
    fe.NotFoundError("404"), fe.RequestTimeoutStatus("408"), fe.ConflictError("409"),
    fe.UnprocessableEntityError("422"), RuntimeError("client connection reset"), ValueError("x"),
])
def test_t1_not_transient(exc):
    assert not tr.is_transient(exc)


def test_t1_a_same_named_class_of_another_library_never_matches():
    """The module check: openai's look-alike class names are not Anthropic errors."""
    other = type("RateLimitError", (Exception,), {"status_code": 429, "__module__": "openai._exceptions"})
    conn = type("APIConnectionError", (Exception,), {"__module__": "openai._exceptions"})
    status = type("APIStatusError", (Exception,), {"status_code": 529, "__module__": "openai"})
    assert not tr.is_transient(other("x")) and not tr.is_transient(conn("x")) and not tr.is_transient(status("x"))


def test_t1_prompt_too_long_is_a_400_only_and_not_transient():
    assert tr.is_prompt_too_long(fe.too_long()) and not tr.is_transient(fe.too_long())
    assert not tr.is_prompt_too_long(fe.BadRequestError("max_tokens: 99999999 > 64000"))
    assert not tr.is_prompt_too_long(fe.BadRequestError("Request exceeds the context window of the model"))  # unruled
    assert not tr.is_prompt_too_long(fe.InternalServerError("prompt is too long"))  # not a 400
    other = type("BadRequestError", (Exception,), {"status_code": 400, "__module__": "openai"})
    assert not tr.is_prompt_too_long(other("prompt is too long"))


def test_t1_error_record_and_billed_hint():
    rec = tr.error_record(fe.overloaded(3))
    assert rec == {"error": "OverloadedError: Overloaded", "error_class": "OverloadedError", "status_code": 529,
                   "request_id": "req_overloaded_3", "billed": False}
    conn = tr.error_record(fe.APIConnectionError())
    assert conn["billed"] == "unknown" and conn["status_code"] is None and conn["request_id"] is None


def test_t1_real_sdk_classes_when_installed():
    anthropic = pytest.importorskip("anthropic")
    httpx = pytest.importorskip("httpx")
    req = httpx.Request("POST", "https://api.anthropic.invalid/v1/messages")

    def status(cls, code, message="x"):
        return cls(message, response=httpx.Response(code, request=req), body=None)
    assert tr.is_transient(status(anthropic.RateLimitError, 429))
    assert tr.is_transient(status(anthropic.InternalServerError, 500))
    if hasattr(anthropic, "OverloadedError"):
        assert tr.is_transient(status(anthropic.OverloadedError, 529))
    assert tr.is_transient(anthropic.APIConnectionError(request=req))
    assert tr.is_transient(anthropic.APITimeoutError(request=req))
    assert not tr.is_transient(status(anthropic.BadRequestError, 400))
    assert not tr.is_transient(status(anthropic.ConflictError, 409))
    assert tr.is_prompt_too_long(status(anthropic.BadRequestError, 400,
                                        "prompt is too long: 2643304 tokens > 1000000 maximum"))


def test_t2_backoff_delays_within_jitter_bounds():
    low = tr.TransientRetryPolicy(random=lambda: 0.0)
    high = tr.TransientRetryPolicy(random=lambda: 1.0)
    nominal = [15, 30, 60, 120, 240]
    assert [low.delay(k) for k in range(1, 6)] == [d / 2 for d in nominal]
    assert [high.delay(k) for k in range(1, 6)] == nominal
    assert high.delay(10) == 300  # cap


def test_t2_retry_after_raises_never_lowers_and_is_capped():
    pol = tr.TransientRetryPolicy(random=lambda: 0.0)
    assert pol.delay(1, fe.OverloadedError("o", headers={"retry-after": "100"})) == 100
    assert pol.delay(5, fe.RateLimitError("r", headers={"retry-after": "1"})) == 120  # never lowers
    assert pol.delay(1, fe.RateLimitError("r", headers={"retry-after": "9999"})) == 300  # capped
    assert pol.delay(1, fe.InternalServerError("i", headers={"retry-after": "100"})) == 7.5  # 429/529 only
    assert pol.delay(1, fe.RateLimitError("r", headers={"retry-after": "soon"})) == 7.5  # unreadable: ignored


def test_t2_wait_uses_the_injected_sleep_and_the_defaults_are_the_ruled_ones():
    slept = []
    pol = tr.TransientRetryPolicy(sleep=slept.append, random=lambda: 0.5)
    pol.wait(2)
    assert slept == [22.5]
    default = tr.TransientRetryPolicy()
    assert (default.attempts, default.base_s, default.cap_s) == (6, 15, 300) and tr.TRANSIENT_HOLD_STOP == 25
    rec = default.record()
    assert rec["attempts"] == 6 and rec["retry_after_cap_s"] == 300 and rec["stop_after_consecutive_holds"] == 25
    with pytest.raises(ValueError):
        tr.TransientRetryPolicy(attempts=0)


@pytest.mark.parametrize("message", [
    "prompt is too long: 1052000 tokens > 1000000 maximum",
    "input length and `max_tokens` exceed context limit: 1000200 + 64000 > 1000000, decrease input length or `max_tokens`",
])
def test_s75_both_context_overflow_400_wordings_match(message):
    """s75: the provider's other overflow wording is held like "prompt is too long", on a 400 only."""
    assert tr.is_prompt_too_long(fe.BadRequestError(message)) and not tr.is_transient(fe.BadRequestError(message))
    assert not tr.is_prompt_too_long(fe.InternalServerError(message))  # not a 400
    assert not tr.is_prompt_too_long(fe.RequestTimeoutStatus(message))  # 408
    assert not tr.is_prompt_too_long(fe.BadRequestError("max_tokens: 99999999 > 64000"))


def test_s73_big_timeouts_get_three_attempts_everything_else_six():
    pol = tr.TransientRetryPolicy()
    big, small = tr.BIG_REQUEST_CHARS + 1, tr.BIG_REQUEST_CHARS
    assert pol.attempts_for(fe.APITimeoutError(), big) == 3
    assert pol.attempts_for(fe.APITimeoutError(), small) == 6  # over 600,000 only
    assert pol.attempts_for(fe.APITimeoutError(), None) == 6
    for other in (fe.overloaded(), fe.RateLimitError("r"), fe.InternalServerError("i"), fe.APIConnectionError()):
        assert pol.attempts_for(other, big) == 6  # a connection error that is not a timeout keeps 6
    assert tr.TransientRetryPolicy(attempts=2).attempts_for(fe.APITimeoutError(), big) == 2  # never above attempts
    rec = pol.record()
    assert rec["big_request_chars"] == 600_000 and rec["big_request_timeout_attempts"] == 3
