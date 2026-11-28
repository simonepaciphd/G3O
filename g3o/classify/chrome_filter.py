"""The chrome text sent to models (RC-D-052, PI 2026-11-28, RULINGS-1128 s49-51). Pure; no I/O.

The stored T-014 ``chrome_text`` (page header and footer) is cut, for every model-facing reader
(page coder, layout probe, extractor; CX-53 reads it too, without the appended emails), to:

1. **Windows**: every passage within :data:`CHROME_WINDOW_WORDS` words of an anchor, where the
   anchors are the institution's name (loose match) and contact signals; overlapping or touching
   windows are merged; each kept window is the exact original slice from its first word's start
   to its last word's end; windows are joined by ``"\\n"``.
2. **Backstop**: if the kept text is over :data:`CHROME_BACKSTOP_TOKENS` estimated tokens
   (the DP-007 :class:`~g3o.common.page_chunks.TokenEstimator`), its head is kept, cut at the last
   word boundary at or before the cap (O-7 a), or at a character when there is none (s51 1a).

Words are maximal runs of non-whitespace, except that each character of a script written
without word spaces (:data:`g3o.common.support_check._NO_SPACE`: Thai, Lao, Myanmar, Khmer, Han,
kana; Hangul is spaced) is one word.

Name match (loose, ruling 2 a): casefold, NFKD with combining marks dropped, every
non-alphanumeric character to a space, spaces collapsed. Two variants are searched as
substrings: the whole normalized name, and the name with a trailing ``", <entry of the approved
prefix list>"`` dropped (O-4 a) and then the approved generic prefixes dropped, longest first and
repeatedly; a variant under 3 characters is not searched.

Contact signals: the approved keywords (case-insensitive substrings), ``tel`` / ``fax`` as whole
words, e-mail addresses and phone-like numbers of at least 7 digits.

Reference: the offline test's ``filters.py`` (``window_filter(text, name, "loose", 30)`` then
``head_cap(..., 18000)``), with the fixes the delta lists: the inert parenthetical line dropped,
the trailing-suffix drop (O-4 a), the word-boundary cut (O-7 a, s51 1a).
"""

from __future__ import annotations

import bisect
import math
import re
import unicodedata
from functools import lru_cache

from g3o.common.page_chunks import TokenEstimator
from g3o.common.support_check import _NO_SPACE

#: RC-D-052 (ruling B, 30): words kept on each side of an anchor.
CHROME_WINDOW_WORDS = 30
#: RC-D-052 ruling 1 c: backstop on the filtered chrome, in DP-007 estimated tokens.
CHROME_BACKSTOP_TOKENS = 18_000

#: RC-D-052 items 4 a / O-1 a / O-2 a: the one sentence, the same for the page coder (state field
#: ``chrome_note``) and the extractor (before its ``<chrome>`` block). Signed 2026-11-28 (s51).
CHROME_NOTE = ("chrome_text holds only excerpts of this page's header and footer, the passages around the "
               "institution's name and around contact details (other parts may be left out), followed by any "
               "e-mail addresses linked on the page.")

#: Approved contact words (CHROME-FILTER-LISTS, ruling 8 a), case-insensitive substrings.
CONTACT_KEYWORDS: tuple[str, ...] = (
    "contact", "kontakt", "contacto", "contatti", "contato", "контакт", "联系", "連絡", "연락", "اتصل",
    "संपर्क", "press office", "pressestelle", "ufficio stampa", "prensa", "address", "adresse",
    "dirección", "direccion", "indirizzo", "phone", "telefon", "telefono", "teléfono", "e-mail", "email",
)

#: Approved generic name prefixes (ruling 2 a, 8 a); also the trailing ", <word>" list (O-4 a).
GENERIC_PREFIXES: tuple[str, ...] = (
    "stadt", "gemeinde", "markt", "landkreis", "kreis", "landeshauptstadt", "hansestadt", "bezirk",
    "city of", "town of", "village of", "county of", "borough of", "municipality of", "district of",
    "ministry of", "department of", "office of", "government of", "state of", "province of",
    "the", "ministry for", "ministère de", "ministère des", "ministere de", "ministerio de", "ministério da",
    "ministério de", "ministero della", "ministero dell", "ministero del", "ministero di",
    "commune de", "commune d", "ville de", "ville d", "mairie de", "comune di", "città di", "citta di",
    "provincia di", "regione", "municipio de", "municipalidad de", "ayuntamiento de", "concello de",
    "ajuntament de", "prefeitura municipal de", "prefeitura de", "câmara municipal de", "camara municipal de",
    "gmina", "miasto", "powiat", "obec", "město", "mesto", "kommune", "gemeente", "municipio",
)

#: One class with R-042's word count (SPEC: "CJK and Thai included").
NO_SPACE = _NO_SPACE
_NS = _NO_SPACE.pattern[1:-1]  # the class body, without its brackets
_WORDS = re.compile(f"[{_NS}]|[^\\s{_NS}]+")

EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
PHONE = re.compile(r"(?<![\w])(?:\+|00)?\(?\d[\d\s().\-/]{5,}\d(?![\w])")
PHONE_MIN_DIGITS = 7
SHORT_KW = re.compile(r"(?<![^\W\d_])(tel|fax)(?![^\W\d_])", re.I)
KW_RE = re.compile("|".join(re.escape(k) for k in CONTACT_KEYWORDS), re.I)

_EST = TokenEstimator()


def _strip_marks(s: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c))


def normalize_loose(text: str) -> tuple[str, list[int]]:
    """Loose form (casefold, no diacritics, non-alphanumeric to space, spaces collapsed) and, for each
    character of it, the offset of the original character it came from."""
    out: list[str] = []
    idx: list[int] = []
    for i, ch in enumerate(text):
        for c in _strip_marks(ch).casefold():
            if not c.isalnum():
                c = " "
            if c == " " and out and out[-1] == " ":
                continue
            out.append(c)
            idx.append(i)
    return "".join(out), idx


def _norm(s: str) -> str:
    return normalize_loose(s)[0].strip()


_PREFIXES_LONGEST_FIRST = tuple(_norm(p) for p in sorted(GENERIC_PREFIXES, key=len, reverse=True))
_PREFIX_SET = frozenset(_PREFIXES_LONGEST_FIRST)


def _drop_prefixes(n: str) -> str:
    changed = True
    while changed:
        changed = False
        for pn in _PREFIXES_LONGEST_FIRST:
            if n.startswith(pn + " ") and len(n) > len(pn) + 2:
                n = n[len(pn) + 1:].strip()
                changed = True
    return n


def name_variants(name: str | None) -> tuple[str, ...]:
    """The normalized name variants searched (each at least 3 characters)."""
    if not name:
        return ()
    whole = _norm(name)
    base = name
    head, comma, tail = name.rpartition(",")
    if comma and _norm(tail) in _PREFIX_SET and len(_norm(head)) > 2:  # O-4 a: "X, Stadt" -> "X"
        base = head
    loose = _drop_prefixes(_norm(base))
    return tuple(v for v in dict.fromkeys((whole, loose)) if len(v) >= 3)


def anchor_spans(text: str, name: str | None) -> list[tuple[int, int]]:
    """Character spans of every anchor: the name variants and the contact signals."""
    spans: list[tuple[int, int]] = []
    variants = name_variants(name)
    if variants:
        nt, idx = normalize_loose(text)
        for v in variants:
            i = nt.find(v)
            while i != -1:
                spans.append((idx[i], idx[i + len(v) - 1] + 1))
                i = nt.find(v, i + 1)
    spans += [m.span() for m in EMAIL.finditer(text)]
    spans += [m.span() for m in PHONE.finditer(text) if sum(c.isdigit() for c in m.group()) >= PHONE_MIN_DIGITS]
    spans += [m.span() for m in KW_RE.finditer(text)]
    spans += [m.span() for m in SHORT_KW.finditer(text)]
    return spans


def window_filter(text: str, name: str | None, words: int = CHROME_WINDOW_WORDS) -> str:
    """The kept windows joined by ``"\\n"``; ``""`` when the text has no word or no anchor."""
    if not text:
        return ""
    spans = [m.span() for m in _WORDS.finditer(text)]
    if not spans:
        return ""
    starts = [s for s, _ in spans]
    keep = []
    for a, b in anchor_spans(text, name):
        i = max(0, bisect.bisect_right(starts, a) - 1)
        j = max(0, bisect.bisect_right(starts, max(a, b - 1)) - 1)
        keep.append((max(0, i - words), min(len(spans) - 1, j + words)))
    if not keep:
        return ""
    keep.sort()
    merged = [list(keep[0])]
    for i, j in keep[1:]:
        if i <= merged[-1][1] + 1:
            merged[-1][1] = max(merged[-1][1], j)
        else:
            merged.append([i, j])
    return "\n".join(text[spans[i][0]:spans[j][1]] for i, j in merged)


def _boundary(text: str, p: int) -> bool:
    """Is position ``p`` (0 < p < len) between two words (step 2's words)?"""
    left, right = text[p - 1], text[p]
    return left.isspace() or right.isspace() or bool(_NO_SPACE.match(left) or _NO_SPACE.match(right))


def backstop_cut(text: str, limit: int = CHROME_BACKSTOP_TOKENS) -> str:
    """The head of ``text`` within ``limit`` estimated tokens, cut at the last word boundary at or before
    the cap (no split word or address; trailing whitespace dropped), or at a character when the head has
    no word boundary (RULINGS-1128 s51 1a)."""
    if _EST.tokens(text) <= limit:
        return text
    acc = 0.0
    k = len(text)
    for i, ch in enumerate(text):  # the longest head whose estimate is <= limit (additive estimator)
        acc += _EST.raw(ch)
        if math.ceil(acc - 1e-9) > limit:
            k = i
            break
    for p in range(k, 0, -1):
        if _boundary(text, p):
            head = text[:p].rstrip()
            if head:
                return head
            break
    return text[:k]


@lru_cache(maxsize=32)
def filter_chrome(text: str | None, name: str | None) -> str | None:
    """The chrome sent to models, without the emails: windows, then the backstop. ``None`` stays ``None``
    (not measured); ``""`` means no passage was kept."""
    if text is None:
        return None
    return backstop_cut(window_filter(text, name))


__all__ = [
    "CHROME_BACKSTOP_TOKENS", "CHROME_NOTE", "CHROME_WINDOW_WORDS", "CONTACT_KEYWORDS", "GENERIC_PREFIXES",
    "NO_SPACE", "anchor_spans", "backstop_cut", "filter_chrome", "name_variants", "normalize_loose",
    "window_filter",
]
