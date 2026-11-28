"""Source-level field coder (T-015; RC-D-002 H Q3, N25, O2; RC-D-023 B-Q3 a).

One producer per source-level item of the signed codebook (r18, sha256
``64a8a2d8…e7dc5``, signed only when ``planning/t010/signoff-record.md`` holds it): every item whose ``level`` includes ``source``. Values,
codes, missing tokens, support statuses and the date-origin map are read from
the codebook through :mod:`g3o.codebook`; nothing here restates an enum the
loader provides. Where a signed slot states its codes only inside rule text
(``source_on_official_domain``, ``page_review_state``), the backticked codes of
that slot are read verbatim.

Producers and their signed rules:

- ``core.source_type`` (X21; r2#25, r2#30). Rule 0: official pages are typed
  from the web domain and archive copies from the address, and "pages typed
  that way are not asked"; such a page stores ``not_asked`` (R-045, set by rule
  ``source_type_auto:<basis>``). Every other page is asked the residual
  classifier question (:func:`code_source_type`): the signed question, as
  generated from the codebook, in the approved pass-1 page state (W-01 / W-02,
  T-011 page set), combined across parts by the item's ``first_section`` rule
  (T-021 machinery, :func:`g3o.classify.jev_page_code.code_page`).
- ``core.source_credibility`` (X22; RC-D-025 C5, C6 a): rules/0 "fixed map
  from ``source_type`` plus ``low`` when ``source_publication_date`` = unknown
  or not_documented"; rules/1 and the structured
  ``items/core.source_credibility/credibility_map`` hold the cells, including
  the automatic keys ``official_domain`` / ``archive_address`` and the missing
  keys (``not_documented``, ``unknown`` -> ``low``, PI "5f low"). Read by
  :func:`signed_credibility_map`; no copy of the cells lives here.
- ``core.confidence`` at source level (X23, r2#27; RC-D-025 A1, C7 a):
  :func:`source_confidence_rule`, ``items/core.confidence/rules/1``.
  Aggregation of an ``unknown`` source (C8 b, ``items/core.confidence/rules/2``)
  belongs to consolidation (T-026); :func:`aggregation_value` gives T-026 the
  value to use.
- ``core.source_publication_date`` (X26, r2#31) and ``core.date_upper_bound``:
  metadata first, then the quote step's date checked by T-024 (R-042), with
  the date origin and its provenance from ``vocabularies.provenance.date_origin_map``.
  The metadata/URL candidates come from :mod:`g3o.common.date_signals` (P15 A1,
  PI 2026-11-11 A1.1 a, A1.2 a signed tag order, A1.3 a not-measured pages).
- ``core.source_snippet`` (X25, r2#35): the page verdict's supporting quote,
  verbatim, checked by T-024. Stored whole (R-043, RC-D-017 "2 whole"; RC-D-025 P14);
  :func:`g3o.common.support_check.display_cap` gives the displayed prefix.
- ``core.source_url`` / ``core.source_title`` / ``core.source_access_date`` (X28).
- ``core.source_on_official_domain`` (X37): URL host vs the master
  official-site overlay, hosts compared with :func:`g3o.common.urlnorm.site_host`,
  exact host equality (RC-D-025 P13). In the v2.7 per-page stage the map is
  the official sites the run itself found (PI ruling 70 b,
  :mod:`g3o.run.presweep.official_site_v27`), compared by
  :func:`official_from_hosts`.
- ``core.page_review_state`` (X39): the caller's fetch/follow state, checked
  against the signed codes.
- ``core.source_language`` (X27): pinned lingua on the stored main text,
  :mod:`g3o.common.language_id` (PI rulings A3.1 a, A3.2 a, 2 b, 2026-11-11).
- ``core.syndication_group`` (X38): the group id of the page's within-institution
  near-duplicate component (:func:`syndication_group_for` over a
  :func:`g3o.common.syndication.group_pages` grouping; PI A4.1 a, A4.2 a,
  2026-11-11), or an upstream group id (:func:`syndication_group`).
- ``core.discovery_path`` (X18): ``searched`` / ``followed_hop_<n>`` /
  ``backfill_followed`` from the follow provenance (PI ruling 61 a,
  2026-11-13); a followed page with no hop from T-025 refuses.
- ``core.text_source`` (R-059): ``stored`` / ``live_refetch`` / ``new_run``
  (PI ruling 62 a, 2026-11-13). The
  archive-address test of ``core.source_type`` rules/0 uses the versioned host
  list of :mod:`g3o.common.archive_hosts` (PI ruling A2.1 a, 2026-11-11):
  :func:`source_archive_address`.

Source confidence: the signed r14 rule ``items/core.confidence/rules/1``
(RC-D-025 A1, from the PI rule of 2026-11-07, widened by C7 a), plus the
PI-approved procedural points P10-P12 (2026-11-10 "approve all"). The whole
rule lives in :func:`source_confidence_rule`. Activity-level aggregation is
consolidation's (T-026, ``g3o/common/consolidate_v27.py``) and is not
repeated here; C8 b is exposed to it only as :func:`aggregation_value`.

Missing inputs raise :class:`MissingUpstreamError` naming the producer; open
codebook questions raise :class:`UnruledError`. No value is ever filled from a
fixture default or a guess.
"""

from __future__ import annotations

import json
import re
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
from functools import lru_cache
from typing import Any

from g3o.codebook.loader import Codebook, load_codebook
from g3o.common import date_signals, language_id
from g3o.common.archive_hosts import is_archive_address
from g3o.common.support_check import (
    PAGE_VERDICT,
    SET_BY_RULE,
    CodeEvidence,
    Entailment,
    PageSources,
    SupportResult,
    check_code,
)
from g3o.common.support_check import (
    SIGNED_CODEBOOK_SHA256 as SUPPORT_CHECK_CODEBOOK_SHA256,
)
from g3o.common.urlnorm import site_host

#: Codebook r18 (setting F bars per checked item; the page-verdict roll-up; RC-D-048, RC-D-049), signed when planning/t010/signoff-record.md holds this sha256 (A-001).
SIGNED_CODEBOOK_SHA256 = "64a8a2d808a3eb6c4583d7c65d1a9068e557785fdb17ed11e7ffd99e4ebe7dc5"
if SIGNED_CODEBOOK_SHA256 != SUPPORT_CHECK_CODEBOOK_SHA256:  # pragma: no cover - pin drift guard
    raise ImportError("source_fields and support_check pin different codebook releases")

CODER_VERSION = "g3o.common.source_fields.v2"
#: The residual source_type request is not part of a T-011 set (EXCLUDED there); its
#: own version names the composition: signed codebook question + approved page state.
RESIDUAL_SET_VERSION = "g3o.common.source_fields.source_type_residual.v1"
#: PI ruling 95 a (building 83 b): the residual set is the instrument's SECOND accepted question-set version,
#: for ``source_type`` records only. The instrument binds it by this ``question_hashes`` key, whose value is
#: :func:`residual_set_sha256` (the set's canonical JSON, its version included); see
#: :meth:`g3o.common.jev_record.CoderRecord.storage_projection`.
RESIDUAL_QUESTION_HASH_KEY = "source_type_residual"

CONFIDENCE_DECISION = (
    "codebook r14 items/core.confidence/rules/1 (RC-D-025 A1, C7 a; PI-signed 2026-11-10); "
    "procedural RC-D-025 P10-P12 (PI 2026-11-10 'approve all')"
)
#: The role of the C8 b slot in items/core.confidence/rules (r14).
AGGREGATION_ROLE = "aggregation of unknown"

SOURCE_TYPE = "core.source_type"
CREDIBILITY = "core.source_credibility"
CONFIDENCE = "core.confidence"
DATE = "core.source_publication_date"
UPPER_BOUND = "core.date_upper_bound"
SNIPPET = "core.source_snippet"
URL = "core.source_url"
TITLE = "core.source_title"
ACCESS_DATE = "core.source_access_date"
LANGUAGE = "core.source_language"
OFFICIAL = "core.source_on_official_domain"
SYNDICATION = "core.syndication_group"
REVIEW_STATE = "core.page_review_state"
DISCOVERY = "core.discovery_path"
TEXT_SOURCE = "core.text_source"

AUTO_OFFICIAL = "official_domain"
AUTO_ARCHIVE = "archive_address"
AUTO_RULE = "source_type_auto:"
READABILITY_RULE = "readability_failure:"

#: Explicit not-scored state of source confidence (confidence.missing). Never stored as a grade.
UNFINISHED = "unfinished"

#: v2.5 contract §X26 forms (YYYY-MM-DD / YYYY-MM / YYYY), the stored date grammar.
_DATE_RE = re.compile(r"^[0-9]{4}(-(0[1-9]|1[0-2])(-(0[1-9]|[12][0-9]|3[01]))?)?$")
_ISO_DAY = re.compile(r"^[0-9]{4}-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])$")
_BACKTICK = re.compile(r"`([A-Za-z_]+)`")


class MissingUpstreamError(ValueError):
    """An input whose producer is absent; never replaced by a default.

    Same shape as ``g3o.persist.stage6_adapters.MissingUpstreamError`` (T-028).
    """

    def __init__(self, producer: str, missing: Sequence[str] = ()) -> None:
        self.producer = producer
        self.missing = tuple(missing)
        detail = f": {', '.join(self.missing)}" if self.missing else ""
        super().__init__(f"missing upstream input from {producer}{detail}")


class UnruledError(ValueError):
    """The signed codebook (or the PI confidence decision) leaves this case open.

    Stop the field and report the question to the plan integrator; do not guess.
    """

    def __init__(self, item_id: str, question: str) -> None:
        self.item_id = item_id
        self.question = question
        super().__init__(f"{item_id}: unruled: {question}")


class UnfinishedConfidenceError(ValueError):
    """A source's confidence is ``unfinished`` (pending checks) and cannot be scored."""

    def __init__(self, source_ids: Sequence[str]) -> None:
        self.source_ids = tuple(source_ids)
        super().__init__(f"source confidence unfinished (pending checks): {', '.join(self.source_ids)}")


# ---------------------------------------------------------------------------
# Codebook vocabulary
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class SourceVocab:
    """What this module reads from the signed codebook."""

    codebook_sha256: str
    source_items: tuple[str, ...]  # every item with level `source`
    items: Mapping[str, Mapping[str, Any]]
    missing: frozenset[str]  # vocabularies.missing
    not_required_values: frozenset[str]  # status_by_answer -> not_required
    rule_values: frozenset[str]  # status_by_answer -> set_by_rule
    negative_verdicts: frozenset[str]
    downgrades: frozenset[str]  # the three downgraded_* support statuses
    support_statuses: frozenset[str]
    source_type_codes: tuple[str, ...]
    source_type_labels: Mapping[str, str]  # entailment_label per code (signed)
    credibility_values: tuple[str, ...]
    date_origin_map: Mapping[str, str]  # date origin -> provenance value
    official_values: tuple[str, ...]
    review_states: tuple[str, ...]
    aggregation_rule: tuple[str, str]  # (path, text) of the C8 b slot of core.confidence
    aggregation_map: Mapping[str, str]  # C8 b: source value -> value it counts as in aggregation

    def missing_tokens(self, item_id: str) -> tuple[str, ...]:
        return tuple(self.items[item_id].get("missing_tokens") or ())

    def coder(self, item_id: str) -> str:
        return str(self.items[item_id]["coder"])


def _rule_codes(cb: Codebook, item_id: str, index: int = 0) -> tuple[str, ...]:
    text = cb.rule_texts(item_id)[index].text
    return tuple(dict.fromkeys(_BACKTICK.findall(text)))


def _aggregation_rule(cb: Codebook) -> tuple[tuple[str, str], dict[str, str]]:
    """The C8 b slot of ``core.confidence`` (role ``aggregation of unknown``) and its codes.

    The text names two codes, "a source whose confidence is `unknown` counts as
    `low`", read in order as (counted-from, counted-as).
    """
    rules = cb.items[CONFIDENCE].get("rules") or []
    slots = [n for n, r in enumerate(rules) if isinstance(r, Mapping) and r.get("role") == AGGREGATION_ROLE]
    if len(slots) != 1:
        raise ValueError(f"codebook has {len(slots)} core.confidence rules with role {AGGREGATION_ROLE!r}")
    path = f"items/{CONFIDENCE}/rules/{slots[0]}"
    text = next(r.text for r in cb.rule_texts(CONFIDENCE) if r.path == path)
    codes = tuple(dict.fromkeys(_BACKTICK.findall(text)))
    if len(codes) != 2:
        raise ValueError(f"{path}: expected two backticked codes, found {codes}")
    return (path, text), {codes[0]: codes[1]}


def vocab_from_codebook(cb: Codebook) -> SourceVocab:
    if cb.sha256 != SIGNED_CODEBOOK_SHA256:
        raise ValueError(f"codebook sha256 {cb.sha256} is not the signed r17 release")
    agg_rule, agg_map = _aggregation_rule(cb)
    items = cb.build_items()
    status = cb.vocabularies["support_status"]
    by_answer = {k: v for k, v in status["status_by_answer"].items() if re.fullmatch(r"[A-Za-z_]+", k)}
    statuses = frozenset(cb.vocab_values("support_status"))
    st_values = cb.value_list(SOURCE_TYPE) or []
    cred_map = (items[CREDIBILITY].get("translation_v25") or {}).get("map") or {}
    origin_map = cb.vocabularies["provenance"]["date_origin_map"]["map"]
    return SourceVocab(
        codebook_sha256=cb.sha256,
        source_items=tuple(k for k, v in items.items() if "source" in (v.get("level") or ())),
        items=items,
        missing=frozenset(cb.vocab_values("missing")),
        not_required_values=frozenset(k for k, v in by_answer.items() if v == "not_required"),
        rule_values=frozenset(k for k, v in by_answer.items() if v == SET_BY_RULE),
        negative_verdicts=frozenset(status["negative_page_verdicts"]["values"]),
        downgrades=frozenset(s for s in statuses if s.startswith("downgraded_")),
        support_statuses=statuses,
        source_type_codes=tuple(cb.codes(SOURCE_TYPE) or ()),
        source_type_labels={str(v["code"]): v["entailment_label"]["text"] for v in st_values},
        # The signed v2.5 translation map of the item lists its values (high, medium, low).
        credibility_values=tuple(str(k) for k in cred_map),
        date_origin_map={str(k): str(v) for k, v in origin_map.items()},
        official_values=_rule_codes(cb, OFFICIAL),
        review_states=_rule_codes(cb, REVIEW_STATE),
        aggregation_rule=agg_rule,
        aggregation_map=agg_map,
    )


@lru_cache(maxsize=1)
def default_vocab() -> SourceVocab:
    return vocab_from_codebook(load_codebook())


# ---------------------------------------------------------------------------
# Output record
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class FieldValue:
    """One coded source-level value with its coder and basis (PLAN T-015 output contract)."""

    item_id: str
    value: str
    coder: str  # the codebook coder of the item
    basis: str  # the rule / input that fixed the value
    rule_name: str | None = None  # set when a rule fixed the value (support status set_by_rule)
    provenance: str | None = None  # vocabularies.provenance value, where the item records one
    date_origin: str | None = None  # date items only (date_origin_map key)
    support: SupportResult | None = None  # the T-024 record, for quote-step items
    detail: Mapping[str, Any] = field(default_factory=dict)


def _fv(item_id: str, value: str, basis: str, v: SourceVocab, **kw: Any) -> FieldValue:
    return FieldValue(item_id, value, v.coder(item_id), basis, **kw)


# ---------------------------------------------------------------------------
# X28: url, title, access date
# ---------------------------------------------------------------------------


def source_url(input_url: str | None, *, vocab: SourceVocab | None = None) -> FieldValue:
    """The supplied page's URL, verbatim from the input; never altered."""
    v = vocab or default_vocab()
    if input_url is None or not input_url.strip():
        raise MissingUpstreamError("scraper page input (supplied URL)", [URL])
    return _fv(URL, input_url, "items/core.source_url/rules/0: verbatim input URL", v)


def source_title(rendered_title: str | None, first_heading: str | None, *,
                 vocab: SourceVocab | None = None) -> FieldValue:
    """RenderedPage.title, else the first heading; never from a model.

    Both absent (measured and empty): ``not_documented`` (R-045, the page is silent).
    """
    v = vocab or default_vocab()
    if rendered_title is not None and rendered_title.strip():
        return _fv(TITLE, rendered_title, "RenderedPage.title", v)
    if first_heading is not None and first_heading.strip():
        return _fv(TITLE, first_heading, "first heading (title empty)", v)
    return _fv(TITLE, "not_documented", "no title and no heading on the page", v)


def source_access_date(scrape_date: str | None, *, vocab: SourceVocab | None = None) -> FieldValue:
    """The scrape date from the input metadata (ISO ``YYYY-MM-DD``)."""
    v = vocab or default_vocab()
    if scrape_date is None:
        raise MissingUpstreamError("scraper page metadata (scrape date)", [ACCESS_DATE])
    if not _ISO_DAY.fullmatch(scrape_date):
        raise ValueError(f"scrape date {scrape_date!r} is not an ISO day")
    return _fv(ACCESS_DATE, scrape_date, "input metadata scrape date", v,
               provenance=v.date_origin_map["access_date"], date_origin="access_date")


# ---------------------------------------------------------------------------
# X37: official domain; X39: review state
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class OfficialSiteOverlay:
    """The master official-site overlay (``g3o.report.site_overlay`` CSV): uid -> official site URL."""

    version: str  # recorded in the run setup (X36)
    sites: Mapping[str, str]

    def hosts(self) -> dict[str, str]:
        out: dict[str, str] = {}
        for uid, url in self.sites.items():
            host = site_host(url)
            if host is None:
                raise ValueError(f"overlay site for {uid!r} has no host: {url!r}")
            out[uid] = host
        return out


def source_on_official_domain(url: str, institution_uid: str, overlay: OfficialSiteOverlay | None, *,
                              vocab: SourceVocab | None = None) -> FieldValue:
    """``own_official`` / ``other_official`` / ``not_official`` from URL host vs the overlay.

    Hosts are compared with :func:`site_host` (lowercase, ``www.`` dropped, port
    kept), exact equality, no subdomain or suffix matching (RC-D-025 P13). When
    the overlay holds no site for this institution and the host matches no
    other institution, own vs not cannot be told: ``unknown`` (P13). A host that
    matches another institution's site is ``other_official`` even when this
    institution is not in the overlay (behaviour kept from v1; see the T-015
    report, open question on P13).
    """
    if overlay is None:
        raise MissingUpstreamError("master official-site overlay", [OFFICIAL])
    return official_from_hosts(url, institution_uid, overlay.hosts(), f"overlay {overlay.version}", vocab=vocab)


def official_from_hosts(url: str, institution_key: str, hosts: Mapping[str, str], label: str, *,
                        vocab: SourceVocab | None = None) -> FieldValue:
    """X37 against an official-site host map (institution key -> :func:`site_host` of its site).

    The comparison of :func:`source_on_official_domain` (RC-D-025 P13, RC-D-026
    9 a), for any map of official sites: own host -> ``own_official``; another
    institution's host -> ``other_official``; institution not in the map ->
    ``unknown``; otherwise ``not_official``. ``label`` names the map in the basis.
    """
    v = vocab or default_vocab()
    own, other, not_official = v.official_values
    host = site_host(url)
    if host is None:
        raise ValueError(f"source URL has no host: {url!r}")
    basis = f"{label}; host {host}"
    if hosts.get(institution_key) == host:
        return _fv(OFFICIAL, own, basis, v, provenance="from_metadata")
    if any(key != institution_key and h == host for key, h in hosts.items()):
        return _fv(OFFICIAL, other, basis, v, provenance="from_metadata")
    if institution_key not in hosts:
        return _fv(OFFICIAL, "unknown", basis + "; institution has no site in the map (P13)", v)
    return _fv(OFFICIAL, not_official, basis, v, provenance="from_metadata")


def page_review_state(state: str | None, *, vocab: SourceVocab | None = None) -> FieldValue:
    """The page's review state, as the fetch/follow stage recorded it (signed codes only)."""
    v = vocab or default_vocab()
    if state is None:
        raise MissingUpstreamError("T-025/T-030 fetch and follow outcome", [REVIEW_STATE])
    if state not in v.review_states:
        raise ValueError(f"page review state {state!r} is not a signed code {v.review_states}")
    return _fv(REVIEW_STATE, state, "fetch/follow outcome", v)


# ---------------------------------------------------------------------------
# Items with no producer or no signed parameter
# ---------------------------------------------------------------------------


def source_language(main_text: str | None, *, vocab: SourceVocab | None = None) -> FieldValue:
    """X27 from the stored **main** text (``RenderedPage.text``; chrome is never passed here).

    ``items/core.source_language/rules/0`` with PI rulings A3.1 a / A3.2 a / 2 b
    (2026-11-11): pinned lingua on the main text; the leading language's share
    of characters > 0.5 gives its tag, else ``mul``; under
    :data:`g3o.common.language_id.MIN_MAIN_TEXT_CHARS`, or with no language
    identified, ``unknown``. See :mod:`g3o.common.language_id`.
    """
    v = vocab or default_vocab()
    if main_text is None:
        raise MissingUpstreamError("stored main text (RenderedPage.text)", [LANGUAGE])
    res = language_id.identify(main_text)
    if res.tag == language_id.UNKNOWN and res.tag not in v.missing_tokens(LANGUAGE):
        raise ValueError(f"{res.tag!r} is not a signed missing token of {LANGUAGE}")
    basis = (f"items/core.source_language/rules/0: {language_id.LANGUAGE_ID_VERSION} "
             f"({language_id.LIBRARY}=={language_id.PINNED_LINGUA}); {res.reason}")
    detail = {"reason": res.reason, "text_chars": res.text_chars,
              "shares": [[t, sh] for t, sh in res.shares],
              "language_id_version": language_id.LANGUAGE_ID_VERSION}
    return _fv(LANGUAGE, res.tag, basis, v, detail=detail)


def source_language_of_page(page: Any, *, vocab: SourceVocab | None = None) -> FieldValue:
    """:func:`source_language` of a page record's ``text`` (``RenderedPage`` / ``PageInput``).

    Reads ``page.text`` only; ``page.chrome_text`` is never read (A3.2 a: main text).
    """
    return source_language(page.text, vocab=vocab)


def syndication_group(group_id: str | None, *, vocab: SourceVocab | None = None) -> FieldValue:
    """X38 from an upstream group id (e.g. one :func:`syndication_group_for` already produced)."""
    v = vocab or default_vocab()
    if group_id is None or not group_id.strip():
        raise MissingUpstreamError(
            "near-duplicate grouping (items/core.syndication_group/rules/0; "
            "g3o.common.syndication.group_pages over the institution's pages)", [SYNDICATION])
    return _fv(SYNDICATION, group_id, "upstream near-duplicate group", v)


def syndication_group_for(grouping: Any, page_key: str, *, vocab: SourceVocab | None = None) -> FieldValue:
    """X38 for one page from its institution's :class:`g3o.common.syndication.SyndicationGrouping`.

    PI A4.1 a / A4.2 a (2026-11-11): 5-word shingles, Jaccard >= 0.8, connected
    components within one institution. The grouping's parameters ride in ``detail``.
    """
    v = vocab or default_vocab()
    if grouping is None:
        raise MissingUpstreamError("near-duplicate grouping of the institution's pages "
                                   "(g3o.common.syndication.group_pages)", [SYNDICATION])
    try:
        gid = grouping.group_of(page_key)
    except KeyError as exc:
        raise MissingUpstreamError(f"near-duplicate grouping has no page {page_key!r}",
                                   [SYNDICATION]) from exc
    return _fv(SYNDICATION, gid, f"near-duplicate group ({grouping.version})", v,
               detail=grouping.detail(page_key))


#: PI ruling 61 a (2026-11-13): the ``core.discovery_path`` codes (rules/0 "searched / followed hop n /
#: back-fill followed"); the hop code is open-ended, ``followed_hop_<n>`` with n >= 1.
DISCOVERY_SEARCHED = "searched"
DISCOVERY_FOLLOWED_HOP = "followed_hop_"
DISCOVERY_BACKFILL_FOLLOWED = "backfill_followed"
#: PI ruling 62 a (2026-11-13): the ``core.text_source`` codes (rules/0 "stored / live re-fetch / new run").
TEXT_SOURCE_CODES = ("stored", "live_refetch", "new_run")
TEXT_SOURCE_NEW_RUN = "new_run"


def discovery_path(*, followed: bool | None, hop: int | None = None, backfill: bool = False,
                   vocab: SourceVocab | None = None) -> FieldValue:
    """X18 from the page's follow provenance (PI ruling 61 a, 2026-11-13).

    A page that was not followed (searched): ``searched``. A followed page:
    ``followed_hop_<n>`` with its hop ``n`` (>= 1) from T-025, or
    ``backfill_followed`` when it was followed in a back-fill run. ``followed``
    None (no follow provenance) and a followed new-run page with no hop are
    refused; a back-fill page that was not followed has no signed code.
    """
    v = vocab or default_vocab()
    if followed is None:
        raise MissingUpstreamError("T-025 follow provenance (followed / attempted page)", [DISCOVERY])
    basis = "items/core.discovery_path/rules/0; PI ruling 61 a"
    if not followed:
        if backfill:
            raise UnruledError(DISCOVERY, "a back-fill page that was not followed: ruling 61 a names "
                                          "'backfill_followed' only")
        return _fv(DISCOVERY, DISCOVERY_SEARCHED, basis + ": not followed", v)
    if backfill:
        return _fv(DISCOVERY, DISCOVERY_BACKFILL_FOLLOWED, basis + ": followed in a back-fill run", v)
    if hop is None:
        raise MissingUpstreamError("T-025 follow provenance (hop of a followed page)", [DISCOVERY])
    if type(hop) is not int or hop < 1:
        raise ValueError(f"follow hop {hop!r} is not an integer >= 1")
    return _fv(DISCOVERY, f"{DISCOVERY_FOLLOWED_HOP}{hop}", basis + f": followed, hop {hop}", v)


def text_source(kind: str | None, *, vocab: SourceVocab | None = None) -> FieldValue:
    """R-059 per-row text source (PI ruling 62 a, 2026-11-13): ``stored`` / ``live_refetch`` / ``new_run``.

    ``kind`` is the run path that obtained the page text; a new run's rows are ``new_run``.
    """
    v = vocab or default_vocab()
    if kind is None:
        raise MissingUpstreamError("run path that obtained the page text (R-059)", [TEXT_SOURCE])
    if kind not in TEXT_SOURCE_CODES:
        raise ValueError(f"text source {kind!r} is not a ruling 62 a code {TEXT_SOURCE_CODES}")
    return _fv(TEXT_SOURCE, kind, "items/core.text_source/rules/0; PI ruling 62 a", v)


# ---------------------------------------------------------------------------
# X21: source_type (automatic typing, then the residual classifier question)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class SourceTyping:
    """``source_type`` and how it was decided.

    ``typed_by``: ``official_domain`` / ``archive_address`` (typed automatically,
    value ``not_asked``), ``classifier`` (residual question) or ``readability``
    (page not sent; ``not_asked``).
    """

    field: FieldValue
    typed_by: str
    outcome: Any = None  # jev_page_code.ItemOutcome for the classifier path
    records: tuple[Any, ...] = ()  # CoderRecords (asked and superseded)
    result: Any = None  # the full jev_page_code.PageCodeResult


def source_archive_address(url: str) -> bool:
    """Rule 0's archive-address test for a page URL (PI ruling A2.1 a, 2026-11-11).

    Exact host match against :data:`g3o.common.archive_hosts.ARCHIVE_HOSTS`
    (version :data:`~g3o.common.archive_hosts.ARCHIVE_HOST_LIST_VERSION`,
    recorded in the run's instrument). A URL with no host raises ``ValueError``.
    The result is the ``archive_address`` argument of :func:`route_source_type`.
    """
    return is_archive_address(url)


def route_source_type(official: FieldValue, archive_address: bool | None) -> str | None:
    """The automatic type (``official_domain`` / ``archive_address``) or None (ask the question).

    Rule 0 (items/core.source_type/rules/0): official from the web domain (X37
    ``own_official`` or ``other_official``), archive from the address. The
    caller supplies the archive-address test result, from the page URL with
    :func:`source_archive_address`; an absent result (None) still refuses.
    """
    if official.item_id != OFFICIAL:
        raise ValueError("route_source_type needs the core.source_on_official_domain value")
    if archive_address is None:
        raise MissingUpstreamError("archive-address test result (source_archive_address of the page URL)",
                                   [SOURCE_TYPE])
    own, other, _ = default_vocab().official_values
    if official.value in (own, other):
        return AUTO_OFFICIAL
    if archive_address:
        return AUTO_ARCHIVE
    return None


def auto_source_type(basis: str, *, vocab: SourceVocab | None = None) -> SourceTyping:
    """A page typed automatically is not asked: ``not_asked``, set by rule (R-045, rule 0)."""
    v = vocab or default_vocab()
    if basis not in (AUTO_OFFICIAL, AUTO_ARCHIVE):
        raise ValueError(f"unknown automatic source type basis {basis!r}")
    return SourceTyping(_fv(SOURCE_TYPE, "not_asked", "items/core.source_type/rules/0", v,
                            rule_name=AUTO_RULE + basis), typed_by=basis)


@lru_cache(maxsize=1)
def residual_question_set() -> dict[str, Any]:
    """The approved page state (T-011 page set) with the signed generated source_type question."""
    from g3o.classify.questions.v27 import load_set
    from g3o.codebook.generators import gen_jev_questions

    cb = load_codebook()
    if cb.sha256 != SIGNED_CODEBOOK_SHA256:
        raise ValueError("codebook is not the signed release")
    page = load_set("page")
    if page["codebook_sha256"] != cb.sha256:
        raise ValueError("page question set and codebook differ")
    gen = json.loads(gen_jev_questions(cb).content)
    question = next(q for q in gen["questions"] if q["item_id"] == SOURCE_TYPE)
    return {**page, "question_set": "source_type_residual", "question_set_version": RESIDUAL_SET_VERSION,
            "questions": [question], "excluded": []}


def residual_set_sha256() -> str:
    """SHA256 of the residual question set's canonical JSON (instrument ``question_hashes``
    :data:`RESIDUAL_QUESTION_HASH_KEY`, PI ruling 95 a); the same encoding as the T-011 set hashes."""
    from g3o.common.instrument import canonical_json, sha256_text

    return sha256_text(canonical_json(residual_question_set()))


def readability_source_type(page: Any, *, vocab: SourceVocab | None = None) -> SourceTyping | None:
    """A residual page that fails the R-015 readability check is not sent: ``not_asked``, set by rule
    ``readability_failure:<reason>`` (as T-021). None: the page is readable (the question is asked)."""
    from g3o.scrape.readability import readability_failure

    v = vocab or default_vocab()
    reason = readability_failure(page.text)
    if reason is None:
        return None
    rule = READABILITY_RULE + reason
    return SourceTyping(_fv(SOURCE_TYPE, "not_asked", "R-015 readability failure", v, rule_name=rule),
                        typed_by="readability")


# ---------------------------------------------------------------------------
# vendor_claim_only (PI A8.9 a, ruling 88 a): one rule for the per-page and the Stage 6 producers
# ---------------------------------------------------------------------------

VENDOR_CLAIM_ONLY = "core.vendor_claim_only"
VENDOR = "vendor"


def vendor_claim_type(source_type: Any, rule_name: str | None) -> str | None:
    """The type ``vendor_claim_only`` reads for one source (PI A8.9 a, ruling 88 a).

    A signed ``source_type`` code is returned as is. A page typed automatically by
    ``items/core.source_type/rules/0`` is stored ``not_asked`` with ``set_by_rule``
    rule ``source_type_auto:<basis>``: it has a type and is not ``vendor`` (ruling
    88 a), and its basis (``official_domain`` / ``archive_address``) is returned.
    None: the type is missing (A8.9 a: any other missing token, and ``not_asked``
    set by ``readability_failure:<reason>``). ``rule_name`` is the stored rule
    name of a ``not_asked`` value (read, never re-derived); its absence raises
    :class:`MissingUpstreamError`. A value outside the signed form, or another
    rule name, raises ``ValueError``.
    """
    if source_type in (default_codebook().codes(SOURCE_TYPE) or ()):
        return str(source_type)
    missing = default_codebook().items[SOURCE_TYPE].get("missing_tokens") or ()
    if not isinstance(source_type, str) or source_type not in missing:
        raise ValueError(f"{SOURCE_TYPE} {source_type!r} is not a signed code or missing token")
    if source_type != "not_asked":
        return None
    if rule_name is None:
        raise MissingUpstreamError(f"set_by_rule rule name of the stored not_asked {SOURCE_TYPE}", [SOURCE_TYPE])
    if rule_name.startswith(AUTO_RULE) and rule_name[len(AUTO_RULE):] in (AUTO_OFFICIAL, AUTO_ARCHIVE):
        return rule_name[len(AUTO_RULE):]
    if rule_name.startswith(READABILITY_RULE) and rule_name[len(READABILITY_RULE):].strip():
        return None
    raise ValueError(f"not_asked {SOURCE_TYPE} set by rule {rule_name!r}: not a rules/0 or R-015 rule name")


def vendor_claim_only_value(types: Sequence[str | None]) -> str:
    """PI A8.9 a over the supporting sources' types (:func:`vendor_claim_type`): ``yes`` only if every
    one is ``vendor``; any missing type (None) gives ``unknown``; otherwise ``no``."""
    if not types:
        raise ValueError(f"{VENDOR_CLAIM_ONLY} needs at least one supporting source")
    if any(t is None for t in types):
        return "unknown"
    yes, no = "yes", "no"
    if not {yes, no} <= set(default_codebook().codes(VENDOR_CLAIM_ONLY) or ()):
        raise RuntimeError(f"{VENDOR_CLAIM_ONLY} codes are not yes/no in the signed codebook")
    return yes if all(t == VENDOR for t in types) else no


def code_source_type(page: Any, ask_fn: Any, config: Any, *, vocab: SourceVocab | None = None,
                     on_response: Any = None, layout: Any = None) -> SourceTyping:
    """Ask the residual ``source_type`` question of a page not typed automatically.

    ``page`` is a :class:`g3o.classify.jev_page_code.PageInput`, ``config`` a
    ``PageCoderConfig`` (its ``question_set`` is replaced by
    :func:`residual_question_set`); ``ask_fn`` is the injected jev call. A page
    that fails the R-015 readability check is not sent (``not_asked``, set by
    rule ``readability_failure:<reason>``, as T-021). ``layout``: the parts to ask
    on (the page's T-021 parts in the per-page stage, PI ruling 95 a); None plans
    them from the residual set.
    """
    from dataclasses import replace

    from g3o.classify import jev_page_code as jpc

    v = vocab or default_vocab()
    unreadable = readability_source_type(page, vocab=v)
    if unreadable is not None:
        return unreadable
    res = jpc.code_page(page, ask_fn, replace(config, question_set=residual_question_set()),
                        on_response=on_response, layout=layout)
    return classifier_source_typing(res, vocab=v)


def classifier_source_typing(res: Any, *, vocab: SourceVocab | None = None) -> SourceTyping:
    """The classifier :class:`SourceTyping` of a residual question's result (``res``, the
    ``jev_page_code.PageCodeResult`` :func:`code_source_type` gets). Deterministic in ``res``, so a typing
    rebuilt from a stored result (the per-page stage's checkpoint, PI ruling 105 b) equals the one asked."""
    v = vocab or default_vocab()
    if res.question_set_version != RESIDUAL_SET_VERSION:
        raise ValueError(f"not a residual source_type result (question set {res.question_set_version!r})")
    outcome = res.items[SOURCE_TYPE]
    if outcome.state == "stopped":
        raise UnruledError(SOURCE_TYPE, f"combiner stopped: {outcome.error}")
    value = str(outcome.value)
    if value not in (*v.source_type_codes, *v.missing_tokens(SOURCE_TYPE)):
        raise ValueError(f"source_type answer {value!r} is not a signed code")
    fv = _fv(SOURCE_TYPE, value, f"residual classifier question, first_section, part {outcome.part_id}", v,
             detail={"probability": outcome.probability, "failed": outcome.failed, "cause": outcome.cause})
    return SourceTyping(fv, typed_by="classifier", outcome=outcome,
                        records=(*res.records, *res.superseded), result=res)


def source_type_evidence(typing: SourceTyping, *, quote: str | None, quote_chunk_id: str | None,
                         entailment: Entailment | None) -> CodeEvidence:
    """The T-024 input for the classifier-typed ``source_type``.

    ``quote`` comes from the quote step and ``entailment`` from X35 (the item has
    an entailment label). In the v2.7 per-page stage the quote task rides in the
    page's first T-022 pass-1 request (PI ruling 95 a) and the per-page provider
    adapter runs the check itself; this helper serves other callers.
    """
    if typing.typed_by != "classifier" or typing.outcome is None:
        raise ValueError("only a classifier-typed source_type is support-checked")
    o = typing.outcome
    return CodeEvidence(item_id=SOURCE_TYPE, value=str(o.value), chunk_id=o.part_id, probability=o.probability,
                        quote=quote, quote_chunk_id=quote_chunk_id, entailment=entailment)


def checked_source_type(typing: SourceTyping, support: SupportResult, *,
                        vocab: SourceVocab | None = None) -> SourceTyping:
    """The classifier-typed ``source_type`` after its T-024 check (PI ruling 95 a): the value is the
    check's (``support.value``: a ``downgraded_*`` check gives the item's ``downgrade_target``,
    ``unknown``), with the support record attached. ``support`` must be the check of the deciding
    part's answer (``typing.outcome``).

    A deciding answer below the 0.8 bar (``outcome.failed``; first_section entered it as its downgrade
    target, so every part failed) keeps the combined value whatever its check, as
    :func:`g3o.classify.jev_page_code.finalize_page` fails a part on the bar or on a downgrade; its check
    is of jev's own answer at that part (the record's chosen value), not of the combined one (wave-6 smoke
    defect, PI ruling s43 1 a)."""
    v = vocab or default_vocab()
    if typing.typed_by != "classifier" or typing.outcome is None:
        raise ValueError("only a classifier-typed source_type is support-checked")
    o = typing.outcome
    below_bar = bool(getattr(o, "failed", False))
    answer = _deciding_answer(typing) if below_bar else str(o.value)
    if (support.item_id, support.chunk_id, support.original_value) != (SOURCE_TYPE, o.part_id, answer):
        raise ValueError("source_type support is not the check of the deciding part's answer")
    value = str(o.value) if below_bar else str(support.value)
    if value not in (*v.source_type_codes, *v.missing_tokens(SOURCE_TYPE)):
        raise ValueError(f"source_type value {value!r} after the support check is not a signed code")
    fv = typing.field
    field_value = FieldValue(fv.item_id, value, fv.coder, f"{fv.basis}; T-024 {support.support_status}",
                             support=support, detail=dict(fv.detail))
    return SourceTyping(field_value, typed_by=typing.typed_by, outcome=o, records=typing.records,
                        result=typing.result)


def _deciding_answer(typing: SourceTyping) -> str:
    """jev's own answer at the deciding part of a residual typing: the chosen value of the part's one live
    classifier record (the temporary part answer aside)."""
    from g3o.common.part_combine import NOT_COVERED

    if typing.result is None:
        raise ValueError("a residual source_type typing without its stored result")
    part = typing.outcome.part_id
    found = {str(r.chosen_value) for r in typing.result.records
             if r.coder_type == "classifier" and r.item_id == SOURCE_TYPE and r.chunk_id == part
             and r.chosen_value != NOT_COVERED}
    if len(found) != 1:
        raise ValueError(f"source_type: {len(found)} answers at the deciding part {part!r}")
    return found.pop()


def source_type_label(typing: SourceTyping, *, vocab: SourceVocab | None = None) -> str:
    """The signed entailment label consolidate_v27 shows for a pooled quote (RC-D-023 A-5 a)."""
    v = vocab or default_vocab()
    value = typing.field.value
    if value not in v.source_type_labels:
        raise UnruledError(SOURCE_TYPE, f"no signed label for {value!r} (typed by {typing.typed_by}); "
                                        "automatically typed and missing values have none")
    return v.source_type_labels[value]


# ---------------------------------------------------------------------------
# X26: publication date and date_upper_bound
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class MetadataDate:
    """A deterministic date candidate: ``origin`` ``metadata`` (HTML metadata, PDF
    properties) or ``web_address`` (URL pattern). Producer:
    :func:`g3o.common.date_signals.page_date_inputs` (P15 A1).

    ``tag`` (metadata only, required there): the A1.1 a signal, one of
    :data:`g3o.common.date_signals.TAG_ORDER`.
    """

    value: str
    origin: str
    detail: str
    tag: str | None = None


#: The rule that sets a page-worded quote-step date to ``unknown`` (RC-D-042 Q-T1 a; PI R1 a).
QUOTE_DATE_NOT_ISO_RULE = "quote_date_not_iso:RC-D-042"


def _date_value(value: str) -> str:
    if not _DATE_RE.fullmatch(value):
        raise ValueError(f"date {value!r} is not YYYY-MM-DD / YYYY-MM / YYYY")
    return value


def select_deterministic_date(metadata_dates: Sequence[MetadataDate]
                              ) -> tuple[MetadataDate | None, dict[str, Any]]:
    """The signed A1.2 a selection (PI 2026-11-11, "tag order signed").

    Metadata: the highest tag in :data:`~g3o.common.date_signals.TAG_ORDER`
    that has a candidate decides. One distinct value: used. Several distinct
    values: "treated as absent" -- metadata gives no date and no lower tag is
    consulted (a lower tag is not a "higher tag settling it"); fall through
    to the URL step. URL: one distinct value used; several distinct: treated
    as absent (quote step). Within one tag, a value that is a prefix of the
    most precise one is consistent with it and the most precise is taken
    (ruling 16 b: ``2024-03`` with ``2024-03-12`` gives ``2024-03-12``); any
    other difference (``2024-03-12`` vs ``2024-03-14``) is a disagreement.
    Returns the chosen entry (None = neither step gave a date) and a detail
    mapping recording any disagreement.
    """
    detail: dict[str, Any] = {}
    by_tag: dict[str, list[MetadataDate]] = {}
    web: list[MetadataDate] = []
    for m in metadata_dates:
        if m.origin == "metadata":
            if m.tag not in date_signals.TAG_ORDER:
                raise ValueError(f"metadata date tag {m.tag!r} is not a signed A1.1 a signal")
            _date_value(m.value)
            by_tag.setdefault(m.tag, []).append(m)
        elif m.origin == "web_address":
            _date_value(m.value)
            web.append(m)
        else:
            raise ValueError(f"metadata date origin {m.origin!r} is not metadata or web_address")
    for tag in date_signals.TAG_ORDER:
        entries = by_tag.get(tag)
        if not entries:
            continue
        values = sorted({m.value for m in entries})
        # Ruling 16 b: a value that is a prefix of the most precise one (2024-03 of
        # 2024-03-12) is consistent with it; the most precise is taken.
        best = max(values, key=len)
        if all(v == best or best.startswith(v + "-") for v in values):
            return next(m for m in entries if m.value == best), detail
        detail["metadata_disagreed"] = {"tag": tag, "values": values}
        break
    values = sorted({m.value for m in web})
    if len(values) == 1:
        return web[0], detail
    if len(values) > 1:
        detail["web_address_disagreed"] = values
    return None, detail


def has_deterministic_date(metadata_dates: Sequence[MetadataDate] | None) -> bool:
    """``PageInput.has_metadata_date``: True when the A1.2 a selection gives a date."""
    return metadata_dates is not None and select_deterministic_date(metadata_dates)[0] is not None


def publication_date(metadata_dates: Sequence[MetadataDate] | None, quote_date: Any, sources: PageSources | None,
                     *, metadata_measured: bool = True, out_of_window: Sequence[str] = (),
                     vocab: SourceVocab | None = None) -> FieldValue:
    """Metadata first, then the quote step's date checked under R-042 (items/core.source_publication_date/rules/0).

    ``metadata_dates``: None = neither the metadata measurement nor the URL
    test ran (refused); empty = they ran and found none. Disagreeing candidates
    follow the signed A1.2 a rule (:func:`select_deterministic_date`).
    ``metadata_measured`` False (A1.3 a): a stored page whose metadata was not
    measured; ``metadata_dates`` then holds URL entries only and the result's
    ``detail`` records ``metadata: not_measured``. ``quote_date``: the T-022
    ``Pass1Extraction.publication_date`` (a ``FieldValue`` with ``value``,
    ``chunk_id``, ``supporting_text``) or None. A quote-step date that fails
    the check takes ``unknown`` (``downgrade_target``); so does one not written as
    ``YYYY-MM-DD`` / ``YYYY-MM`` / ``YYYY`` (PI Q-T1 a; original value in
    ``detail["quote_date_unformatted"]``; support ``set_by_rule`` naming
    :data:`QUOTE_DATE_NOT_ISO_RULE`, PI R1 a). Neither: ``not_documented``.
    ``out_of_window``: candidate values left out of selection by ruling 18 b
    (``PageDateInputs.out_of_window``); when non-empty the result's ``detail``
    lists them, sorted, as ``out_of_window``.
    """
    v = vocab or default_vocab()
    if metadata_dates is None:
        raise MissingUpstreamError("deterministic metadata/URL date producer (neither step ran)", [DATE])
    if not metadata_measured and any(m.origin == "metadata" for m in metadata_dates):
        raise ValueError("metadata dates given for a page whose metadata was not measured")
    chosen, detail = select_deterministic_date(metadata_dates)
    detail = {"date_producer": date_signals.PRODUCER_VERSION,
              "metadata": "measured" if metadata_measured else date_signals.NOT_MEASURED, **detail}
    if out_of_window:
        detail["out_of_window"] = sorted(out_of_window)
    if chosen is not None:
        origin = chosen.origin
        label = f"{origin} {chosen.tag}" if chosen.tag else origin
        # The A1.1 a signal that decided, kept in the detail; the support rule name uses the origin
        # (deterministic_date:metadata / deterministic_date:web_address, PI ruling 92 b).
        if chosen.tag:
            detail["tag"] = chosen.tag
        return _fv(DATE, chosen.value, f"deterministic {label} date ({chosen.detail})", v,
                   provenance=v.date_origin_map[origin], date_origin=origin, detail=detail)
    if quote_date is None:
        return _fv(DATE, "not_documented", "no metadata date and no quote-step date", v,
                   date_origin="unknown", detail=detail)
    if sources is None:
        raise MissingUpstreamError("stored page texts (PageSources) for the R-042 check", [DATE])
    if not _DATE_RE.fullmatch(quote_date.value):
        # PI Q-T1 a (2026-11-17, T-041): a quote-step date written as on the page ("23 February
        # 2026", "30.06.2568") fails the format check and takes ``unknown``, as a date failing
        # R-042 does, instead of raising and holding the institution. The value is kept in detail.
        # PI R1 a (2026-11-18): the support result names the rule that set ``unknown`` (set_by_rule).
        res = check_code(CodeEvidence(item_id=DATE, value="unknown", chunk_id=None,
                                      rule_name=QUOTE_DATE_NOT_ISO_RULE), sources)
        return _fv(DATE, res.value, "quote-step date not YYYY-MM-DD / YYYY-MM / YYYY", v,
                   date_origin="unknown", support=res,
                   detail={**detail, "quote_date_unformatted": quote_date.value})
    ev = CodeEvidence(item_id=DATE, value=quote_date.value, chunk_id=quote_date.chunk_id,
                      quote=quote_date.supporting_text, quote_chunk_id=quote_date.chunk_id)
    res = check_code(ev, sources)
    if res.value != res.original_value:
        return _fv(DATE, res.value, "quote-step date failed the R-042 check", v, date_origin="unknown",
                   support=res, detail=detail)
    return _fv(DATE, res.value, "quote-step date, supported", v,
               provenance=v.date_origin_map["page_text_quote"], date_origin="page_text_quote", support=res,
               detail=detail)


def page_has_metadata_date(metadata_candidates: Sequence[Mapping[str, Any]] | None, url: str | None, *,
                           access_date: Any) -> bool:
    """``PageInput.has_metadata_date`` for one stored page (``RenderedPage.metadata_dates``, ``url``).

    True when the signed selection gives a metadata or URL date, so the
    T-022 request plan asks no quote-step date task for the page.
    """
    inputs = date_signals.page_date_inputs(metadata_candidates, url, access_date=access_date)
    return has_deterministic_date(inputs.metadata_dates)


def page_publication_date(metadata_candidates: Sequence[Mapping[str, Any]] | None, url: str | None,
                          quote_date: Any, sources: PageSources | None, *, access_date: Any,
                          vocab: SourceVocab | None = None) -> FieldValue:
    """:func:`publication_date` for one stored page: its ``metadata_dates`` and supplied URL.

    A page stored before the capture (``metadata_dates`` None) runs the URL
    test only and records ``metadata: not_measured`` (A1.3 a). Candidates
    outside ruling 18 b's window are listed in ``detail["out_of_window"]``.
    """
    inputs = date_signals.page_date_inputs(metadata_candidates, url, access_date=access_date)
    return publication_date(inputs.metadata_dates, quote_date, sources,
                            metadata_measured=inputs.metadata_measured,
                            out_of_window=inputs.out_of_window, vocab=vocab)


def date_upper_bound(date: FieldValue, *, vocab: SourceVocab | None = None) -> FieldValue:
    """The yes/no note "this date is an upper bound": yes only for an archive bound."""
    v = vocab or default_vocab()
    if date.item_id != DATE:
        raise ValueError("date_upper_bound needs the core.source_publication_date value")
    if date.value in v.missing:
        return _fv(UPPER_BOUND, "not_asked", "no date to qualify", v, rule_name="no_publication_date")
    yes, no = default_codebook().codes(UPPER_BOUND) or ()
    value = yes if date.date_origin == "archive_upper_bound" else no
    return _fv(UPPER_BOUND, value, f"date origin {date.date_origin}", v)


@lru_cache(maxsize=1)
def default_codebook() -> Codebook:
    return load_codebook()


# ---------------------------------------------------------------------------
# X25: snippet
# ---------------------------------------------------------------------------


def source_snippet(verdict_support: SupportResult | None, sources: PageSources | None, *,
                   vocab: SourceVocab | None = None) -> FieldValue:
    """The page verdict's supporting quote, verbatim and whole, checked by T-024.

    Stored whole, never truncated (RC-D-025 P14; R-043); the display prefix is
    :func:`g3o.common.support_check.display_cap`.

    No verdict quote, or one that fails the check: ``unknown`` with
    ``downgraded_no_quote`` (R-041; ``downgrade_target`` unknown).
    """
    v = vocab or default_vocab()
    if verdict_support is None:
        raise MissingUpstreamError("T-024 support record of the page verdict", [SNIPPET])
    if verdict_support.item_id != PAGE_VERDICT:
        raise ValueError("source_snippet needs the page verdict's support record")
    quote = verdict_support.supporting_text
    if sources is None:
        raise MissingUpstreamError("stored page texts (PageSources) for the R-042 check", [SNIPPET])
    chunk = verdict_support.quote_chunk_id or verdict_support.chunk_id
    if quote is None:
        res = SupportResult(item_id=SNIPPET, part=None, activity_id=None, chunk_id=chunk, original_value="",
                            value="unknown", support_status="downgraded_no_quote",
                            support_status_second_reason=None, support_rule_name=None, supporting_text=None,
                            quote_chunk_id=None, match=None, chosen_answer_probability=None, entailment=None)
        return _fv(SNIPPET, "unknown", "the page verdict has no supporting quote", v, support=res)
    res = check_code(CodeEvidence(item_id=SNIPPET, value=quote, chunk_id=chunk, quote=quote,
                                  quote_chunk_id=chunk), sources)
    basis = "page verdict quote, supported" if res.value == quote else "page verdict quote failed R-042"
    return _fv(SNIPPET, res.value, basis, v, provenance="quoted_by_quote_step" if res.value == quote else None,
               support=res)


# ---------------------------------------------------------------------------
# X22: credibility
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class CredibilityMap:
    """``source_type`` (or automatic basis, or missing token) -> credibility, from a signed release."""

    cells: Mapping[str, str]
    signed_by: str  # codebook path + sha256 of the release holding the cells
    auto_keys: frozenset[str] = frozenset()  # keys for automatically typed pages (not answer codes)
    missing_keys: frozenset[str] = frozenset()  # source_type missing tokens with a cell


def signed_credibility_map(cb: Codebook | None = None) -> CredibilityMap:
    """The X22 cells: ``items/core.source_credibility/credibility_map`` of the signed r15 release.

    RC-D-025 C5 (PI 2026-11-10 "vendor medium, academic high, social media low,
    other medium, archive medium, 5f low"; the five integrator-drafted cells are
    covered by the r14 signature). Includes the automatic keys
    (``auto_keys``: ``official_domain``, ``archive_address``) and the missing
    keys (``missing_keys``: ``not_documented``, ``unknown``, and from r15
    ``not_asked``, RC-D-026 10 a).
    """
    cb = cb or default_codebook()
    if cb.sha256 != SIGNED_CODEBOOK_SHA256:
        raise ValueError(f"codebook sha256 {cb.sha256} is not the pinned signed release")
    block = cb.items[CREDIBILITY].get("credibility_map")
    cells = block.get("map") if isinstance(block, Mapping) else None
    if not isinstance(cells, Mapping) or not cells:
        raise ValueError(f"signed codebook has no items/{CREDIBILITY}/credibility_map/map")
    auto = frozenset(str(k) for k in (block.get("auto_keys") or {}))
    missing = frozenset(str(k) for k in (block.get("missing_keys") or ()))
    if auto != {AUTO_OFFICIAL, AUTO_ARCHIVE}:
        raise ValueError(f"credibility_map auto_keys {sorted(auto)} are not the source_type rules/0 bases")
    codes = set(cb.codes(SOURCE_TYPE) or ())
    expected = codes | auto | missing
    if set(cells) != expected:
        raise ValueError(f"credibility_map keys {sorted(cells)} != source_type codes + auto + missing keys")
    return CredibilityMap({str(k): str(v) for k, v in cells.items()},
                          f"codebook {cb.sha256} items/{CREDIBILITY}/credibility_map", auto, missing)


def _low(v: SourceVocab) -> str:
    """The `low` both signed rules name (X22 date clause; confidence.rule)."""
    if "low" not in v.credibility_values:
        raise ValueError("the signed credibility values do not include `low`")
    return "low"


#: Publication-date values that make credibility `low` (rules/0, C6 a: "unknown or not_documented").
LOW_DATE_VALUES = ("unknown", "not_documented")


def credibility_from_date(date: FieldValue, *, vocab: SourceVocab | None = None) -> FieldValue | None:
    """Step (1) of :func:`source_credibility`: ``low`` when the publication date is ``unknown`` or
    ``not_documented`` (rules/0, RC-D-025 C6 a), whatever ``source_type`` is; None otherwise."""
    v = vocab or default_vocab()
    if date.item_id != DATE:
        raise ValueError("source_credibility needs the core.source_publication_date value")
    if date.value in LOW_DATE_VALUES:
        return _fv(CREDIBILITY, _low(v), f"items/core.source_credibility/rules/0: publication date {date.value}", v)
    return None


def source_credibility(typing: SourceTyping, date: FieldValue, credibility_map: CredibilityMap | None = None, *,
                       vocab: SourceVocab | None = None) -> FieldValue:
    """Fixed map from source_type, plus ``low`` when the publication date is ``unknown`` or ``not_documented``.

    Order: (1) date ``unknown`` / ``not_documented`` -> ``low`` whatever the
    cell (rules/0, RC-D-025 C6 a); (2) automatically typed page -> its auto
    key's cell; (3) otherwise the cell of the ``source_type`` value, a missing
    value (``not_documented`` / ``unknown``) taking its missing-key cell
    ``low`` (5f). A ``source_type`` of ``not_asked`` that was not typed
    automatically (R-015 readability failure) takes the r15 missing-key cell
    ``not_asked`` -> ``low`` (RC-D-026 10 a).
    """
    v = vocab or default_vocab()
    if credibility_map is None:
        credibility_map = signed_credibility_map()
    dated = credibility_from_date(date, vocab=v)
    if dated is not None:
        return dated
    if date.value in v.missing:
        raise UnruledError(CREDIBILITY, f"publication date {date.value!r}: rules/0 names only unknown and "
                                        "not_documented")
    key = typing.typed_by if typing.typed_by in credibility_map.auto_keys else typing.field.value
    if key not in credibility_map.cells:
        raise UnruledError(CREDIBILITY, f"no signed map cell for source_type {key!r} (typed by "
                                        f"{typing.typed_by}); the signed missing keys are "
                                        f"{sorted(credibility_map.missing_keys)}")
    value = credibility_map.cells[key]
    if value not in v.credibility_values:
        raise ValueError(f"credibility map cell {value!r} is not one of {v.credibility_values}")
    return _fv(CREDIBILITY, value, f"map cell {key!r} ({credibility_map.signed_by})", v)


# ---------------------------------------------------------------------------
# X23 / r2#27: source confidence (PI 2026-11-07)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class PendingCheck:
    """An applicable support check of the evidence claim that has not completed."""

    item_id: str
    value: str
    reason: str


@dataclass(frozen=True)
class SourceConfidence:
    source_id: str
    value: str  # high / medium / low / unknown, or UNFINISHED (never a stored grade)
    basis: str
    failures: tuple[str, ...] = ()
    pending: tuple[str, ...] = ()

    @property
    def finished(self) -> bool:
        return self.value != UNFINISHED


def _substantive(rec: SupportResult, v: SourceVocab) -> bool:
    """A positive original code (used only to sanity-check ``not_required``)."""
    value = rec.original_value  # the ORIGINAL code, never the final (downgraded) value
    if value in v.not_required_values or value in v.rule_values:
        return False
    return not (rec.item_id == PAGE_VERDICT and value in v.negative_verdicts)


def source_confidence_rule(source_id: str, credibility: str | None,
                           records: Sequence[SupportResult | PendingCheck], *,
                           vocab: SourceVocab | None = None) -> SourceConfidence:
    """Source confidence, ``items/core.confidence/rules/1`` of r14 (``CONFIDENCE_DECISION``).

    The only place it is applied.

    Scope: one source's evidence claim. ``records`` are that claim's associated
    support records as T-024 produced them (the ORIGINAL code and its status),
    plus any applicable check not yet run. Which records are associated is the
    caller's (T-026) choice (RC-D-025 P12); this function scores what it is given.
    A claim with no records is refused (P11).

    1. Any ``downgraded_no_quote`` / ``downgraded_quote_not_stating_value`` /
       ``downgraded_low_confidence`` (main status or second reason) on ANY
       associated original code -> ``low``, "including a `no` or negative value
       downgraded below the 0.8 bar" (C7 a). A final ``unknown`` does not erase
       it ("Original failures survive the final-value downgrade"). A failure
       with checks still pending is ``low`` too (P10).
    2. Otherwise any pending/unperformed check -> ``unfinished``: not scored.
    3. Otherwise, credibility unavailable (None or ``unknown``) -> ``unknown``
       ("unavailable credibility stays unknown unless a failed check sets low").
    4. Otherwise (all applicable checks completed, none failed; ``not_required``
       and ``set_by_rule`` neutral) -> the credibility (high/medium/low).
    """
    v = vocab or default_vocab()
    if not records:
        raise ValueError(f"{source_id}: an evidence claim with no support records cannot be scored (P11)")
    if credibility is not None and credibility != "unknown" and credibility not in v.credibility_values:
        raise ValueError(f"{source_id}: credibility {credibility!r} is not a signed value")
    failures: list[str] = []
    pending: list[str] = []
    for rec in records:
        if isinstance(rec, PendingCheck):
            pending.append(f"{rec.item_id}={rec.value} ({rec.reason})")
            continue
        status = rec.support_status
        if status not in v.support_statuses:
            raise ValueError(f"{rec.item_id}: support status {status!r} is not signed")
        reasons = [s for s in (status, rec.support_status_second_reason) if s in v.downgrades]
        if reasons:
            failures.append(f"{rec.item_id}={rec.original_value} {reasons[0]}")
        elif status == "not_required" and _substantive(rec, v):
            raise ValueError(f"{rec.item_id}={rec.original_value!r}: not_required on a substantive code")
        elif status == SET_BY_RULE and not (rec.support_rule_name or "").strip():
            raise ValueError(f"{rec.item_id}: set_by_rule without a rule name")
    low = _low(v)
    if failures:
        basis = "rules/1: failed check on an associated original code (C7 a)"
        if pending:
            basis += "; checks pending (P10)"
        return SourceConfidence(source_id, low, basis, tuple(failures), tuple(pending))
    if pending:
        return SourceConfidence(source_id, UNFINISHED, "rules/1: checks pending, not scored", (), tuple(pending))
    if credibility is None or credibility == "unknown":
        return SourceConfidence(source_id, "unknown", "rules/1: credibility unavailable")
    return SourceConfidence(source_id, credibility, "rules/1: all checks completed, none failed")


def confidence_field(conf: SourceConfidence, *, vocab: SourceVocab | None = None) -> FieldValue:
    """The stored ``core.confidence`` value of the source row; an unfinished one is refused."""
    v = vocab or default_vocab()
    if not conf.finished:
        raise UnfinishedConfidenceError([conf.source_id])
    return _fv(CONFIDENCE, conf.value, conf.basis + "; " + CONFIDENCE_DECISION, v,
               detail={"failures": conf.failures})


def confidence_seam(results: Sequence[SourceConfidence]) -> dict[str, str]:
    """``{source_id: confidence}`` for ``stage6_adapters.source_confidence`` (T-028).

    Values are the stored source grades: ``high`` / ``medium`` / ``low`` /
    ``unknown``. An ``unknown`` is passed on as ``unknown`` (it is the stored
    source value); counting it as ``low`` in activity aggregation is
    consolidation's step (C8 b), see :func:`aggregation_value`. Unfinished
    sources are refused, never passed on as a grade.
    """
    unfinished = [r.source_id for r in results if not r.finished]
    if unfinished:
        raise UnfinishedConfidenceError(unfinished)
    out: dict[str, str] = {}
    for r in results:
        if r.source_id in out:
            raise ValueError(f"duplicate source id {r.source_id}")
        out[r.source_id] = r.value
    return out


def aggregation_value(conf: SourceConfidence | str, *, vocab: SourceVocab | None = None) -> str:
    """The value a source confidence counts as when T-026 aggregates an activity (C8 b).

    ``items/core.confidence/rules/2`` (r14, RC-D-025 C8 b): "At consolidation,
    when an activity's confidence is aggregated from its sources, a source whose
    confidence is `unknown` counts as `low`." The codes are read from that slot
    (``vocab.aggregation_map``). Other grades pass through unchanged. This is a
    helper for the consolidation library (``g3o/common/consolidate_v27.py``,
    T-026), which owns aggregation; this module does not aggregate. Unfinished
    confidence is refused.
    """
    v = vocab or default_vocab()
    if isinstance(conf, SourceConfidence):
        if not conf.finished:
            raise UnfinishedConfidenceError([conf.source_id])
        value = conf.value
    else:
        value = conf
    if value == UNFINISHED:
        raise UnfinishedConfidenceError(["<value>"])
    if value not in (*v.credibility_values, *v.aggregation_map):
        raise ValueError(f"source confidence {value!r} is not a stored source grade")
    return v.aggregation_map.get(value, value)


# ---------------------------------------------------------------------------
# One source row
# ---------------------------------------------------------------------------


def source_values(fields: Sequence[FieldValue], *, vocab: SourceVocab | None = None) -> dict[str, str]:
    """``{item_id: value}`` for a ``sources[<id>].values`` mapping (T-028 envelope)."""
    v = vocab or default_vocab()
    out: dict[str, str] = {}
    for f in fields:
        if f.item_id not in v.source_items:
            raise ValueError(f"{f.item_id} is not a source-level item")
        if f.item_id in out:
            raise ValueError(f"{f.item_id} coded twice")
        out[f.item_id] = f.value
    return out


def missing_source_items(fields: Sequence[FieldValue], *, vocab: SourceVocab | None = None) -> list[str]:
    """Source-level items with no coded value yet, named as T-028 names them."""
    v = vocab or default_vocab()
    have = {f.item_id for f in fields}
    return [f"{i} ({v.coder(i)})" for i in v.source_items if i not in have]


__all__ = [
    "AGGREGATION_ROLE", "CONFIDENCE_DECISION", "LOW_DATE_VALUES", "UNFINISHED", "CredibilityMap", "FieldValue", "MetadataDate", "MissingUpstreamError",
    "OfficialSiteOverlay", "PendingCheck", "SourceConfidence", "SourceTyping", "SourceVocab",
    "UnfinishedConfidenceError", "UnruledError", "aggregation_value", "auto_source_type", "code_source_type", "confidence_field",
    "DISCOVERY_BACKFILL_FOLLOWED", "DISCOVERY_FOLLOWED_HOP", "DISCOVERY_SEARCHED", "TEXT_SOURCE_CODES",
    "TEXT_SOURCE_NEW_RUN",
    "confidence_seam", "date_upper_bound", "default_vocab", "discovery_path", "missing_source_items",
    "has_deterministic_date", "page_has_metadata_date", "page_publication_date", "page_review_state",
    "publication_date", "residual_question_set", "select_deterministic_date", "route_source_type", "signed_credibility_map",
    "source_archive_address",
    "source_access_date", "source_confidence_rule", "source_credibility", "source_language",
    "source_language_of_page",
    "source_on_official_domain", "source_snippet", "source_title", "source_type_evidence", "source_type_label",
    "source_url", "source_values", "syndication_group", "syndication_group_for", "text_source", "vocab_from_codebook",
    "vendor_claim_only_value", "vendor_claim_type",
]
