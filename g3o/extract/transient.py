"""Transient Anthropic errors and the journaled retry policy of the v2.7 per-page stage (RC-D-053).

PI ruling s57 (RULINGS-1209, 2026-12-09): a transient Anthropic error (429, a 5xx including 529, or a
connection error / timeout with no response) is retried in code, each failed attempt journaled
(fsynced) before the wait (ruling 135 a's goal: no attempt goes unrecorded; the SDK keeps
``max_retries=0``). When the attempts are spent the institution is held (``transient_api_hold``) and
the run goes on; the next resume asks the request again. PI ruling s66 (Q6): 408 and 409 are outside
the ruled set and stay run-stopping. PI ruling s64 (Q3): a 400 "prompt is too long" is not transient;
the per-page stage holds it as ``oversize_page`` (:func:`is_prompt_too_long`).

No import-time dependency on the SDK (as :mod:`g3o.extract.anthropic_client`): an error is classified
by the names of the classes in its MRO that come from an ``anthropic`` module, so the test suite runs
without the SDK, and a same-named class of another library (openai) never matches.
"""

from __future__ import annotations

import random as _random
import time
from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Any

#: RC-D-053 s57 (design 1.3; procedural constants): attempts per call, first backoff and its cap (seconds)
TRANSIENT_ATTEMPTS = 6
TRANSIENT_BASE_S = 15.0
TRANSIENT_CAP_S = 300.0
#: RC-D-053 s66 (Q4): the per-page pass stops after this many institutions in a row held ``transient_api_hold``
TRANSIENT_HOLD_STOP = 25
#: the status codes whose ``retry-after`` header can raise the wait (design 1.3)
_RETRY_AFTER_STATUSES = frozenset({429, 529})
#: the provider's messages for a request over the context window (RC-D-053 s64; s75 adds the second wording,
#: "input length and `max_tokens` exceed context limit ...", also a 400 invalid_request_error)
PROMPT_TOO_LONG = "prompt is too long"
CONTEXT_LIMIT_WORDINGS = (PROMPT_TOO_LONG, "exceed context limit", "exceeds the context window")
#: RC-D-053 s73: a timeout on a request of more than this many characters gets fewer attempts (BIG_TIMEOUT_ATTEMPTS)
BIG_REQUEST_CHARS = 600_000
BIG_TIMEOUT_ATTEMPTS = 3


def _sdk_names(exc: BaseException) -> set[str]:
    return {c.__name__ for c in type(exc).__mro__ if str(getattr(c, "__module__", "")).startswith("anthropic")}


def _status(exc: BaseException) -> int | None:
    status = getattr(exc, "status_code", None)
    return status if isinstance(status, int) and not isinstance(status, bool) else None


def is_transient(exc: BaseException) -> bool:
    """RC-D-053 s57: an Anthropic 429, 5xx (529 included) or connection error / timeout with no response."""
    names = _sdk_names(exc)
    if "APIConnectionError" in names:  # APITimeoutError is a subclass: no response came back
        return True
    if "APIStatusError" in names:
        status = _status(exc)
        return status is not None and (status == 429 or status >= 500)
    return False


def is_timeout(exc: BaseException) -> bool:
    """RC-D-053 s73: an Anthropic request timeout (``APITimeoutError``: no response before the read timeout)."""
    return "APITimeoutError" in _sdk_names(exc)


def is_prompt_too_long(exc: BaseException) -> bool:
    """RC-D-053 s64 / s75: an Anthropic 400 whose message says the request is over the context window
    (either of :data:`CONTEXT_LIMIT_WORDINGS`). Narrow: a 400 from the SDK only, never another status."""
    if "APIStatusError" not in _sdk_names(exc) or _status(exc) != 400:
        return False
    text = f"{exc} {getattr(exc, 'message', '')}".lower()
    return any(wording in text for wording in CONTEXT_LIMIT_WORDINGS)


def billed_hint(exc: BaseException) -> bool | str:
    """``False`` for a status error (the provider answered with an error: not billed); ``"unknown"`` for a
    connection error or timeout (the request may have been processed)."""
    return "unknown" if "APIConnectionError" in _sdk_names(exc) else False


def request_id_of(exc: BaseException) -> str | None:
    rid = getattr(exc, "request_id", None)
    return rid if isinstance(rid, str) and rid else None


def retry_after_s(exc: BaseException) -> float | None:
    """The ``retry-after`` header of a 429 / 529 in seconds (None: absent, unreadable or another status)."""
    if _status(exc) not in _RETRY_AFTER_STATUSES:
        return None
    headers = getattr(getattr(exc, "response", None), "headers", None)
    if headers is None:
        return None
    try:
        raw = headers.get("retry-after")
        value = float(raw) if raw is not None else None
    except (TypeError, ValueError, AttributeError):
        return None
    return value if value is not None and value >= 0 else None


def error_record(exc: BaseException) -> dict[str, Any]:
    """What a journaled failed attempt records about its error (design 1.4)."""
    return {"error": f"{type(exc).__name__}: {exc}", "error_class": type(exc).__name__,
            "status_code": _status(exc), "request_id": request_id_of(exc), "billed": billed_hint(exc)}


@dataclass(frozen=True)
class TransientRetryPolicy:
    """RC-D-053 s57: ``attempts`` tries; after a transient failure of attempt k (< attempts) wait
    ``d = min(cap_s, base_s * 2**(k-1))`` with equal jitter (``d/2 + U(0, d/2)``): nominal 15, 30, 60, 120
    and 240 s. A ``retry-after`` on a 429 / 529 raises that wait to ``min(retry_after, cap_s)``, never lowers
    it. ``sleep`` and ``random`` are injectable (tests never wait)."""

    attempts: int = TRANSIENT_ATTEMPTS
    base_s: float = TRANSIENT_BASE_S
    cap_s: float = TRANSIENT_CAP_S
    sleep: Callable[[float], Any] = field(default=time.sleep, compare=False, repr=False)
    random: Callable[[], float] = field(default=_random.random, compare=False, repr=False)

    def __post_init__(self) -> None:
        if isinstance(self.attempts, bool) or not isinstance(self.attempts, int) or self.attempts < 1:
            raise ValueError(f"attempts must be a positive integer, got {self.attempts!r}")

    def attempts_for(self, exc: BaseException, chars: int | None) -> int:
        """RC-D-053 s73: the attempts this failure allows. s73 says a timeout on a request over
        :data:`BIG_REQUEST_CHARS` characters "is retried at most twice"; read as two retries after the first
        attempt, :data:`BIG_TIMEOUT_ATTEMPTS` = 3 attempts in all (never more than ``attempts``). Every other
        transient class, and a timeout on a smaller request, keeps ``attempts``."""
        if chars is not None and chars > BIG_REQUEST_CHARS and is_timeout(exc):
            return min(self.attempts, BIG_TIMEOUT_ATTEMPTS)
        return self.attempts

    def delay(self, attempt: int, exc: BaseException | None = None) -> float:
        """The wait after the failed attempt ``attempt`` (1-based)."""
        d = min(self.cap_s, self.base_s * 2 ** (attempt - 1))
        wait = d / 2 + self.random() * (d / 2)
        after = retry_after_s(exc) if exc is not None else None
        if after is not None:
            wait = max(wait, min(after, self.cap_s))
        return wait

    def wait(self, attempt: int, exc: BaseException | None = None) -> None:
        self.sleep(self.delay(attempt, exc))

    def record(self) -> dict[str, Any]:
        """The policy as the instrument record carries it (RC-D-053 s66, Q8)."""
        return {"attempts": self.attempts, "base_s": self.base_s, "cap_s": self.cap_s, "jitter": "equal",
                "retry_after_cap_s": self.cap_s, "retry_after_statuses": sorted(_RETRY_AFTER_STATUSES),
                "transient": "anthropic 429, 5xx (529 included), connection error or timeout with no response",
                "stop_after_consecutive_holds": TRANSIENT_HOLD_STOP,
                "big_request_chars": BIG_REQUEST_CHARS, "big_request_timeout_attempts": BIG_TIMEOUT_ATTEMPTS}


__all__ = ["BIG_REQUEST_CHARS", "BIG_TIMEOUT_ATTEMPTS", "CONTEXT_LIMIT_WORDINGS", "PROMPT_TOO_LONG",
           "TRANSIENT_ATTEMPTS", "TRANSIENT_BASE_S", "TRANSIENT_CAP_S", "TRANSIENT_HOLD_STOP",
           "TransientRetryPolicy", "billed_hint", "error_record", "is_prompt_too_long", "is_timeout", "is_transient",
           "request_id_of", "retry_after_s"]
