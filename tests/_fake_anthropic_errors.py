"""Fake Anthropic SDK errors for the RC-D-053 tests (no SDK needed, no network).

The classes carry the SDK's names and ``__module__ = "anthropic._exceptions"`` (the classifier,
``g3o.extract.transient``, reads both), a ``status_code``, a ``request_id`` and ``response.headers``.
``FlakySDK`` is a fake ``messages.create`` that raises a scripted sequence and then answers.
"""
from __future__ import annotations

from types import SimpleNamespace
from typing import Any

_MOD = "anthropic._exceptions"


class APIError(Exception):
    def __init__(self, message: str = "error", *, request_id: str | None = None,
                 headers: dict[str, str] | None = None) -> None:
        super().__init__(message)
        self.message = message
        self.request_id = request_id
        self.response = SimpleNamespace(headers=dict(headers or {}))


class APIStatusError(APIError):
    status_code = 0

    def __init__(self, message: str = "error", *, status_code: int | None = None, **kw: Any) -> None:
        super().__init__(message, **kw)
        if status_code is not None:
            self.status_code = status_code


class BadRequestError(APIStatusError):
    status_code = 400


class AuthenticationError(APIStatusError):
    status_code = 401


class PermissionDeniedError(APIStatusError):
    status_code = 403


class NotFoundError(APIStatusError):
    status_code = 404


class RequestTimeoutStatus(APIStatusError):  # the SDK has no class of its own for a 408 status
    status_code = 408


class ConflictError(APIStatusError):
    status_code = 409


class UnprocessableEntityError(APIStatusError):
    status_code = 422


class RateLimitError(APIStatusError):
    status_code = 429


class InternalServerError(APIStatusError):
    status_code = 500


class OverloadedError(APIStatusError):
    status_code = 529


class APIConnectionError(APIError):
    def __init__(self, message: str = "Connection error.", **kw: Any) -> None:
        super().__init__(message, **kw)
        self.response = None


class APITimeoutError(APIConnectionError):
    def __init__(self, message: str = "Request timed out.", **kw: Any) -> None:
        super().__init__(message, **kw)


for _cls in (APIError, APIStatusError, BadRequestError, AuthenticationError, PermissionDeniedError, NotFoundError,
             RequestTimeoutStatus, ConflictError, UnprocessableEntityError, RateLimitError, InternalServerError,
             OverloadedError, APIConnectionError, APITimeoutError):
    _cls.__module__ = _MOD


def overloaded(n: int = 1) -> OverloadedError:
    return OverloadedError("Overloaded", request_id=f"req_overloaded_{n}")


def too_long() -> BadRequestError:
    return BadRequestError("Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', "
                           "'message': 'prompt is too long: 1052000 tokens > 1000000 maximum'}}",
                           request_id="req_too_long")


class Flaky:
    """Wraps a callable: the calls matching ``when`` raise the scripted errors first (one per call), then
    pass through. ``raised`` counts the errors raised."""

    def __init__(self, inner: Any, errors: list[BaseException], when: Any = None) -> None:
        self.inner, self.errors, self.when = inner, list(errors), when or (lambda *a: True)
        self.raised = 0
        self.passed = 0

    def __call__(self, *args: Any) -> Any:
        if self.errors and self.when(*args):
            self.raised += 1
            raise self.errors.pop(0)
        self.passed += 1
        return self.inner(*args)

    def __getattr__(self, name: str) -> Any:  # keep the wrapped call's attributes (e.g. ``entail_with_usage``)
        return getattr(self.inner, name)


class FlakySDK:
    """A fake ``anthropic.Anthropic``: ``messages.create`` raises ``errors`` in turn, then returns ``answer(params)``."""

    def __init__(self, errors: list[BaseException], answer: Any) -> None:
        self.errors, self.answer, self.calls = list(errors), answer, []
        self.messages = SimpleNamespace(create=self._create)

    def _create(self, **params: Any) -> Any:
        self.calls.append(params)
        if self.errors:
            raise self.errors.pop(0)
        return self.answer(params)
