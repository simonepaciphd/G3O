# PLAN: G3O procurement pipeline (whole pipeline, retrofit)

Status: READY-WITH-BLOCKS (readiness; lock state is "Baseline lock" below)
Spec: `procurement/planning/SPEC.md` v006 (LOCKED 2026-12-13T13:08-05:00; SD-005). Prior lock v005 (2026-12-13T12:04-05:00; SD-004). Resources: `procurement/planning/RESOURCES.md` v001 (unchanged by SD-001-SD-005)
Plan version: v6 (SD-005, 2026-12-13: Brazil PNCP is the first documented run; T-062 satisfied). v5 = SD-004, blocked sources move to the manual group (`482c3ff`); v4 = SD-003, Ainhoa out, Asenat owns the full pipeline (`486c032`), with the status update of 2026-12-13 (`5df1e36`); v3 = SD-002 jev classification (`fa04e59`); v2 = SD-001 RA-agnostic ownership (`45155ae`); v1 = the 2026-10-27 baseline (`409e00b`)
Baseline lock: 2026-10-27T08:02-07:00, Simone Paci (chat "LOCK"); SPEC v001-draft.4 + RESOURCES v001 + PLAN v1. Re-locked 2026-10-27T08:54-07:00 (SD-001, PLAN v2); re-locked 2026-10-27T09:20-07:00, Simone Paci (chat "LOCK"): SPEC v003 + RESOURCES v001 + PLAN v3 (SD-002). re-locked 2026-11-04T10:26-08:00, Simone Paci (chat "LOCK"): SPEC v004 + RESOURCES v001 + PLAN v4 (SD-003). re-locked 2026-12-13T12:04-05:00, Simone Paci (chat "LOCK, approve as described"): SPEC v005 + RESOURCES v001 + PLAN v5 (SD-004). re-locked 2026-12-13T13:08-05:00, Simone Paci (chat "LOCK"): SPEC v006 + RESOURCES v001 + PLAN v6 (SD-005)
Source draft plan / review: `procurement/planning/Plan-Draft.md` v001-draft.1; `procurement/planning/Plan-Review.md` (both kept unchanged)
Mode: `PLAN_ONLY` (ruling 4). RAs execute from Stage 7 handoffs. Agents launch no execution lanes. One exception, limited to T-067: DEC-020 (SD-004).
Adjudicated: 2026-10-27, researcher session `20261027-claude-v2-0307d4d58c63fd23` (claude-opus-5-5), per `planning-adjudication-protocol.md` v0.2.

## Fixed decisions and preserved strengths

**PI rulings fixed for execution.** These are all in `SPEC.md`:
- the scope, extraction and spec rulings S1;
- the resource rulings S2 (`RESOURCES.md`);
- the plan-review rulings S3.

The S3 plan rulings:

- **U-1 c:** the plan integrator and sole `CHANGELOG.md` writer is **an agent session acting for the PI**. Simone starts it, and it prepares each change for her approval.
  - It merges, records rulings and versions the governance files only after her approval.
  - It implements no task card. This keeps C-004 intact: Simone launches the session, and this plan launches no lane.
- **U-2 c:** handoffs are files in the repo, at `procurement/planning/handoffs/T-###.md`. RA return reports and spec-delta reports go to Simone by email.
- **U-3 a:** the RAs record each source's language(s). How a multi-language source is counted is open (Q-039).
- **U-4 c:** the R-025 English translation is produced by an LLM. This is ruled not to be adjudication.
- **U-5 a:** the 2026-08-29 checkpoint package is presented labelled as historical, together with the n=100 replay.
- **U-6 a:** tier-1 and tier-3 deterministic auto-accepts are allowed before validation.
- **U-7 a:** `procurement/main` gets branch protection, requiring a PR plus green CI.
- **U-8:**
  - Drive access for the RAs is granted.
  - Fan-out beyond Uruguay and Italy has no assigned RA. It is deferred until Italy is settled.
  - Moving the Drive-only tasks to Asenat was not ruled at the time; superseded by SD-001.
- **S4 / SD-001 (after the lock):** "I would like to untie Aihnoa from the critical path -- she stays in charge of uruguay and that's it for now. Let's have the full plan RA-agnostic (maybe we'll give it to asenata if she does well on italy)"
  - Every task except the Uruguay ones is owned by the **core RA**, a role with no named person until the PI assigns one (T-061).
  - Ainhoa Zamora owns only the Uruguay tasks: T-034.x for Uruguay, T-035 and T-053, plus filling the Uruguay row in T-056.
  - Asenat Mantovani owns the Italy tasks and is a possible core RA after Italy (a PI remark, not a ruling).
- **A1-A3:** accepted (procedural).
- **S5 / SD-002 (after the v002 lock):** jev is the classification engine, as in the main G3O pipeline; a gpt-5-nano second pass extracts the source text for each jev decision.
  - 1a: the procurement coding rules stay as fixed rules applied on top of jev.
  - 2a: procurement calls the main pipeline's jev code and question sets for the part of the codebook that applies, plus procurement-only extension questions.
  - 3: the main-pipeline rewrite is an external dependency (T-062).
- **S6 / SD-003 (2026-11-04, after the v003 lock):** "Ainhoa is out of the project -- let's mark all her work deferred for now & let's remove it as a blocker (unless not possible in which case let's reassgin it), Asenat owns the full pipeline for the moment; 2 accept, 3 confirmed, 4 drop date 5 fix if possible, otherwise mark as deferred 6 no that pipeline is frozen for now, asenat owns these choices for the procurement pipeline"; then "1a; accept rest".
  - Ainhoa Zamora is out of the project. Her Uruguay tasks are deferred (T-034.x for Uruguay), except the three that block the first documented run, which are reassigned to Asenat (1a): T-053, T-035 and the Uruguay row of T-056. Uruguay stays the first documented run (DEC-008).
  - Asenat Mantovani owns the full pipeline for the moment: T-061 is ruled, and every core-RA card is hers (DEC-015 rev.). PI-reserved gates stay the PI's.
  - T-011 is complete: its Ainhoa half is dropped. T-037 is complete: Asenat's review is accepted and its eight wording edits are accepted as written; she applies them to the draft, which stays v0.1 until Q-016.
  - A browser-style User-Agent is never used to get past a firewall or other block (SC-11). Q-023 stays open.
  - The 2026-11-04 Italy date is dropped; no date is set (Q-027).
  - The OCDS path mismatches Asenat found for ANAC are deferred to a new card, T-066, until real ANAC payloads exist (no fix is possible without them).
  - The multilingual subproject is frozen. Asenat decides the Italian query terms for this channel (R-010, N-004 amended; Q-012 resolved). T-044 moves into this plan as her card; T-043 is deferred.
- **S7 / SD-004 (2026-12-13, after the v004 lock):** "record and close as blocked (let's keep a good list for all countries marked as such -- they move to the part-manual group)"; then, on the integrator's three questions, "1 i guess then manual group (design is technical/scientific debt atm, likely a combo of AI & human for as much as possible, with the fewest human "clicks" needed) 2 b 3 a -- we should do as much as possible here with subagents".
  - Q-023 is resolved. A source whose terms forbid automation, or which blocks automated requests, is recorded as blocked on its config row. It is never circumvented (SC-11), it is not automated, and it moves to the manual group (R-036, R-045; DEC-019).
  - The list of blocked sources is generated from the config rows (3 a). It is not a separate document.
  - How manual collection works is not designed. It is open debt, attached to Q-024 with the PI's direction (a combination of AI and human work, as automated as possible, with the fewest human clicks). The direction is not a requirement.
  - Italy is not marked blocked (2 b). It stays automated until a live test of the API host, which needs the Q-014 ruling.
  - Uruguay ARCE is the first blocked source: robots.txt returned 403 Forbidden on 2026-11-09 in Asenat's browser. The OCDS feed itself was not tested that day.
  - Consequence, not decided here: T-035 cannot run as an automated run. Which source is the first documented run, or whether the Uruguay feed is re-tested first, is Q-040 (PI). DEC-008 is open again.
  - One-off execution exception (DEC-020): the integrator session builds the blocked-source record, guard and list with subagents (T-067). It covers that task only.
  - Four readings were shown to the PI before the lock and not corrected: who may mark a future source blocked is not stated; how a block is lifted is not stated; offline work on committed fixtures is not a live run; a blocked source cannot become verified.
- **S8 / SD-005 (2026-12-13, after the v005 lock):** on Q-040, "q040 Italy or another country, whichever is easiest"; then, on the integrator's desk comparison and three questions, "1 ok 2 ok 3 yes".
  - Q-040 is resolved. The first documented run is Brazil PNCP (DEC-008 rev.), on the PI's criterion "whichever is easiest". The basis is a desk comparison with no live request (SPEC S8).
  - Q-028 is resolved. Brazil is assigned to Asenat Mantovani (DEC-021).
  - T-062 is satisfied, on the PI's word, by the deployed v2.7 pipeline (DEC-022). T-063 is ready. Whether the main question sets apply to procurement is T-063's job; the PI still approves the mapping (R-042).
  - T-035 keeps its ID and becomes the Brazil PNCP full run. T-038 becomes the work of widening the PNCP adapter. T-068 is new: the PNCP terms, robots and rate-limit record, before any live request.
  - Not decided, left to the PI: the Brazil window, run size and record scope (Q-041); the non-OCDS activity identity (Q-031 residual), now on the first run's path.
  - Q-006, Q-007, Q-008 and Q-010 are Uruguay questions. They no longer gate the first documented run.
  - Five readings were shown to the PI before the lock and not corrected: Q-041 is new and the PI's (the Brazil window, run size, record types and modalities); until Q-031 is ruled, the Brazil run may proceed staged only; T-062 is recorded on the PI's word, the deployed pipeline was not checked against T-062's four items, and that check falls to T-063; confirming Brazil does not sign the API-mode checkpoint (Q-009a stays open); who writes a blocked record if T-068 finds a block is not stated.

**Code and instruments:**
- Code baseline: `procurement/main` @ `cee79b2` (RQ-001 a).
- Query set v1.0 (D4) and codebook v0.4 stand.
- The contract file is read-only. `inputs/` and the master are read-only.
- Classification by jev plus a gpt-5-nano evidence pass (SD-002); the term query set is retrieval only.
- No secrets in code. No new unit, taxonomy or source.

**Preserved strengths (reviewer):**
1. PI-reserved items stay BLOCKED-SPEC gates with a Q-ID.
2. Completed claims T-001 to T-004 hold: 105 tests pass at `cee79b2`.
3. The core RA's work runs as one sequential lane.

## Finding disposition ledger

Full ledger, with evidence and parent checks: `Plan-Review.md` § Disposition ledger. Summary of plan changes:

| Finding | Disposition | Plan change | User decision |
|---|---|---|---|
| PF-001 | ACCEPT + USER-DECISION | Integrator named (DEC-009); channel (DEC-010); T-054 ruling propagation; T-055 reconciliation; T-024/T-031 done conditions reworded | U-1 c, U-2 c |
| PF-002 | ACCEPT | T-051 cache-replay mode; comparison field set is a PI gate (A2) | — |
| PF-003 | ACCEPT | T-052 replay ported to repo; edge T-052 → T-045 | — |
| PF-004 | ACCEPT | Edge T-017 → T-019; synthetic linked fixture; Q-010 gate | — |
| PF-005 | ACCEPT-MODIFIED | Separate absence table (DEC-012) | — |
| PF-006 | USER-DECISION | T-056 per-source languages; Q-039 gate | U-3 a |
| PF-007 | USER-DECISION | T-057 LLM snippet translation (DEC-013) | U-4 c |
| PF-008 | ACCEPT | T-053 ARCE terms record; edge T-028 → T-041 | — |
| PF-009 | ACCEPT | T-023 needs fan-out strata; D-009 blocked; slack removed | — |
| PF-010 | ACCEPT | Q-030/Q-031 residual gates on T-014, T-040; D-002 at contract grain in T-014 | — |
| PF-011 | ACCEPT | DEC-003 revised to `ocds_ocid`; T-015 reduced, off critical path | — |
| PF-012 | USER-DECISION | T-031 presents labelled historical + replay | U-5 a |
| PF-013 | ACCEPT + USER-DECISION | T-002 text corrected; tiers 1/3 allowed | U-6 a |
| PF-014 | ACCEPT | T-009 `verified`-pending with check | — |
| PF-015 | USER-DECISION | T-058 branch protection | U-7 a |
| PF-016 | ACCEPT + USER-DECISION | Absolute Drive paths in defaults; Drive access in T-011 | U-8 granted |
| PF-017 | ACCEPT | Q-011, Q-017, Q-021, Q-022, Q-026 attached as gates | — |
| PF-018 | USER-DECISION | T-060 fan-out assignment, deferred until Italy settles | U-8 |
| PF-019 | ACCEPT-MODIFIED | T-036 gate: PI adopts query set v1.x with `it` terms (A3) | — |
| PF-020 | ACCEPT | False edges removed (repo is public); T-047, T-037 ready now | — |
| PF-021 | ACCEPT | `contract_version` field in T-013 claim; edge T-047 → T-035 | — |
| PF-022 | ACCEPT | Coverage corrected (R-033, R-034, R-026, R-019) | — |
| PF-023 | ACCEPT | Self-check fixes | — |
| PF-024 | ACCEPT-MODIFIED | Planning commit at Stage 6 (protocol rule 13); Asenat email is PI-held; T-059 applies VP §B | — |
| PF-025 | ACCEPT | T-006/T-008 `verified (preparation/draft)`; Wave-4 core-lane tasks sequenced | — |

## Decisions

The Plan-Draft decisions carry over unless revised here.

| Decision ID | Question | Chosen option | Reason | Spec IDs | Reversible? |
|---|---|---|---|---|---|
| DEC-001 | Delivered pieces | `complete` or `verified` cards with evidence | Ruling 2a; RQ-003 a | all | yes |
| DEC-002 | Home of contract rows and aggregation | New shared-core modules on `procurement/main` | R-037 | D-001, R-022 | yes |
| DEC-003 (rev.) | Activity identity | Collapse on the existing `ocds_ocid`. Non-OCDS records get an empty key plus `internal_activity_key_missing`, never a raise | PF-011; R-012; Q-031 b | R-005, R-012 | yes |
| DEC-004 | 150 automatable sources | Per-source template T-034.x, released per access-mode checkpoint | Reviewability | G-001 | yes |
| DEC-005 | Labelling | Separate coder tasks | R-040 | D-008, D-009 | yes |
| DEC-006 | Branch integration | Country → main only by PR through the integrator after CI; core first, then countries; enforced by protection (T-058) | RC; U-7 a | R-037 | yes |
| DEC-007 | Drive document edits | By the owning RA, logged in `PP\interaction-log.csv` | Card boundary | D-009 | yes |
| DEC-008 (rev.) | First documented run | Brazil PNCP (T-035), run by Asenat. Chosen on the PI's criterion "whichever is easiest", from the integrator's desk comparison (no live request). Was Uruguay (SD-003, 1a), whose source is recorded as blocked (SD-004). If T-068 finds that PNCP forbids or blocks automation, R-045 applies and this decision reopens | D-006 a; S6; S7 / SD-004; S8 / SD-005: "q040 Italy or another country, whichever is easiest"; "1 ok" | D-006, Q-040 | yes |
| DEC-009 | Integrator / delta-log writer | Agent session acting for the PI, started by Simone; prepares, Simone approves; implements no card | U-1 c | all | yes |
| DEC-010 | Handoff and report channel | Handoffs at `procurement/planning/handoffs/T-###.md`; RA return and delta reports by email to Simone, who forwards them to the integrator session | U-2 c | all | yes |
| DEC-011 | Absolute data paths | Every run passes `--master`, `--ledger`, `--out-dir`, `--cache-dir` as absolute Drive paths | PF-016; `cli.py:32-35` | R-038 | yes |
| DEC-012 | Absence-row storage | Separate `absence` table: own schema, key (`institution_uid`, `source_id`, window). Per-record `confirms_absence` stays staging evidence. T-014 emits contract absence rows only from the table | PF-005 | R-021, D-001 | yes |
| DEC-013 | Snippet translation | LLM translation step, versioned (model + prompt recorded per row); original kept in parentheses; never used for relevance | U-4 c; R-025; N-005 | R-025 | yes |
| DEC-014 | Fan-out owner | None yet; decided after Italy is settled (T-060) | U-8 | G-001 | yes |
| DEC-016 | Classification engine | Shared main-pipeline jev client, question sets and Stage 6 consolidation (dependency, not a copy); procurement-only extension questions; gpt-5-nano evidence pass also produces the English snippet (replaces T-057); deterministic procurement coding rules applied after jev; term search stays the retrieval step | S5 / SD-002 | R-009, R-022, R-025, R-042, R-043 | yes |
| DEC-015 (rev.) | Core owner | Asenat Mantovani is the core RA and owns the full pipeline for the moment (T-061 ruled, SD-003). Ainhoa is out of the project; any card naming her or the core RA is Asenat's unless deferred. Wherever a card says "as in the draft" and the draft named Ainhoa, the owner is Asenat | S4 / SD-001; S6 / SD-003 | Actors | yes |
| DEC-017 | Italian query terms | Asenat drafts and adopts them as a new versioned query set (R-010, R-035); the multilingual subproject is frozen | S6 / SD-003 | R-010, N-004, Q-012 | yes |
| DEC-018 | Ainhoa's work | Deferred: T-034.x for Uruguay. Reassigned to Asenat because they block the first documented run: T-053, T-035, the T-056 Uruguay row | S6 / SD-003 (1a) | Actors, D-006 | yes |
| DEC-019 | Sources whose terms forbid automation or which block automated requests (Q-023) | Recorded as blocked on the source's `config/sources.yaml` row (`blocked`: `date`, `finding`, `evidence`, optional `ruling`); never circumvented; no live run; the source moves to the manual group; the list is generated from the config rows. Italy is not marked blocked (2 b). The design of manual collection is open debt (Q-024) | S7 / SD-004: "record and close as blocked (let's keep a good list for all countries marked as such -- they move to the part-manual group)"; answers 1, 2 b, 3 a | R-029, R-036, R-045, SC-11, Q-023, Q-024 | yes |
| DEC-020 | Who builds the blocked-source mechanism (T-067) | The integrator session, with subagents. A one-off exception to three rules: mode `PLAN_ONLY` with no agent execution lanes (C-004, ruling 4); the integrator implements no card (DEC-009); the shared core has one owner, the core RA (DEC-015 rev., card defaults). It covers T-067 only and no other card. The PR to `procurement/main` is merged by the PI | S7 / SD-004: "we should do as much as possible here with subagents" | C-004, R-045 | yes |
| DEC-021 | Brazil owner (Q-028) | Asenat Mantovani: T-068, T-038, T-035 and the Brazil row of T-056, on `procurement/brazil` | S8 / SD-005: "2 ok" | Actors, Q-028 | yes |
| DEC-022 | Main-pipeline dependency (T-062) | Satisfied by the deployed v2.7 pipeline, on the PI's word: `main` of `simonepaciphd/G3O` at `27795eb` (PR #207), deployed on the production host 2026-12-11; signed codebook r18, sha256 `64a8a2d808a3eb6c4583d7c65d1a9068e557785fdb17ed11e7ffd99e4ebe7dc5`; its governance is on branch `planning/rcd025-20261110`. The integrator did not check that commit against the four things T-062 lists. Whether its question sets apply to procurement is T-063's job; R-042 stays | S8 / SD-005: "3 yes" | C-009, R-009, R-043 | yes |

## Requirement traceability

Status values: `covered` (producer complete), `planned`, `blocked` (gate named).

| Spec ID | Producer task/output | Verifier/review evidence | Status |
|---|---|---|---|
| G-001 | T-034.x, T-032, T-033, T-036, T-038, T-039 | T-042 | blocked (T-060, Q-024, Q-038) |
| G-002 | T-014 | T-049 | blocked (Q-001) |
| G-003 | T-019 | T-049 | planned |
| G-004 | T-001; T-021 | T-049 | covered / blocked (Q-005) |
| G-005 | T-051, T-041 | T-041 | planned |
| G-006 | — | — | blocked (Q-019): no producer until ruled |
| D-001 | T-014 | T-049 | blocked (Q-001, Q-004, Q-018, Q-019, Q-030/Q-031 residuals) |
| D-002 | T-001; T-014 (contract grain); T-021 | T-049 | covered / blocked |
| D-003 | T-002 | T-024 | covered |
| D-004 | T-002 (queue), T-017 (closing) | T-024 | planned |
| D-005 | T-016 | T-049 | planned |
| D-006 | T-003 (writer), T-035 (first archive) | T-041 | planned; the first archive is the Brazil PNCP run (SD-005), blocked on Q-041 |
| D-007 | T-012, T-053, T-067 (blocked record), T-068, T-028 | T-041 | blocked (T-028: Q-032) |
| D-008 | T-025, T-026, T-027 (of jev decisions) | PI gate on T-027 | blocked (Q-015, T-064) |
| D-009 | T-022, T-023, T-024, T-059 | PI gate on T-024 | blocked (strata need fan-out, T-060) |
| D-010 | T-006 (prepared), T-031, T-032, T-033 | PI gate | planned |
| D-011 | T-003, T-020, T-056 | T-049 | planned |
| D-012 | T-040 | T-049 | blocked (Q-019) |
| D-013 | T-051, T-041 | PI gate | planned |
| D-014 | T-008 (draft), T-037 | PI gate (Q-016) | planned |
| R-001, R-019 | T-013, T-014 | T-049 (A-001) | blocked (Q-001) |
| R-002, R-003, N-001-N-003 | Card boundaries | T-050 | covered |
| R-004 | T-001; T-021 | T-049 | covered / blocked |
| R-005, R-006 | T-001 (`coding.py`); T-013 (`proposed` vs §4.3) | T-049 (A-003) | blocked (Q-002) for tenders |
| R-007 | T-013 | T-049 (A-011) | blocked (Q-001, Q-003) |
| R-008, R-010 | T-001 (typing signals, retrieval) | T-027 | covered |
| R-009 | T-063, T-064 | T-027, T-049 | blocked (T-063 mapping approval, T-065) |
| R-042 | T-063 | PI gate | planned (T-063 ready) |
| R-043 | T-064, T-020 (versions in manifest) | T-041 | blocked (T-064) |
| R-044 | T-065 | PI | planned |
| R-045 | T-067 (record, guard, generated list; Uruguay record); T-034.x step 1 | PR review, the PI merges; T-042 | covered (T-067 complete; PR #210 merged 2026-12-13) |
| R-011 | T-003; T-035 | T-041 | blocked (Q-041; Q-007 for Uruguay) |
| R-012 | T-001, T-015, T-014 (Q-004 gate) | T-049 | planned; non-OCDS identity open (Q-031 residual), on the Brazil run's path |
| R-013-R-015, R-017 | T-002 | T-024 | covered |
| R-016 | T-002 (tiers 1/3 allowed, U-6 a); T-024 → PI threshold for tier 4 | PI | planned |
| R-018 | T-014 | T-049 (A-002) | blocked |
| R-020, R-024 | T-001; T-014 | T-049 | covered / blocked |
| R-025 | T-064 (evidence pass) | T-049 | blocked (T-064) |
| R-026 | T-014 | T-049 | blocked |
| R-021 | T-019, T-020, T-056 | T-049 | planned |
| R-022 | T-018 (main Stage 6 consolidation) | T-049 | blocked (T-064, Q-018, Q-032) |
| R-023 | T-001; T-020 | T-049 (A-011) | covered |
| R-027 | T-016 | T-049 | planned (Q-022 gate) |
| R-028, R-029 | T-034.x steps 1-2; T-012, T-053, T-067, T-068, T-028 | T-034.x review | planned |
| R-030 | T-029 | RA/PI approver | blocked (Q-038) |
| R-031 | T-001; T-021 | T-049 | covered |
| R-032 | T-001 | T-041 | covered |
| R-033 | T-020 (fetched + failed = read) | T-041 | planned |
| R-034 | T-001 (partial); T-020 (codebook/query version on records) | T-041 | planned |
| R-035 | Card defaults; T-036 v1.x gate | T-050 | covered |
| R-036 | T-039; T-067 (blocked sources join the manual group) | T-042 | blocked (Q-024) |
| R-037 | DEC-006, T-058, T-046 | T-046 | planned |
| R-038 | T-007; T-045; T-052 | T-046 | covered / blocked (Q-025) |
| R-039 | Defaults; CI | T-046 | covered |
| R-040 | T-023, T-026 | T-024, T-027 | blocked (via T-022/T-025) |
| R-041 | T-020 | T-049 | planned |
| A-001-A-003 | T-049 | PI | blocked (via T-014) |
| A-004 | T-020, T-035 | T-041 | planned; T-035 waits on Q-041 (SD-005) |
| A-005 | T-034.x, T-053, T-068, T-038 | PI | planned |
| A-006 | T-031, T-032, T-033 | PI | planned |
| A-007 | T-027 | PI | blocked (Q-015, Q-020) |
| A-008 | T-024 | PI | blocked (via T-023) |
| A-009, A-010 | T-051, T-041 | PI | planned |
| A-011 | T-020 | T-049 | planned |
| A-012 | T-042 | PI | blocked (Q-024, Q-038) |
| C-001, C-002 | Defaults | T-046 | covered |
| C-003, C-004, C-005 | This plan; DEC-009; DEC-020 (one-off exception to C-004, T-067 only) | — | covered |
| C-006 | T-011 | PI | planned |
| C-007 | none while Uruguay ARCE is blocked (was T-035) | PI gate Q-007 | blocked |
| C-008 | Q-010 gate on T-019 (Uruguay), T-035, T-014 | — | blocked |
| N-004 | T-043, T-044 EXTERNAL | — | covered |
| N-005 | SUPERSEDED-BY:SD-002 | — | — |
| C-009 | T-062 (EXTERNAL; satisfied on the PI's word, SD-005) | PI | covered |
| N-006 | Defaults; T-040 | T-049 | covered |
| N-007 | T-014 (Q-017 gate) | T-049 | covered |
| N-008 | T-027 | PI | covered |

## Card defaults (every card inherits)

- **Spec version:** `SPEC.md`, the current locked version (v006 once SD-005 is re-locked). Each handoff carries the locked version.
- **Persona/role:**
  - RA tasks: the named RA, through the RA harness (`paci-research-lab/ra-ai-os`), with its agent under `procurement/CLAUDE.md` (RC).
  - PI tasks: Simone.
  - Integrator tasks: the integrator session (DEC-009).
- **Tools:** git and GitHub (`simonepaciphd/G3O`, public), Python 3.11/3.12 with `procurement/requirements.txt`, and pytest. Drive is used for data, outputs and logs (access granted, U-8).
- **Skills/protocols:** RC, PC. Read-only references: ES (`PP\docs\procurement-extension-spec.md`) and CB (`PP\docs\genai-procurement-codebook.md`).
- **Working directory and paths:**
  - Work in the RA's clone of `simonepaciphd/G3O`, on the card's branch.
  - Every run passes absolute Drive paths for `--master`, `--ledger`, `--out-dir` and `--cache-dir` (DEC-011).
- **Collision control:**
  - Read scope is the whole repo.
  - The write claim is only the card's paths.
  - `procurement/pipeline/core/` has one owner, the core RA, Asenat (DEC-015 rev.). Because she also writes the country branches, each session is either core or country work, never both (chunking trigger).
  - All merges to `procurement/main` go through the integrator, by PR (DEC-006).
- **Fixed decisions:** as listed above. Q-021 is resolved by SD-002; no card changes the classification design except through the main-pipeline dependency (T-062) and a PI-approved mapping (T-063).
- **Spec-change reporting (DEC-010):**
  - Report by email to Simone; she forwards to the integrator.
  - Report when: source data contradicts a spec rule; a rule is ambiguous on a real record; a new constraint appears (terms, blocking, cost, credentials); or output would deviate from an acceptance test.
  - Stop boundary: no output that depends on the contested rule is written or staged.
  - Safe continuation: tests, fixtures, independent sources.
  - Forbidden: editing `SPEC.md`, `RESOURCES.md`, `PLAN.md` or `CHANGELOG.md`.
- **Return report:** by email to Simone (DEC-010). It lists changed files, each check with its evidence, failures, blockers, unresolved decisions, and the proposed status (`verified` or `blocked`). Only the integrator marks a task `complete`, after Simone approves.
- **Failure and rollback:** revert the branch commit. Archived Drive outputs are never overwritten; a rerun writes a new run folder.
- **Chunking trigger:** split the task when it spans more than one session, mixes core and country writes, or puts a long-running action after a build.

## Task graph

### Completed or verified work (ruling 2a)

| Task | Status | Delivered | Evidence | Acceptance IDs |
|---|---|---|---|---|
| T-001 | complete | Staging core: term search and deterministic classifier (LLM stub raises); one record per award/lot; item rules R1-R5, R8; coding rules; extension builder; 4 schema-validated tables | RS-029-RS-033; 105 tests pass at `cee79b2` (reviewer re-run 2026-10-27); CI green | — |
| T-002 | complete | Matcher tiers 0/1/3/4/5, ledger, duplicate flag, subnational corroboration. **Tier-1 and tier-3 deterministic auto-accept** (`matcher.py:316,335`), allowed by U-6 a; tier 4 goes to review | RS-032; 21 matcher tests; replay queue 132 rows / 48 buyers | — |
| T-003 | complete | Unverified guard, window, cache write, retries, failure records, manifest writer | RS-028, RS-034; manifest test | — |
| T-004 | complete | Uruguay ARCE adapter + 101 real fixtures | RS-034, RS-038; `test_arce_adapter.py` | — |
| T-005 | complete | n=100 diagnostic, reconciliation, offline replay | RS-045-RS-047 | — |
| T-006 | verified (preparation) | OCDS-API 5+5 checkpoint package, built before R1-R8 and the migration; no code version | RS-043, RS-044 | presented in T-031 |
| T-007 | complete | Migration to git; OS-independent fingerprint; CI; repo manual | `55fe353`, `8b4e211`, `cee79b2` | — |
| T-008 | verified (draft) | Draft interface v0.1, Uruguay run protocol, validation protocol | RS-011-RS-013 | signed in T-037 / Q-016 |
| T-009 | verified-pending | Brazil PNCP adapter + 5-record sample. **Check owed:** open RS-035 and RS-042, add one fixture test. Brazil is assigned to Asenat (SD-005); the owed check is the first step of T-038 | RS-035 (LISTED), RS-042; no PNCP test (`grep pncp tests/`) | — |

### Summary of new tasks

| Task | Status | Requires (edges) | Enables | Write claim | Researcher gates | Acceptance IDs |
|---|---|---|---|---|---|---|
| T-011 | complete (SD-003: Ainhoa half dropped) | — | T-012, T-053 and the core cards | `procurement/italy` push | — | — |
| T-012 | complete (PR #208 merged 2026-12-13 as `52adeaa`) | T-011 | T-036 | Italy config row | — | — |
| T-013 | blocked | T-061 | T-014 | `contract.py`, `coding.py`, `docs/reference/`, `cli.py` (`contract_version` field), tests | Q-001, Q-002, Q-003 | A-001 (part) |
| T-014 | blocked | T-013, T-015, T-016, T-017, T-018, T-019, T-064, T-061 | T-049, T-040 | `contract_rows.py`, `cli.py` export, tests | Q-001, Q-004, Q-017, Q-019, Q-026, Q-030/Q-031 residuals, Q-010 (Uruguay), first-sample PI checkpoint | A-001-A-003 |
| T-015 | ready (packet issued 2026-12-13, on `procurement/main`; released by T-052) | T-011, T-061 | T-014, T-038 | `standardize.py` (flag), tests | — | — |
| T-016 | pending | T-011, T-061 | T-017, T-014 | relevance schema, `store.py`, `models.py`, `cli.py` subcommand, tests | CB §8 field check; Q-022 | — |
| T-017 | pending | T-016 | T-019, T-014 | `store.py`, `matcher.py`, `cli.py` subcommand, tests | Q-011 (completion gate) | A-002 (part) |
| T-018 | blocked | T-016, T-017, T-064, T-061 | T-014 | procurement wiring of main Stage 6 consolidation, tests | Q-018, Q-032 residual | — |
| T-019 | pending | T-017, T-052 | T-020, T-014, T-035 | absence schema + `absence.py`, `store.py` (table), tests, linked fixture | Q-030 residual (extension rows); Q-010 (Uruguay output) | — |
| T-020 | pending | T-019, T-056 | T-035 | `cli.py` manifest, `base.py` RunReport, record schema (version fields), tests | Q-039 (multi-language) | A-004, A-011 |
| T-021 | blocked | T-061 | — | extension schema, `standardize.py`, tests | Q-005 | — |
| T-022 | ready | T-061 | T-023, T-059 | Drive validation files | PI approves design | — |
| T-023 | blocked | T-022, T-034.x (≥1 non-Latin + ≥2 more countries) | T-024 | labels | coder assignment | — |
| T-024 | pending | T-023, T-061 | — | report + `procurement/tools/matcher_validation.py` | Q-009b, Q-020 | A-008 |
| T-025 | blocked | T-061, T-064 | T-026 | classification frame | Q-015 | — |
| T-026 | pending | T-025 | T-027 | labels | coder assignment | — |
| T-027 | pending | T-026, T-061 | — | report + `procurement/tools/classification_validation.py` | Q-020 | A-007 |
| T-028 | blocked | T-061 | T-034.x, T-041 | documentation template | Q-032 residual | — |
| T-029 | blocked | T-028, T-061 | T-034.x, T-035 | procedure | Q-038 residuals | — |
| T-031 | ready | T-061 | T-034.x (OCDS-API) | presentation only | Q-009a | A-006 |
| T-032 | blocked | — | T-034.x (bulk) | bulk adapter (country branch) | PI picks first bulk source; R-045 applies (was Q-023) | A-005, A-006 |
| T-033 | blocked | — | T-034.x (scrape) | scrape adapter | PI picks first scrape source; R-045 applies (was Q-023) | A-005, A-006 |
| T-034.x | blocked; Uruguay deferred (SD-003), its source recorded as blocked (SD-004) | mode checkpoint; T-028, T-029 | T-023, T-042 | per-source paths | owner (T-060); R-045 at step 1 (was Q-023); window | A-005 |
| T-035 | blocked (Brazil PNCP run, SD-005) | T-019, T-020, T-047, T-029, T-064, T-065, T-068, T-038 | T-041 | Drive run folder | Q-041; Q-031 residual (staged-only until ruled); Q-038; PI go above 24 h | A-004 |
| T-036 | blocked | T-012, T-044 | — | Italy adapter, row, tests | Q-014; R-045 applies (was Q-023); Asenat adopts query set v1.x with `it` terms (A3, DEC-017) | A-005 |
| T-037 | complete (review, SD-003); edits applied (2026-11-09, 2026-12-13) | — | — | `PP\docs\adapter-output-interface.md`: the eight accepted edits | Q-016 (v1.0) | — |
| T-038 | pending (Asenat; revised by SD-005) | T-068, T-015; the T-009 check first | T-035 | PNCP adapter, Brazil config row, fixtures, tests (`procurement/brazil`) | Q-041 (final window and record types); Q-031 residual noted | A-005 |
| T-039 | blocked | — | T-042 | — | Q-024 | — |
| T-040 | blocked | T-014, T-061 | T-049 | consolidation module | Q-019, Q-030/Q-031 residuals | — |
| T-041 | pending | T-035, T-051, T-028 | — | reproduction folder | reproducer assignment; comparison field set (A2); Q-041 (through T-035) | A-009, A-010 |
| T-042 | blocked | T-034.x, T-039, T-067 (blocked list) | — | coverage table | Q-024, Q-038 (iii); status vocabulary | A-012 |
| T-043 | deferred (multilingual subproject frozen, SD-003) | — | — | none here | — | — |
| T-044 | ready (T-012 complete, SD-005; packet issued 2026-12-13) | T-012 | T-036 | Italian terms in a new versioned query set (`config/genai_queries.yaml` v1.x) | — (Asenat decides, DEC-017) | — |
| T-045 | blocked | T-052 | — | Drive archive move | Q-025 | — |
| T-046 | pending (per merge) | T-058 | — | merges | — | — |
| T-047 | complete (verified 2026-12-13) | T-061 | T-035 | Drive note | — | — |
| T-048 | ready | T-061 | — | Drive roadmap, log | — | — |
| T-049 | pending | T-014 | — | verification files | — | A-001-A-003, A-011 |
| T-050 | pending (per wave) | — | — | audit note | — | — |
| T-051 | pending (core lane, after T-056) | T-011, T-061 | T-041 | `base.py`, `cli.py` (`--from-cache`), ARCE adapter read path, tests | comparison field set (A2) | A-009, A-010 |
| T-052 | complete (PR #196, verified 2026-12-13) | T-011, T-061 | T-019, T-045 | `procurement/tools/replay.py` or `tests/test_replay_ury.py` | — | — |
| T-053 | closed as blocked (SD-004; the T-067 record was merged 2026-12-13) | T-011, T-067 | — | none after SD-004 (the Uruguay record is written by T-067) | — | A-005 |
| T-054 | pending (on each ruling) | — | the unblocked cards | `SPEC.md`, `PLAN.md`, `CHANGELOG.md` (integrator only) | Simone approves each | — |
| T-055 | pending (end) | all executed tasks | — | `Spec-Reconciliation.md` | Simone | — |
| T-056 | pending (core lane, after T-015) | T-011 | T-020 | `config/sources.yaml` `languages` field (+ `sources.example.yaml`) | Q-039 | — |
| T-057 | superseded (Superseded-by: T-064) | — | — | — | — | — |
| T-058 | ready | — | T-046 | repo branch-protection setting | — | — |
| T-059 | pending | T-022, T-061 | T-023 | `PP\docs\classification-validation-protocol.md` §B | PI approves amendment | — |
| T-060 | blocked (deferred) | Italy settled (T-036) | T-034.x owners | — | PI assigns (U-8) | — |
| T-061 | complete (SD-003: Asenat Mantovani) | — | every core-RA card | — | — | — |
| T-062 | complete (EXTERNAL; satisfied on the PI's word, 2026-12-13, SD-005) | — | T-063, T-064, T-018 | none here (main G3O pipeline) | — | — |
| T-063 | ready (T-062 satisfied, SD-005; packet issued 2026-12-13) | T-062, T-061 | T-064 | question-set mapping doc + procurement extension question set + codebook version | PI approves the mapping (R-042) | — |
| T-064 | blocked | T-063, T-065, T-061 | T-014, T-018, T-035, T-025 | `pipeline/core/classify_jev.py` (wiring), deterministic-override layer, evidence pass, tests, `requirements.txt` | golden-test sign-off; spending ceiling (T-065) | — |
| T-065 | ready | — | T-064, T-035 | none (PI: key in environment, ceilings) | PI sets ceilings (R-044) | — |
| T-066 | deferred (SD-003) | real ANAC payloads (T-036 smoke run; Q-014) | T-036 | `pipeline/core/standardize.py` OCDS paths, fixtures, tests | Asenat's mapping of `procurementMethodDetails` | — |
| T-067 | complete (PR #210 merged 2026-12-13 as `b6888be`; SD-004; integrator session with subagents, DEC-020; no independent review ran) | — | T-053 (closing evidence), T-042 (blocked list) | `config/sources.yaml` (`blocked` field; Uruguay row), loader, CLI and guard files, tests, `sources.example.yaml` | the PI merges the PR | A-012 (part: blocked with reason) |
| T-068 | ready (Asenat; SD-005; packet issued 2026-12-13) | — | T-038, T-035 | Brazil config row note | — (a block found here reopens DEC-008, R-045) | A-005 |

## Task cards

Only what differs from the defaults is stated. The cards of Plan-Draft v001-draft.1 are superseded by these.

### T-011 — Give both RAs working access and land Asenat's commit
- **Status:** complete (SD-003). Verified 2026-11-04 by the integrator: `781cf0c` is an ancestor of `origin/procurement/italy`; CI green (run 40595373998); `AsenatMantovani` is a collaborator; Asenat confirmed by email that the master folder opens. Ainhoa's half is dropped: she is out of the project (S6). Type: operate. Priority: critical-path.
- **Spec refs:** C-006, R-038, D-007. **Decision refs:** RQ-002 a, U-8.
- **Objective:**
  - Both RAs can push their branches.
  - Both have Drive access: read on `inputs\G3O_Institution_Master\data_final\`, write on the procurement subproject.
  - 781cf0c is on `origin/procurement/italy`.
  - Asenat's non-code Italy material is on Drive.
- **Inputs:**
  - invite 339864628 (pending);
  - Ainhoa's GitHub login (unknown);
  - 781cf0c (on Asenat's machine);
  - the PI's email to Asenat (draft held by Simone).
- **Owner:** PI (invites, Drive sharing), Asenat (push, upload), Ainhoa (accept; Uruguay only, SD-001).
- **Researcher gates:** Ainhoa's availability and login, for the Uruguay tasks only (Q-037 residual). Resolved by SD-003: Ainhoa is out of the project.
- **Write claim:** the `procurement/italy` push (Asenat).
- **Self-checks:**
  - `git fetch origin procurement/italy && git merge-base --is-ancestor 781cf0c origin/procurement/italy` succeeds;
  - CI green on that push;
  - `gh api repos/simonepaciphd/G3O/collaborators` lists both;
  - both RAs can open the master folder.
- **Done:** all four checks pass, recorded in `PP\interaction-log.csv`.

### T-012 — Record the Italy ANAC findings in the Italy config row
- **Status:** complete (SD-005). PR #208 was merged 2026-12-13 as `52adeaa`. Type: document. Priority: required.
- **Status note (2026-12-13):** verified by the integrator. Commits `781cf0c` and `13cd340` are on `procurement/italy`; the diff is one row; the YAML loads and `python -m pipeline.cli sources` lists the row; the five named evidence screenshots exist; CI is green on `13cd340`; the note does not contradict the log row of 2026-10-26. Q-014 and Q-023 are left open. Merge PR #208 was opened 2026-12-13. Noted: the swagger `GET /keys` endpoint is not in the note and bears on Q-014.
- **Status note (SD-004):** Q-023 is resolved by SD-004. Italy is not marked blocked (S7, 2 b); Q-014 stays open.
- **Spec refs:** D-007, R-029, Q-014.
- **Requires:** T-011.
- **Objective:** the terms, robots and blocking findings are in `verification_note` of `ita_anac_bdncp_open_data_ocds`, with evidence. `verification_status` is unchanged (R-030, T-029).
- **Status note (SD-003):** released by T-011. Asenat reports that `781cf0c` already carries the findings; T-012 checks that against the card and closes, or adds what is missing.
- **Owner:** Asenat (`procurement/italy`).
- **Write claim:** that row only.
- **Self-checks:**
  - YAML loads;
  - `python -m pipeline.cli sources` lists the row;
  - CI green.
- **Review:** integrator compares the note with the LOG row of 2026-10-26.
- **Excluded:** live API or portal requests (Q-014).

### T-013 — Re-pin the contract mirror to the version of record
- **Status:** blocked, BLOCKED-SPEC (Q-001, Q-002, Q-003). Type: migrate. Priority: critical-path.
- **Spec refs:** R-001, R-006, R-007, R-019, C-001.
- **Objective:**
  - `contract.py` matches the PI-ruled version, and a new reference snapshot is added (the v2.0 snapshot is kept).
  - `cannot_type` codes `activity_type: unknown` when that version admits it (Q-032 b).
  - Tenders follow the Q-002 ruling.
  - The manifest gains a `contract_version` field.
- **Owner:** core RA (Asenat Mantovani, SD-003), on `procurement/main`.
- **Write claim:**
  - `pipeline/core/contract.py`;
  - `pipeline/core/coding.py`;
  - `docs/reference/output_contract_v<X>.SNAPSHOT.md` + README;
  - `pipeline/cli.py` (the `contract_version` field only);
  - `tests/test_core.py`.
- **Self-checks:**
  - a test asserts every vocab member equals the snapshot's enum tables;
  - snapshot sha256 recorded in its README;
  - manifest test asserts `contract_version`;
  - CI green.
- **Acceptance:** A-001 (part).
- **Done:** merged to main by PR.

### T-014 — Map staged records to contract rows
- **Status:** blocked, BLOCKED-SPEC. Type: build. Priority: critical-path.
- **Gates:**
  - Q-001;
  - Q-004 (`vendor: multiple`);
  - Q-017 (`background_only` is never emitted unless ruled);
  - Q-019 (landing form);
  - Q-026 (link validity at the next master build);
  - Q-030 residual (extension rows for absence);
  - Q-031 residual (D-002 join, non-OCDS key);
  - Q-010 (Uruguay yield);
  - PI checkpoint on the first mapped sample.
- **Spec refs:** D-001, D-002, G-002, R-001, R-005-R-007, R-012, R-018-R-020, R-024-R-026, N-007.
- **Requires:** T-013, T-015, T-016, T-017, T-018, T-019, T-064.
- **Objective:**
  - Produce CT §3.2 columns at the triple grain.
  - Use one activity per `ocds_ocid` with the higher-evidence stage.
  - Use accepted decisions (T-016), resolved links (T-017) and aggregation (T-018).
  - Absence rows come only from the absence table (DEC-012).
  - Decisions come from jev with deterministic procurement overrides; evidence text and English snippets come from the gpt-5-nano pass (T-064).
  - Drop `internal_*` flags (R-026).
  - No row without a resolved institution, no `null`.
  - Also produce D-002 at contract grain.
- **Owner:** core RA (Asenat Mantovani, SD-003), on `procurement/main`.
- **Write claim:** `pipeline/core/contract_rows.py`, `pipeline/cli.py` (`export --contract`), tests.
- **Self-checks:**
  - validation against the T-013 snapshot gives 0 violations and 0 `null`;
  - every uid resolves in the ledger;
  - no `production`;
  - tender-only rows are `proposed` (per Q-002);
  - the institution value is constant per institution;
  - no `internal_*` flag in the output;
  - every D-001 row has its D-002 join.
- **Acceptance:** A-001, A-002, A-003.

### T-015 — Make activity identity safe for every source
- **Status:** ready (released by T-052). Type: build. Priority: required (off the critical path).
- **Status note (2026-12-13):** packet `procurement/planning/handoffs/T-015.md` issued 2026-12-13, released by T-052. The packet is on `procurement/main` (PR #209, merged 2026-12-13).
- **Spec refs:** R-012. **Decision refs:** DEC-003 (rev.).
- **Requires:** T-011.
- **Objective:**
  - Tests assert that records of one OCID share `ocds_ocid`.
  - Non-OCDS records get an empty key plus `internal_activity_key_missing`.
  - Nothing raises.
- **Owner:** core RA (Asenat Mantovani, SD-003), on `procurement/main`.
- **Write claim:** `pipeline/core/standardize.py` (flag only), `tests/test_core.py`.
- **Self-checks:**
  - the multi-lot fixture (4 synthetic JSON fixtures in `tests/fixtures/_ocds_sample/`) gives n records sharing one `ocds_ocid`;
  - the 101 Uruguay fixtures all carry `ocds_ocid`;
  - a PNCP-shaped record stages with the flag.

### T-016 — Build the relevance review decision record
- **Status:** pending. Type: build.
- **Spec refs:** D-005, R-027.
- **Requires:** T-011.
- **Objective:** a persisted, schema-validated table of human relevance decisions (CB §8 fields), keyed to `record_id`, loaded from a reviewer CSV.
- **Owner:** core RA (Asenat Mantovani, SD-003), on `procurement/main`.
- **Gates:**
  - PI confirms the field list against CB §8;
  - Q-022 (the "uncertainty band" for routing; until ruled, CB §8 triggers only).
- **Write claim:** `config/schema/relevance_review.schema.json`, `store.py`, `models.py`, `cli.py` (subcommand), tests.
- **Self-checks:**
  - missing reviewer or timestamp is rejected;
  - reviewer CSV → table → export round trip is lossless;
  - a decided record leaves the pending list.

### T-017 — Close institution review rows
- **Status:** pending. Type: build.
- **Spec refs:** D-004, R-017.
- **Requires:** T-016 (`store.py`).
- **Objective:**
  - Confirming a candidate writes a resolved link with reviewer and time.
  - Rejecting closes the row with no link.
  - A uid absent from the ledger is refused.
- **Owner:** core RA (Asenat Mantovani, SD-003), on `procurement/main`.
- **Completion gate:** Q-011 ("Intendencia de X" normalization stays a PI question; no normalization is added here).
- **Write claim:** `store.py`, `matcher.py`, `cli.py` (subcommand), tests.
- **Self-checks:** confirm → link with `match_method` reviewed; reject → no link; a non-ledger uid is refused (A-002).

### T-018 — Aggregate `has_genai_activity` per institution (revised, SD-002)
- **Status:** blocked (T-064; Q-018, Q-032 residual). Type: integrate. Priority: critical-path.
- **Spec refs:** R-022, R-043, D-001.
- **Requires:** T-016, T-017, T-064.
- **Objective:** run the main pipeline's Stage 6 jev consolidation on procurement rows (near-duplicate grouping, conflict resolution, one institution-level value), called as a shared dependency.
- **Owner:** core RA (Asenat Mantovani, SD-003), on `procurement/main`.
- **Write claim:** the procurement wiring module for Stage 6 (`pipeline/core/consolidate.py`), tests.
- **Self-checks:**
  - one value per institution;
  - one rejected record never yields `no`;
  - `not_assessable` handled per the ruling.

### T-019 — Emit negative-evidence rows per institution × repository × window
- **Status:** pending. Type: build. Priority: critical-path.
- **Spec refs:** R-021, SC-03, G-003, Q-029 b, Q-030 b. **Decision refs:** DEC-012.
- **Requires:** T-017 (resolved links), T-052 (repo replay).
- **Objective:**
  - A separate `absence` table, keyed (`institution_uid`, `source_id`, window start/end).
  - One row per institution with searched, text-bearing records and no GenAI evidence, whatever the source's language.
  - Per-record `confirms_absence` is unchanged.
  - No extension rows (Q-030 residual).
- **Owner:** core RA (Asenat Mantovani, SD-003), on `procurement/main`.
- **Gates:**
  - Q-030 residual (extension only);
  - Q-010 before any Uruguay absence output is reported.
- **Write claim:** `config/schema/absence.schema.json`, `pipeline/core/absence.py`, `store.py` (table registration), tests, `tests/fixtures/_absence_linked/` (synthetic, resolved links).
- **Self-checks:**
  - on the synthetic linked fixture, rows equal the distinct (institution, source, window) cells with no positive record;
  - `not_assessable` never yields a row;
  - on the repo replay (T-052), 0 rows, because 0 links: expected and stated.

### T-020 — Report language coverage, accounting and QC per run
- **Status:** pending. Type: build.
- **Spec refs:** D-011, R-021, R-033, R-034, R-041, A-004, A-011.
- **Requires:** T-019, T-056.
- **Objective:** the manifest and run report state:
  - each source's language-coverage status against query set v1.0, from T-056;
  - the counts yes / unclear / no / not-assessable / cannot-type / review / linked / absence rows / failures;
  - the reconciliation fetched + failed = items read;
  - the codebook and query-set version on each record;
  - the shared main-pipeline code version, jev model version and question-set version (R-043, SD-002);
  - the UP §6 QC booleans (reported, not enforced, until Q-016).
- **Owner:** core RA (Asenat Mantovani, SD-003), on `procurement/main`.
- **Gate:** Q-039 (multi-language counting). Until ruled, list the languages per source and mark the status "mixed".
- **Write claim:** `cli.py` (`write_manifest`), `base.py` (RunReport), `config/schema/procurement_record.schema.json` (version fields), tests.
- **Self-checks:**
  - `language_coverage` is present per source;
  - the counts reconcile;
  - an Italian-only source shows "not covered".

### T-021 — Add the item-level money fields
- **Status:** blocked (Q-005). Unchanged from the draft.

### T-022 — Design the stratified matcher validation sample
- **Status:** ready (T-061 ruled, SD-003). Type: spike (one design). Priority: required.
- **Status note (2026-12-13):** the design was returned 2026-11-09 (`PP\outputs\validation\matcher_sample_frame_2026-11-09.csv`, `PP\agent-workspace\2026-11-09-VP-B-amendment-PROPOSAL.md`). The integrator checked it against the card on 2026-12-13. It awaits the PI's design approval (decisions D1 to D7 in the proposal). No return email was sent.
- **Spec refs:** D-009, R-016, Q-036 a.
- **Objective:**
  - A sample frame stratified as ES §5 requires.
  - A per-stratum shortfall table (today only Uruguay, Latin script, 48 buyers).
  - A VP §B amendment proposal.
- **Owner:** core RA (Asenat Mantovani, SD-003), Drive.
- **Gate:** PI approves the design and the amendment.
- **Write claim:** `PP\outputs\validation\matcher_sample_frame_<date>.csv`, `PP\agent-workspace\<date>-VP-B-amendment-PROPOSAL.md`.
- **Self-checks:** strata table; seed recorded; no duplicate buyers.

### T-023 — Label the matcher sample blind (two coders)
- **Status:** blocked. Type: verify.
- **Requires:** T-022, T-059, and fan-out data covering ≥1 non-Latin-script source and ≥2 more countries (T-034.x).
- **Owner:** coders, assigned by the PI.
- **Self-checks:** two labels per buyer; the score is hidden from coders; a disagreement log.

### T-024 — Report matcher validation
- **Status:** pending. Type: verify.
- **Requires:** T-023.
- **Objective:** precision and recall per tier, including tiers 1 and 3; a tier-4 precision-vs-score curve per stratum.
- **Owner:** core RA (Asenat Mantovani, SD-003).
- **Write claim:** `PP\outputs\validation\matcher_validation_<date>.md`, `procurement/tools/matcher_validation.py` (main).
- **Gates:** Q-009b and Q-020. The PI sets the tier-4 threshold or none.
- **Self-checks:** the script reruns to identical numbers; CIs stated.
- **Done:** report filed; ruling sent to the integrator (T-054).

### T-025, T-026, T-027 — Classification validation
- As in the draft, with these changes:
  - T-026 has a coder-assignment gate.
  - T-027's script is `procurement/tools/classification_validation.py`.
  - T-027 is done when the report is filed and the ruling is sent to the integrator.
- T-025 is blocked on Q-015.

### T-028 — Create the per-source documentation surface
- **Status:** blocked (Q-032 residual: `docs/sources/` vs `verification_note`; `notes_RA_Lee` is stale, RQ-006).
- **Enables:** T-034.x, T-041.
- **Note (SD-004):** a `blocked` record sits on the source's config row whatever Q-032 decides (R-045, 3 a).

### T-029 — Write the source verification procedure
- **Status:** blocked (Q-038 residuals).
- **Requires:** T-028.
- **Objective:** a procedure implementing the PI criterion: an end-to-end run on the source with output checked to conform; approver RA or PI.
- **Note (SD-004):** a source recorded as blocked has no end-to-end run, so it cannot become verified (R-030, R-045).

### T-031 — Present the OCDS-API checkpoint package to the PI
- **Status:** ready (T-061 ruled, SD-003). Type: verify. Priority: critical-path (gates OCDS-API fan-out).
- **Status note (2026-12-13):** the project log (2026-11-09) says Asenat emailed the checkpoint package. The integrator could not locate the email or a copy on 2026-12-13. Q-009a is still open.
- **Spec refs:** D-010, A-006, Q-009a. **Decision refs:** U-5 a.
- **Objective:**
  - Present the 2026-08-29 package, labelled as **historical: pre-R1-R8 code, no recorded version**.
  - Present it alongside the n=100 replay (RS-047), which used code `398167e2…` = `55fe353`.
  - State that the Uruguay sample was replaced (board #82).
- **Owner:** core RA (Asenat Mantovani, SD-003). The baseline fallback (integrator prepares it) is no longer needed.
- **Write claim:** none (an email or board comment to Simone).
- **Gate:** Q-009a.
- **Self-checks:** every number in the presentation cites its file (RS-043, RS-044, RS-047).
- **Done:** ruling sent to the integrator (T-054).

### T-032, T-033 — First bulk and first scrape source
- **Status:** blocked. The PI picks the first source per mode (PC: sources are the PI's); R-045 applies: a source found to forbid or block automation is recorded as blocked and not run (was Q-023).
- Otherwise as in the draft. Owners: deferred with T-060, unless the PI assigns earlier.

### T-034.x — Per-source fan-out (template)
- **Status:** blocked until the source's access-mode checkpoint is signed (T-031, T-032, T-033).
- **Requires:** T-028, T-029.
- **Steps:**
  1. Record terms and robots. If the terms forbid automation or the source blocks automated requests, record it as blocked and stop: the source moves to the manual group (R-045).
  2. Smoke run of 5, archived.
  3. Adapter, reusing the OCDS core for the 65 `is_ocds` sources.
  4. Bounded probe.
  5. Request verification (T-029).
  6. Full run.
- **Owners:**
  - Uruguay: deferred (SD-003: Ainhoa out of the project); the source is recorded as blocked (SD-004), and T-035 is now the Brazil run (SD-005);
  - Italy: Asenat (T-036);
  - Brazil: Asenat (SD-005, DEC-021), through T-068, T-038 and T-035;
  - all others: **deferred until Italy is settled (T-060, U-8)**.

### T-035 — Brazil PNCP full run (first documented archive)
- **Status:** blocked (Q-041; Q-038 through T-029; T-068, T-038, T-019, T-020, T-064, T-065). Type: operate. Priority: critical-path.
- **Status note (SD-005, 2026-12-13):** re-scoped from the Uruguay full run, keeping its ID. Q-040 is resolved: the first documented run is Brazil PNCP (DEC-008 rev.). The Uruguay-only gates no longer apply to this card: Q-006, Q-007, Q-008, Q-010 and T-053. The run protocol draft (UP) was written for Uruguay; its PNCP traversal is not written anywhere yet and belongs to T-038.
- **Status note (SD-004, 2026-12-13):** Uruguay ARCE is recorded as blocked and is in the manual group (R-045, R-036), so this run cannot run as an automated run. The card is not re-scoped and no other source is chosen here. Which source is the first documented run, or whether the Uruguay feed is re-tested first (only robots.txt was tested on 2026-11-09), is the PI's (Q-040). Offline work on the committed Uruguay fixtures is not affected. Kept as history; superseded by the SD-005 note above.
- **Spec refs:** D-006, D-011, R-011, R-028, R-030, R-045.
- **Requires:** T-019, T-020, T-047, T-029, T-064, T-065, T-068, T-038.
- **Outputs:** `PP\outputs\runs\<run_id>\` (manifest, staging, report); cache under `PP\data_cache\` (absolute paths, DEC-011).
- **Owner:** Asenat (SD-005, DEC-021).
- **Gates:**
  - Q-041: the window, the run size, and which PNCP record types and modalities the run reads;
  - Q-031 residual (non-OCDS activity identity): still open, and now on this run's path. Until it is ruled, PNCP records stage with an empty activity key and the `internal_activity_key_missing` flag (DEC-003 rev., T-015), and the run yields no activity or contract rows;
  - T-068: the terms, robots and rate limits are recorded and the source is not recorded as blocked. If it is, R-045 applies and the first-run question reopens;
  - R-030: the source is `unverified_snapshot`. A full run needs the verification of T-029 (Q-038 residuals); until then only a bounded probe;
  - a spending ceiling (T-065); smoke run of 5 first; PI go for any run longer than 24 h.
- **Checkpoint:** confirming Brazil as the first full run does not sign the API-mode checkpoint (A-006). Q-009a stays open (reading shown before the SD-005 lock).
- **Self-checks:**
  - all A-004 QC booleans true;
  - fetched + failed = items read;
  - manifest `code_sha256` equals the T-047 value recorded for the commit the run used;
  - `not_assessable` reported separately.

### T-036 — Italy ANAC adapter and run
- **Status:** blocked (T-044; Q-014).
- **Added gate (A3, revised by SD-003):** Asenat adopts query set v1.x with `it` terms, drafted by her in T-044, as a versioned query set (R-010, R-035, DEC-017). The multilingual subproject is frozen.
- **No circumvention (SC-11, S6 item 3):** a browser-style User-Agent is never used to get past ANAC's firewall or any other block.
- **Blocked-source rule (R-045, SD-004):** Italy is not marked blocked (S7, 2 b). It stays automated until a live test of the API host, which needs the Q-014 ruling. If that test finds a block, the source is recorded as blocked and not run.
- **Owner:** Asenat (`procurement/italy`). Otherwise as in the draft.

### T-037 — Review the adapter interface draft
- **Status:** complete (review accepted by the PI, SD-003, S6 item 2). Type: verify. Return: Asenat's email of 2026-11-04; every code citation re-checked by the integrator at `cee79b2`.
- **Objective:** Asenat reads interface v0.1 against the code and returns comments by email (DEC-010). The PI decides v1.0 (Q-016). The planned second review by the core RA lapses: the core RA is Asenat (SD-003).
- **Follow-up (released by SD-003):** Asenat applies her eight accepted wording edits to `PP\docs\adapter-output-interface.md`, keeps it at v0.1, and logs the edit (DEC-007).
- **Status note (2026-12-13):** Asenat applied the eight accepted edits on 2026-11-09 (her email of that date). Three further passages still used pre-SD-003 wording: Section 8 ("Both RAs need write access"), the branch model in Sections 1 and 7.1, and the opening line. The integrator updates them on 2026-12-13 on the PI's instruction in chat ("update them"). The document stays DRAFT v0.1; v1.0 remains Q-016.
- **Self-checks:** every §4 field exists in `procurement_record.schema.json`, or is listed as a discrepancy.

### T-038 — Widen the Brazil PNCP adapter from probe to full run (revised; SD-005)
- **Status:** pending (after T-068 and T-015). Type: build. Priority: critical-path. Was: blocked (Q-028; Q-031 residual), with no card of its own.
- **Spec refs:** G-001, D-006, D-007, R-012, R-028, R-030, R-037. **Decision refs:** DEC-008 (rev.), DEC-021, DEC-003 (rev.).
- **Requires:** T-068, T-015. The check owed under T-009 is its first step.
- **Objective:**
  - First, the check owed under T-009: open the adapter (RS-035) and the 5-record sample (RS-042), and add one fixture test.
  - Widen the adapter from a probe to a run over the window and record types the PI rules (Q-041). Today it reads the last 90 days, 3 modalities, 5 pages, tenders only.
  - Real PNCP payloads as fixtures, with tests. Retries, failure records and the cache work as for the ARCE adapter (T-003).
  - Once T-051 is merged, a cache read path for `--from-cache`, so the run can be reproduced (T-041).
  - Records stage with an empty activity key and the `internal_activity_key_missing` flag until the Q-031 residual is ruled (DEC-003 rev., T-015).
- **Owner:** Asenat, on `procurement/brazil` (a country branch; it never edits `pipeline/core/`, R-037).
- **Write claim:** the PNCP adapter, the Brazil row of `config/sources.yaml`, PNCP fixtures under `tests/fixtures/`, tests.
- **Gates:**
  - no request to PNCP before T-068 is recorded;
  - the source is `unverified_snapshot`, so only bounded probes (`--allow-unverified` with `--limit`, R-030);
  - Q-041 for the final window and record types. Fixtures and tests do not wait on it.
- **Self-checks:**
  - the fixture tests pass offline;
  - a bounded probe stages records, and fetched + failed = items read;
  - CI green.
- **Review:** integrator; PR to `procurement/main` (DEC-006).

### T-038 to T-040, T-042, T-043
- As in the draft, with the gate additions in the task graph. T-038 is revised by SD-005 and has its own card above. T-043 (non-English activity typing) is deferred: the multilingual subproject is frozen (SD-003).
- T-039 (SD-004): the manual group now also holds every source recorded as blocked (R-036, R-045). How manual collection works is not designed; it is open debt under Q-024, with the PI's direction attached there.
- T-042 (SD-004): the coverage table takes its blocked sources from the list generated by T-067.

### T-044 — Draft the Italian query terms (re-homed; SD-003)
- **Status:** ready (SD-005: T-012 is complete; packet issued 2026-12-13). Type: build. Was EXTERNAL (multilingual subproject).
- **Spec refs:** R-010, R-035, N-004, Q-012 (resolved). **Decision refs:** DEC-017.
- **Requires:** T-012.
- **Objective:** Italian terms added to the query set as a new version (`config/genai_queries.yaml` v1.x), with the reason for each term and the version bump recorded. No other language is added.
- **Owner:** Asenat. She decides the terms (S6 item 6).
- **Write claim:** `config/genai_queries.yaml` (new version; prior version archived), tests.
- **Self-checks:** the query loader reads the new version; existing es/fr/pt/en terms unchanged; the manifest records the query-set version.

### T-041 — Reproducibility rerun from a clean checkout
- **Status:** pending. Type: verify.
- **Requires:** T-035, T-051, T-028.
- **Objective:** a person other than the run's author, in the reproducer role, reruns a small sample from a clean clone in `--from-cache` mode (T-051), using only the source documentation and the archive.
- **Gates:** the PI assigns the reproducer; the PI signs the comparison field set (A2).
- **Self-checks:** a zero-diff report on the signed field set, or listed discrepancies.
- **Status note (SD-005):** waits on T-035, now the Brazil PNCP run, which is held on Q-041.

### T-045 — Archive the Drive code copy
- **Status:** blocked (Q-025).
- **Requires:** T-052.
- **Self-checks:**
  - the hash comparison shows Drive = `55fe353` before the move;
  - `grep -r "parents\[3\]\|PP.pipeline" PP\outputs` finds no live script that imports the Drive `pipeline`.

### T-046 — Integrate branches into main
- **Status:** pending (per merge).
- **Requires:** T-058.
- **Owner:** integrator session; Simone approves each merge.
- **Self-checks:**
  - CI green;
  - no change under `pipeline/core/` from a country branch;
  - no secrets.

### T-047 — Record the baseline code fingerprint
- **Status:** complete. Verified 2026-12-13 by the integrator. Type: document.
- **Status note (2026-12-13):** evidence is `PP\agent-workspace\2026-11-09-code-fingerprints.md`. The integrator recomputed the fingerprint from `cee79b2` on 2026-12-13 and got the same value (`23c64b74…dc85c`). No return email was sent for this card.
- **Objective:**
  - Compute `code_hash()` at `cee79b2` and record it with the commit.
  - Label `398167e2…` as `55fe353`.
  - Keep a hash ↔ commit table for later runs.
- **Owner:** core RA (Asenat Mantovani, SD-003) (Drive note `PP\agent-workspace\<date>-code-fingerprints.md`; log row).
- **Self-checks:** same hash on Windows and Linux.

### T-048 — Bring the roadmap and registry records in line
- **Status:** ready (T-061 ruled, SD-003). Otherwise unchanged from the draft. Owner: core RA (Asenat Mantovani, SD-003).

### T-049, T-050 — As in the draft.

### T-051 — Add a cache-replay mode (new; PF-002)
- **Status:** pending. Type: build. Priority: required.
- **Spec refs:** G-005, D-013, A-009, A-010.
- **Requires:** T-011.
- **Objective:**
  - `python -m pipeline.cli run --from-cache <dir>` reads archived raw payloads instead of fetching.
  - Output is identical on a defined comparison field set, which excludes run-time fields such as `fetched_at` and manifest timestamps.
- **Owner:** core RA (Asenat Mantovani, SD-003), on `procurement/main`.
- **Gate:** the PI signs the excluded-field list (A2).
- **Write claim:** `pipeline/core/base.py`, `pipeline/cli.py` (flag), the ARCE adapter read path, tests.
- **Self-checks:** two replays of the 101 Uruguay fixtures give identical values on the field set; no network call (test with networking disabled).
- **Note (SD-004):** not affected by the Uruguay block. Cache replay makes no live request; the T-067 guard refuses live runs only (R-045).

### T-052 — Port the n=100 replay into the repo (new; PF-003)
- **Status:** complete. Verified 2026-12-13 by the integrator. Type: migrate.
- **Status note (2026-12-13):** PR #196 merged 2026-11-19 as `f06e626`; it adds `procurement/tests/test_replay_ury.py`. CI run 42674795717 is green on Ubuntu and Windows, Python 3.11 and 3.12. Integrator re-run 2026-12-13: 3 passed. The test reproduces the RS-047 staging figures: 132 rows, 71 `confirms_absence`, 61 `not_assessable`, 0 yes/unclear, 48 buyers. Limits: the matching figures (0 linked, 132 in review) are not asserted, because the master is not in the repo. The test uses 100 of the 101 fixtures; it excludes `adjudicacion-1370285.json` by name, with the reason documented in the test.
- **Requires:** T-011.
- **Objective:** a repo test or tool reproduces the RS-047 numbers from the 101 fixtures with the branch's own code: 132 rows, 71 `confirms_absence`, 61 `not_assessable`.
- **Owner:** core RA (Asenat Mantovani, SD-003), on `procurement/main`.
- **Write claim:** `procurement/tests/test_replay_ury.py` (or `procurement/tools/replay.py`).
- **Self-checks:** the test imports `procurement/pipeline` (not Drive); its numbers match RS-047 or the differences are explained.

### T-053 — Record the Uruguay ARCE terms, robots and rate limits (new; PF-008)
- **Status:** closed as blocked (SD-004). The T-067 record for Uruguay was merged 2026-12-13 (PR #210, `b6888be`); that record is its evidence. It no longer joins at T-035, which is now the Brazil run (SD-005). Type: document.
- **Status note (2026-12-13):** on 2026-11-09 `http://www.comprasestatales.gub.uy/robots.txt` returned 403 Forbidden in Asenat's browser (screenshot in `PP\uruguay-source-check\`). The block was not circumvented. PI ruling in chat, 2026-12-13: "record and close as blocked (let's keep a good list for all countries marked as such -- they move to the part-manual group)". Asenat records the 403 as a fact in the Uruguay row note. The list of blocked sources and the part-manual group: pending spec delta.
- **Status note (SD-004, 2026-12-13):** Q-023 is resolved (DEC-019). The Uruguay record is carried by T-067: a `blocked` entry on the Uruguay row, written by the integrator session. This replaces the sentence above that Asenat records the 403 in the row note; she has nothing further to write for this card. The source is in the manual group (R-036). It is not circumvented.
- **Spec refs:** D-007, R-029, R-045, A-005.
- **Requires:** T-011; T-067 (the record).
- **Objective:** findings in the `ury_…arce…` row's `verification_note` (browser User-Agent requirement, terms, robots, rate limits), with evidence.
- **Owner:** Asenat (`procurement/uruguay`; SD-003, 1a; was Ainhoa).
- **Write claim:** none after SD-004 (the row's `blocked` record is written by T-067). Was: that row.
- **Excluded:** circumventing any block.
- **Self-checks:** YAML loads; CI green.

### T-054 — Propagate PI rulings (new; PF-001)
- **Status:** pending (fires on each ruling). Type: integrate.
- **Objective:** for each PI ruling:
  - record it in `SPEC.md` (pre-lock: change history; post-lock: a spec delta through `planning-spec-reconciliation-protocol.md`);
  - write `CHANGELOG.md`;
  - update card states in `PLAN.md`;
  - emit the released handoffs to `procurement/planning/handoffs/`.
- **Owner:** integrator session (DEC-009); Simone approves each change.
- **Write claim:** `SPEC.md`, `PLAN.md`, `CHANGELOG.md`, `handoffs/` (sole writer).
- **Self-checks:** every newly unblocked card lists the ruling that released it; the commit names the delta ID.

### T-055 — Reconcile the spec after execution (new; Stage 8)
- **Status:** pending (end of execution or abort). Type: verify.
- **Objective:** produce `Spec-Reconciliation.md` per `planning-spec-reconciliation-protocol.md`.
- **Owner:** integrator session; Simone approves.

### T-056 — Record each source's language(s) (new; PF-006, U-3 a)
- **Status:** pending. Type: document.
- **Requires:** T-011.
- **Objective:** a `languages` field (ISO 639-1 list) on each `config/sources.yaml` row, filled by the RAs from the portal, with source evidence in `verification_note`.
- **Owner:** core RA (Asenat Mantovani, SD-003) adds the field on main; Asenat also fills the Uruguay row (`procurement/uruguay`; SD-003, 1a) and the Italy row (`procurement/italy`), each in its own session. The other rows wait for T-060.
- **Write claim:** `config/sources.yaml` (per-row), `config/sources.example.yaml`. Country rows are filled on country branches after the core field is merged.
- **Gate:** Q-039 for multi-language rows.
- **Self-checks:** the loader accepts the field; rows without it report "unknown", never "covered".
- **Note (SD-004):** the Uruguay row is still filled. It is a config field filled by a person from the portal, not an automated request. No run is planned for Uruguay while the source is blocked. Asenat also fills the Brazil row (`procurement/brazil`), which the first documented run uses (SD-005).

### T-057 — Translate snippets into English (new; PF-007, U-4 c)
- **Status:** superseded. Superseded-by: T-064 (SD-002: the gpt-5-nano evidence pass produces the English snippet). Kept for provenance.
- Former status: pending. Type: build.
- **Spec refs:** R-025, N-005. **Decision refs:** DEC-013.
- **Requires:** T-011.
- **Objective:**
  - An LLM translation step producing `source_snippet` = English translation (original in parentheses), at most 300 characters.
  - Model and prompt version recorded per row.
  - Never used for relevance or typing.
- **Owner:** core RA (Asenat Mantovani, SD-003), on `procurement/main`.
- **Gate:** the PI approves the model and prompt.
- **Write claim:** `pipeline/core/translate.py`, tests. API keys are read from the environment, never committed (R-039).
- **Self-checks:**
  - English inputs pass through unchanged;
  - the original is preserved;
  - the length limit holds;
  - a test with the LLM stubbed confirms translation output never reaches `classify.py`.

### T-058 — Protect `procurement/main` (new; U-7 a)
- **Status:** ready. Type: operate.
- **Objective:** branch protection on `procurement/main` requires a PR plus green CI (`procurement.yml`).
- **Owner:** Simone, or the integrator session with her approval. This is a repo setting.
- **Self-checks:** `gh api repos/simonepaciphd/G3O/branches/procurement%2Fmain --jq .protected` returns `true`.

### T-059 — Apply the approved VP §B amendment (new; PF-024)
- **Status:** pending.
- **Requires:** T-022 + PI approval.
- **Owner:** core RA (Asenat Mantovani, SD-003), Drive.
- **Write claim:** `PP\docs\classification-validation-protocol.md` §B.

### T-060 — Assign fan-out owners (new; PF-018, U-8)
- **Status:** blocked, deferred by the PI until Italy is settled.
- **Objective:** the PI assigns RAs and capacity for T-034.x beyond Uruguay and Italy, and for T-032 and T-033. T-038 is Asenat's (SD-005).

### T-061 — Assign the core RA (new; SD-001)
- **Status:** complete (SD-003, 2026-11-04): Asenat Mantovani owns the full pipeline for the moment. Type: operate.
- **Objective:** the PI names the person who owns the shared core (DEC-015).
- **Owner:** PI.
- **Done:** a ruling sent to the integrator (T-054); the held core handoffs are reissued with the owner's name.

### T-062 — Main-pipeline jev classification rewrite (EXTERNAL dependency; SD-002)
- **Status:** complete for this plan (EXTERNAL; SD-005). The PI states that the deployed v2.7 pipeline satisfies it (chat, 2026-12-13: "3 yes"). Owner: the PI, in the main G3O pipeline. Location: `main` of `simonepaciphd/G3O` at `27795eb` (PR #207), deployed on the production host 2026-12-11; signed codebook r18, sha256 `64a8a2d808a3eb6c4583d7c65d1a9068e557785fdb17ed11e7ffd99e4ebe7dc5`; its governance is on branch `planning/rcd025-20261110`.
- **What procurement needs from it:** the jev client and question sets for classification; the gpt-5-nano evidence pass; Stage 6 consolidation; a pinned jev model version.
- **Done (for this plan):** the PI says the rewrite has landed, and names the commit or branch. The integrator records it (T-054) and releases T-063. Recorded by SD-005 on the PI's word: the integrator did not check the four things above against that commit. Whether its question sets apply to procurement is T-063's job, and the PI still approves the mapping (R-042).

### T-063 — Map the main question sets onto procurement (new; SD-002)
- **Status:** ready (SD-005: T-062 is satisfied; T-061 ruled, SD-003). Packet issued 2026-12-13. Type: spike, one mapping. Priority: critical-path.
- **Added by SD-005:** T-063 first checks the deployed pipeline against the four things T-062 lists (the jev client and question sets, the gpt-5-nano evidence pass, Stage 6 consolidation, a pinned jev model version) and reports any that is missing. T-062 was recorded on the PI's word without that check.
- **Spec refs:** R-009, R-035, R-042.
- **Objective:**
  - A table of every main-pipeline question or codebook item: applies to procurement / does not apply (with reason) / applies with a procurement note.
  - Procurement-only extension questions for categories that exist only in procurement. Candidates come from codebook v0.4 and the extension spec; nothing is added without PI approval.
  - Which procurement coding rules override jev answers (R-005, R-006, R-012, R-024).
  - The result is a new procurement codebook version (R-035).
- **Owner:** core RA (Asenat Mantovani, SD-003).
- **Gate:** the PI approves the mapping and the extension questions.
- **Write claim:** `PP\agent-workspace\<date>-jev-question-mapping-PROPOSAL.md`; after approval, `procurement/config/jev_procurement_questions.*` and the new codebook version.
- **Self-checks:** every main question has a row; every extension question cites a spec item or ruling; no new unit, taxonomy or source (R-003).

### T-064 — Run classification through jev (new; SD-002)
- **Status:** blocked (T-063, T-065; T-061 ruled, SD-003). Type: build. Priority: critical-path.
- **Spec refs:** R-009, R-022, R-025, R-043, R-044, N-006.
- **Objective:**
  - The term search still picks candidate notices.
  - jev decides relevance and the coded fields using the shared main-pipeline question sets plus the procurement extension.
  - The procurement coding rules are applied after jev as fixed overrides.
  - The gpt-5-nano pass extracts the supporting source text for each decision, including the English snippet with the original kept (R-025).
  - The manifest records the shared-code version, the jev model version and the question-set version.
- **Owner:** core RA (Asenat Mantovani, SD-003), on `procurement/main`.
- **Gates:** golden-test sign-off by the PI; spending ceiling (T-065).
- **Write claim:** `pipeline/core/classify_jev.py`, the override layer, `requirements.txt` (dependency on the main `g3o` package), tests. The existing `classify.py` stays as the retrieval and `not_assessable` step.
- **Self-checks:**
  - golden tests with jev stubbed: each question gets a typed answer;
  - overrides: a tender is always `proposed` and an award `announced` whatever jev answers, and the disagreement is logged;
  - no API key in code; the run refuses to start without a ceiling;
  - on the 101 Uruguay fixtures (offline, stubbed), counts are reported against the term-only result for comparison.

### T-065 — TypeSafe key and spending ceilings (new; SD-002)
- **Status:** ready. Type: operate.
- **Spec refs:** R-044, R-039.
- **Objective:** the key is available to whoever runs procurement, through the environment only; the PI sets a spending ceiling per run type (smoke, bounded, full).
- **Owner:** PI.
- **Self-checks:** a run without the key or ceiling refuses to start (tested in T-064).

### T-066 — Read ANAC's OCDS paths in the shared extractor (new; SD-003)
- **Status:** deferred (S6 item 5: no fix without real ANAC payloads). Type: build.
- **Spec refs:** D-014, R-037. Source: Asenat's T-037 return §3, against ANAC's published field table (`dati.anticorruzione.it/opendata/ocds`).
- **Requires:** real ANAC payloads as fixtures (first Italy smoke run, T-036, behind Q-014; R-045 applies).
- **Objective:** where real payloads confirm it, `extract_ocds` reads ANAC's paths: `awards[].relatedLot` (singular) and `lots[].id` for `lot_identifier` (`standardize.py:307-312`); `tender.tenderPeriod.startDate` for `publication_date` (`:240`); `procurementMethodDetails` for `procedure_type` (`:242-243`); every release in a package, not only `releases[0]` (`:184-187`).
- **Owner:** Asenat, on `procurement/main` (core).
- **Gate:** the `procurementMethodDetails` → `procedure_type` mapping is a measurement choice; Asenat decides it and records the table.
- **Self-checks:** the Uruguay fixtures and the replay (T-052) give unchanged values; new ANAC fixtures fill the four fields.

### T-067 — Build the blocked-source record, guard and list (new; SD-004)
- **Status:** complete (SD-005). PR #210 was merged 2026-12-13 as `b6888be`; CI is green on that commit on Ubuntu and Windows, Python 3.11 and 3.12; 130 tests pass. No independent review ran. Type: build. Priority: required.
- **Spec refs:** R-045, R-029, R-036, SC-11. **Decision refs:** DEC-019, DEC-020.
- **Objective:**
  - An optional `blocked` mapping on a `config/sources.yaml` row. `date`, `finding` and `evidence` are required; `ruling` is optional.
  - A guard in `pipeline/cli.py` (`cmd_run`) that refuses a live run of a blocked source. No flag overrides it.
  - `python -m pipeline.cli sources --blocked` lists the blocked rows from the config.
  - The Uruguay ARCE row carries the first record: robots.txt returned 403 Forbidden on 2026-11-09 in Asenat's browser; the OCDS feed itself was not tested that day; PI ruling of 2026-12-13.
  - The Uruguay row stays in `config/sources.yaml` with `access_mode: api`. Membership of the manual group is derived from the field; the 150 and 41 counts in the config metadata are unchanged.
- **Owner:** the integrator session, with subagents, by the PI's instruction of 2026-12-13: "we should do as much as possible here with subagents". This is a one-off exception (DEC-020) to `PLAN_ONLY`, to DEC-009 and to the single owner of the shared core. It covers this card only.
- **Write claim:** `config/sources.yaml` (the `blocked` field; the Uruguay row), the loader, CLI and guard files, tests, `config/sources.example.yaml`.
- **Excluded:** any live request to a source; circumventing any block (SC-11); marking Italy or any other source as blocked (2 b; Q-014); designing manual collection (Q-024); choosing the first documented run (Q-040).
- **Self-checks:**
  - the YAML loads, and rows without `blocked` behave as before;
  - a live run of a blocked source is refused, and no flag changes that;
  - `sources --blocked` lists Uruguay ARCE and nothing else;
  - the existing tests and the offline replay (T-052) still pass; CI green.
- **Review:** a PR to `procurement/main`; the PI merges.
- **Done:** merged. T-053 then closes as blocked, with this record as its evidence.

### T-068 — Record the Brazil PNCP terms, robots and rate limits (new; SD-005)
- **Status:** ready (packet issued 2026-12-13). Type: document. Priority: critical-path.
- **Spec refs:** D-007, R-029, R-045, A-005. **Decision refs:** DEC-008 (rev.), DEC-021.
- **Requires:** none open (T-011 is complete).
- **Objective:** the terms, robots and rate-limit findings are in the `verification_note` of `bra_portal_nacional_de_contratacoes_publicas_pncp`, with evidence. `verification_status` is unchanged (R-030, T-029). The note of 2026-08-07 says these three were not verified.
- **Owner:** Asenat (`procurement/brazil`).
- **Write claim:** that row only.
- **Rule:** no live run and no automated request to PNCP before this record exists. If the terms forbid automation or the source blocks automated requests, stop and report: R-045 applies, the source is recorded as blocked, and the first-run question reopens (DEC-008 rev.).
- **Excluded:** circumventing any block (SC-11).
- **Self-checks:** the YAML loads; `python -m pipeline.cli sources` lists the row; CI green.
- **Review:** integrator.

## Parallel waves

| Wave | Ready condition | Lanes/tasks | Collision result | Integration/review gate |
|---|---|---|---|---|
| 0 | done | T-001-T-005, T-007 complete; T-006, T-008 verified; T-009 verified-pending | — | integrator records at lock |
| 1 | re-lock (SD-001; SD-003) | PI: T-058, T-065. T-011, T-037, T-061 complete. Asenat: T-031, T-047, T-022, T-048, and the T-037 edits | One person: run as a sequence (Drive notes, a presentation, a draft edit) | PI on T-031, T-022 |
| 2 | T-011 done (SD-003) | Asenat, one lane: core T-052 → T-015 → T-056 (core field) → T-051; country T-012 (complete), T-053 (closed as blocked), T-044 (Italian terms), T-068 (Brazil terms, SD-005), then the T-056 Italy, Uruguay and Brazil rows. Integrator session with subagents: T-067 (one-off, DEC-020; complete) | One person, so sequential; core and country work never share a session; the `sources.yaml` merge goes through the integrator; T-067 also writes `sources.yaml` and the CLI, was merged first (PR #210), and T-056 starts from the merged file | integrator merges by PR; the PI merges T-067 |
| 3 | Wave 2 merged | Core RA, sequential: T-016 → T-017 → T-019 → T-020. Asenat, country sessions: T-038 (Brazil adapter) after T-068 and T-015 (SD-005) | Sequential lane | integrator |
| 4 | Wave 3 + gates (T-062 satisfied, SD-005) | Core RA, sequential: T-063 (ready) → T-064, then T-013 (if Q-001 ruled), T-018 (if Q-018 ruled). Asenat: T-035 (Brazil PNCP) after T-038, T-064 and the gates; held on Q-041 (SD-005) | Disjoint (Drive run folder vs core code) | PI on T-035 |
| 5 | T-035, T-013, T-018 | Core RA: T-014. Reproducer: T-041 | Disjoint (code vs Drive reproduction folder) | T-049 |
| 6+ | mode checkpoints, T-060 | T-034.x, T-032, T-033, T-036; T-023 → T-024 after strata exist | Per-country branches; integrator merges | PI per mode |
| 7 | T-014 | T-049, T-040, T-042; T-055 at close | — | PI |

On each ruling, the integrator runs T-054. At each wave close, it runs T-050 and T-046.

**Critical path (SD-003):** T-016 → T-017 → T-019 → T-020 → T-035 (Asenat) → T-041, and in parallel T-062 (main-pipeline rewrite, EXTERNAL) → T-063 → T-064 → T-035. The Uruguay run now waits on the main-pipeline rewrite as well. T-011 and T-052 join at T-016/T-019; T-053, T-047 and T-029 join at T-035. T-061 is ruled (SD-003), so every RA card is Asenat's; her single lane is now the capacity constraint. Contract output runs on a second path, T-013 → T-018 → T-014 → T-049, behind gates Q-001, Q-018 and Q-019. T-015 is off the critical path (PF-011). **SD-004:** Uruguay ARCE is recorded as blocked, so T-035 cannot run as an automated run. The path through T-035 to T-041 is held on Q-040: which source is the first documented run, or whether the Uruguay feed is re-tested first. The path is not redrawn until the PI rules. T-067 is off the critical path. **SD-005:** the PI ruled: the first documented run is Brazil PNCP. The path is now T-068 → T-038 → T-035 → T-041, joined by T-016 → T-017 → T-019 → T-020 → T-035 and by T-063 → T-064 → T-035. T-062 is satisfied, so T-063 is ready. T-053 no longer joins at T-035. T-035 is held on Q-041 and on T-029 (Q-038); the Q-031 residual is on its path. One person holds the core, Italy and Brazil lanes.

**DAG check:** every edge points to a later wave or an earlier position in a sequential lane. No cycles. T-067 → T-053 sits inside Wave 2: T-053 closes after T-067 merges. SD-005: T-068 → T-038 → T-035 run from Wave 2 to Wave 4.

## Launch manifest

`PLAN_ONLY`: no agent lanes are launched. One exception: T-067, built by the integrator session with subagents (DEC-020). These are the human lanes Stage 7 packages for. Tab labels apply only if an RA's harness registers in AI OS. The RA harness is separate (`ra-ai-os`).

| Lane | Task/chunk | Persona | CWD | Inputs | Claim | Output | Researcher gates | Review | Release |
|---|---|---|---|---|---|---|---|---|---|
| PI | T-058, T-065 | Simone | GitHub settings | — | repo settings | protection, ceilings | — | self-check commands | at re-lock |
| Asenat (core RA, SD-003) | T-031, T-047, T-022, T-048, then Waves 2-5 core cards | RA via ra-ai-os | her G3O clone (`procurement/main`) + Drive | RS-043/044/047; `cli.py`; RS-047 queue | Drive notes, then core paths | presentation, fingerprint note, sample frame, roadmap ticks, core code | Q-009a; design approval | PI / integrator | at re-lock |
| Asenat (Uruguay, SD-003, 1a) | T-053 (closed as blocked, SD-004), T-056 Uruguay row (T-034.x Uruguay deferred; no run while the source is blocked) | RA via ra-ai-os | her G3O clone, `procurement/uruguay` | ARCE row; RS-034 | Uruguay config row (`languages` only; the `blocked` record is T-067's) | languages | — | integrator | — |
| Asenat (Brazil, SD-005) | T-068, T-038, T-056 Brazil row, T-035 | RA via ra-ai-os | her G3O clone, `procurement/brazil` + Drive | PNCP row; RS-035, RS-042 | Brazil config row; PNCP adapter, fixtures, tests; Drive run folder | terms note; widened adapter; languages; run archive | Q-041; Q-031 residual; Q-038 | integrator / PI | T-068 at re-lock (packet issued 2026-12-13) |
| Asenat (Italy) | T-012 (complete), T-044 (ready), T-056 (Italy row), then T-036 | RA via ra-ai-os | her G3O clone, `procurement/italy` | 781cf0c; RS-011 | Italy config row; query set | note; Italian terms; languages | Q-014; R-045 applies | integrator | T-044 at re-lock (packet issued 2026-12-13) |
| Integrator | T-054, T-046, T-050, T-055; T-067 with subagents (one-off, DEC-020; complete) | agent session for the PI (DEC-009) | the worktree; for T-067, branch `procurement/blocked-sources` | rulings, PRs | governance files, merges; for T-067 only, its write claim | versions, merges; the blocked-source record, guard and list | Simone approves each | Simone (merges the T-067 PR) | started by Simone |

## Task-engineering queue (Stage 7)

These packets are written to `procurement/planning/handoffs/` after the lock (DEC-010). Each carries:
- the card;
- the locked spec version;
- the fixed decisions above;
- inputs with their state;
- the write claim;
- gates;
- self-checks and acceptance IDs;
- rollback;
- the email return-report format;
- the spec-delta trigger and stop/continue rule;
- the chunking trigger.

Ready at lock:

| Packet | For | Notes |
|---|---|---|
| T-011 | Simone | Complete (SD-003); reissued as a closed record |
| T-058 | Simone | One setting |
| T-031 | Asenat | Reissued for SD-003 |
| T-047 | Asenat | Reissued for SD-003 |
| T-022 | Asenat | Reissued for SD-003 |
| T-048 | Asenat | Reissued for SD-003 |
| T-037 | Asenat | Complete (SD-003); reissued with the edit follow-up |
| T-012 | Asenat | New, released by T-011 (SD-003); complete (SD-005) |
| T-053 | Asenat | New, reassigned from Ainhoa (SD-003, 1a); closed as blocked (SD-004) |
| T-052 | Asenat | New, first card of the core lane (SD-003) |
| T-015 | Asenat | Issued 2026-12-13, released by T-052; the packet is on `procurement/main` |
| T-068 | Asenat | Issued 2026-12-13 (SD-005) |
| T-063 | Asenat | Issued 2026-12-13 (SD-005; T-062 satisfied) |
| T-044 | Asenat | Issued 2026-12-13, released by T-012 |

Released by T-011 + T-061 (SD-003): T-012, T-053, T-052 (packets written). Released by T-052 (2026-12-13): T-015 (packet written). The core series continues T-056 (core field) → T-051; each packet is written when the previous card is verified. T-044 follows T-012: T-012 is complete (SD-005), so T-044 is ready and its packet is written (2026-12-13). T-062 is satisfied (SD-005), so T-063 is ready and its packet is written (2026-12-13); T-064 waits on T-063 and T-065. T-068 (Brazil terms) is ready and its packet is written (2026-12-13); T-038 follows it. T-065 is the PI's and ready now. T-067 has no RA packet: the integrator session builds it (DEC-020). T-053 is closed as blocked; its packet is still to be reissued as a closed record.

## Spec-change control

- **Current spec:** `SPEC.md` v006 (SD-005), LOCKED 2026-12-13T13:08-05:00; v005 (SD-004) LOCKED 2026-12-13T12:04-05:00; v004 (SD-003) LOCKED 2026-11-04T10:26-08:00; v003 (SD-002) LOCKED 2026-10-27T09:20-07:00; earlier v002 LOCKED 2026-10-27T08:54-07:00; prior lock v001-draft.4, 2026-10-27T08:02-07:00.
- **Delta log:** `procurement/planning/CHANGELOG.md`, created before Wave 1. The integrator session is the sole writer.
- **Delta recipient:** Simone by email (DEC-010), forwarded to the integrator.
- **Lane reporting contract:** card defaults. Triggers: contradiction, ambiguity, new constraint, acceptance deviation. Stop: dependent output. Continue: independent work.
- **Post-execution:** T-055, `Spec-Reconciliation.md` (required closure artifact).

## Risks, approvals, rollback

| Risk | Trigger | Likelihood/impact | Prevention | Detection | Containment | Owner |
|---|---|---|---|---|---|---|
| Main-pipeline code changes shape, or does not fit procurement | C-009; T-062 satisfied on the PI's word (SD-005), not checked against procurement's needs | medium / high | Shared dependency, pinned versions; T-063 mapping | T-063; T-064 golden tests | Procurement staging continues; classification waits | PI |
| TypeSafe credits run out mid-run | wave-2 precedent (credits exhausted 2026-10-16) | medium / high | Ceilings (T-065); resume-safe runs | `jev_request_failed` in attrition | Stop; partial runs are not representative | PI |
| Shared code changes break procurement | R-043 | medium / medium | Pin the main `g3o` version in `requirements.txt` | CI | Revert the pin | integrator |
| One RA holds every lane | SD-003; SD-005 adds Brazil, so core, Italy and Brazil are one person's | high / high (capacity, critical path) | Sequential lane; core and country sessions kept apart | Cards waiting in `ready` | PI assigns a second RA or defers more | PI |
| Reproducer is the run's author | A-009; Asenat runs T-035 | medium / high | T-041 reproducer must be someone else | T-041 assignment | PI names a reproducer | PI |
| Contract version unresolved | Q-001 | high / high | Gate T-013 | — | Staging-only output continues | PI |
| Uruguay yields ~0 contract rows | C-008; 0/132 linked | high / high | Q-010 gate | T-052 replay | Report-only Uruguay | PI / Master team |
| Italy access blocked or unlawful | Q-014; R-045 | high / medium | Gate T-036 | T-012; the live test behind Q-014 | Record as blocked; the source moves to the manual group (R-045) | PI |
| No Italian terms | RS-054 empty | high / medium | T-044 (Asenat, SD-003); A3 gate | — | Language status "not covered" (T-020) | Asenat |
| LLM translation errors in evidence text | T-064 | medium / medium | Original kept; model and prompt recorded; never used for coding | T-049 sample check | Re-translate (versioned) | core RA / PI |
| Fingerprint confusion | RQ-001 | medium / medium | T-047 table | Manifest hash ≠ recorded commit | Relabel | core RA |
| Uruguay full history ~200 h | C-007 | high / medium | Q-007; cache; T-051 | Run time | Bounded window | PI |
| Direct push to the shared core | R-037 | low / high | T-058 protection | CI + T-046 diff | Revert | integrator |
| Matcher validation stalled | Strata need fan-out (PF-009), fan-out deferred | high / medium | — | — | Tier-4 stays in review (R-016) | PI |
| Validation without positives | Q-015 | high / high | Gate T-025 | Frame counts | Precision-only report | PI |
| First documented run loses its source again | PNCP terms, robots and rate limits are unchecked (T-068); if blocked, R-045 applies | unknown / high | T-068 before any live request | T-068 | The first-run question reopens (DEC-008 rev.) | PI |
| Brazil run yields no activity rows | Q-031 residual open; PNCP is non-OCDS | high / high | Gate on T-035; flag from T-015 | Count of `internal_activity_key_missing` | Staged-only archive | PI |
| Brazil master coverage not measured | R-018; C-008 was measured for Uruguay only | unknown / high | — | Linked share in the T-038 bounded probe | Report-only Brazil | PI / Master team |
| PNCP full history size unknown | R-011; no measurement | unknown / medium | Q-041; cache; T-051 | Timing of the T-038 probe | Bounded window | PI |
| Manual group grows with no way to collect it | R-036, R-045; manual collection not designed (Q-024) | medium / high | Blocked list kept on the config rows (T-067) | Count in `sources --blocked` | Sources stay recorded, not collected | PI |

**Gates:**
- **Destructive:** T-045.
- **External communication:** T-031; the PI's email to Asenat.
- **Long-running:** T-035, T-034.x (smoke run of 5 first; PI go above 24 h).
- **Credentials:** TypeSafe and OpenAI keys for T-064 (T-065), and Q-014 (environment only).
- **Spending:** every jev or gpt-5-nano run needs a PI-approved ceiling (T-065).
- **Shared infrastructure:** T-058, T-046.
- **Agent execution:** T-067 only (DEC-020); every other card stays with the RAs or the PI.
- **Substantive:** every researcher gate.

## Blocked and deferred items

| Tasks | Unblocked by |
|---|---|
| T-013 | Q-001, Q-002, Q-003 |
| T-014 | Q-001, Q-004, Q-017, Q-019, Q-026, Q-030/Q-031 residuals, Q-010 |
| T-018 | T-064, Q-018, Q-032 |
| T-021 | Q-005 |
| T-023 | fan-out strata (T-060) |
| T-025 | Q-015 |
| T-028 | Q-032 |
| T-029 | Q-038 |
| T-032, T-033 | PI's first-source choice, T-060 (R-045 applies to the chosen source) |
| T-034.x | mode checkpoints, T-028, T-029, T-060 |
| T-035 | Q-041, Q-031 residual, Q-038 (T-029), T-068, T-038, T-064, T-065 |
| T-041 | T-035 |
| T-053 | closed as blocked (the T-067 record was merged 2026-12-13) |
| T-036 | T-044, Q-014, A3 (Asenat) |
| T-038 | T-068, T-015; Q-041 for the final window and record types |
| T-039 | Q-024 |
| T-040 | Q-019 |
| T-042 | Q-024, Q-038 |
| T-045 | Q-025 |
| T-060 | deferred until Italy is settled |
| T-034.x (Uruguay) | deferred: Ainhoa out (SD-003); source recorded as blocked (SD-004) |
| T-043 | deferred: multilingual subproject frozen (SD-003) |
| T-066 | deferred: real ANAC payloads (T-036) |
| T-062-T-064 | T-062 is satisfied (SD-005) and T-063 is ready; T-064 waits on the approved mapping (T-063) and T-065 |

Open questions with no task gated on them: Q-027 (timeline; no dates are committed; the Italy 2026-11-04 date dropped by SD-003). Q-021 is resolved by SD-002. Q-023 is resolved by SD-004 (DEC-019). Q-028 and Q-040 are resolved by SD-005. Q-006, Q-007 and Q-008 are Uruguay questions and gate no planned run while Uruguay ARCE is blocked; Q-010 still gates Uruguay output in T-019 and T-014.

## Readiness-audit results

- **Critical and high findings:** all 7 high findings resolved (PF-001-PF-004, PF-006-PF-008).
- **Substantive decisions:** answered (U-1-U-8; SD-001-SD-005). The two parts left open are blocked tasks: the Q-039 multi-language counting and T-060 fan-out. SD-004 adds one open decision, Q-040 (the first documented run), which holds T-035. SD-005 resolves Q-040 and Q-028 and adds Q-041 (the Brazil window, run size and record scope), which holds T-035.
- **Must-have spec IDs:** each has a producer and a verifier. G-006 has no producer, blocked on Q-019.
- **DAG:** acyclic. Inputs resolve to RS IDs, predecessor outputs, or USER-SUPPLIED/EXTERNAL.
- **Write claims:** disjoint within each wave. The core RA's lane is sequential, and the `sources.yaml` rows merge through the integrator.
- **Integrator:** one integrator session holds every shared surface.
- **Review capacity:** the integrator is reserved; T-049 and T-041 are run by people other than the author.
- **Tools and protocols:** exist. The integrator session is started by Simone.
- **Approval, cost, credential and rollback gates:** assigned.
- **Researcher gates:** carried in the cards, the task graph and the manifest.
- **Delta reporting:** every lane reports by email. The sole delta-log writer is named. `Spec-Reconciliation.md` is required (T-055).
- **Execution authorization:** `PLAN_ONLY` matches ruling 4. One exception: T-067 (DEC-020, SD-004).
- **Plan-Visual.html:** rendered from `_assets/planning-dashboard/`; the sync badge reads "✓ plan checks pass" (SD-005: 64 tasks, 71 edges, 0 issues, node check of the embedded data, 2026-12-13; not a browser check. SD-004: 63 tasks, 67 edges, 0 issues, checked 2026-12-13 by running the page's own edge rule on the embedded data in node; not a browser check. The v4 page: 62 tasks, 65 edges, headless Chrome DOM check, 2026-11-04, SD-003; the v3 page measured 61 tasks, 63 edges, so the earlier "57 tasks, 48 edges" note was stale). Columns are waves, not dates (Q-027).

## User authorization to execute

`PLAN_ONLY` (ruling 4, 2026-10-26): no agent execution. RAs implement from the Stage 7 handoffs after the Stage 6 lock. One exception (SD-004, DEC-020): the PI's words of 2026-12-13, "we should do as much as possible here with subagents", let the integrator session build T-067 with subagents. No other card.
