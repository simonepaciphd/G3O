# PLAN: G3O pipeline reclassification

Current ruling overlay (2026-11-28, RC-D-052, APPROVED 2026-11-28 chat "1a, signed off"; rule chats "B with 30 words", "1c, 2a 3a 4a 5b 6a 7b 8b" (8 corrected: "wait 8 I approve the ai version"), "all as rec"; text `planning/deltas/RC-D-052.md`; SPEC v001.35, locked 2026-11-28 chat "1 confirmed, 2 lock once filled"): the chrome sent to models (page coder, layout, extractor) is cut to ±30-word windows around the institution's name and contact signals, then to an 18,000-token backstop (at a word boundary, or at a character when there is none); extracted emails follow whole; one sentence tells the model the chrome is excerpted; the stored page record keeps the full chrome; CX-53 reads the filtered chrome; a request whose fixed part is over budget fails that page (`jev_request_overhead_over_limit`). Build on a branch with `fc1dea0` and the speed fixes, one new instrument before wave 7; the 76 wave-6 holds stay held.

Current ruling overlay (2026-11-25, RC-D-047 to RC-D-051, APPROVED 2026-11-25 chat "047 a 048 a 049 a 050 a 051 a; runtime ok; lock"; texts `planning/deltas/RC-D-047.md` to `RC-D-051.md`; SPEC v001.34): after the second confirmation run (C2; PREREG A38) setting F is adopted (X35 bar 0.6 on the page verdict and on `action_type`; an activity observation is supported when its type or its action is supported) and the page-verdict roll-up is adopted for web pages (a rescued page keeps its failed status and low confidence; nothing marks the rescue). Codebook r18 cleaned and signed (`64a8a2d8…e7dc5`); text sent to a model: the two extractor system prompts (item-hash lines out; P6, P7) and 12 activity classifier requests, reused by Stage 6 pooling (P1 to P5); X35, Stage 6 quote, page and institution texts unchanged. Two passage-matcher defect fixes land with them; they are not confirmed by C2, five C2 units change; their result is shown only inside the totals of the paid recording on the cleaned codebook. RC-D-051: the page classifier is given the institution's type and, where recorded, its disambiguation from the master; URL triage and the extractor's follow-link task ask about any AI, not generative AI only (non-goal N-004 amended; threshold and link limits unchanged); the triage change is not measured, because the accuracy checks start after triage. The fixture run of the r17 fixture set is card T-044; T-041 is closed as the r16 record (not passed). T-044 runs once, on the new instrument, after the one landing is deployed, by the PI's own paid line (cap USD 5); the T-075 smoke waits for its report.

Current ruling overlay (2026-11-21, RC-D-046, APPROVED 2026-11-21 chat "a"; text `planning/deltas/RC-D-046.md`; SPEC v001.33): setting F and the page-verdict roll-up are registered as candidates for the second confirmation run (C2); neither is in production and no requirement changes. C2 tests F against the signed bars, then the roll-up on top of F; the r17 wording is not tested there.

Current ruling overlay (2026-11-21, RC-D-044 and RC-D-045; RC-D-044 APPROVED 2026-11-21 chat "a"; RC-D-045 APPROVED 2026-11-21 chat "a"; texts `planning/deltas/RC-D-044.md` and `planning/deltas/RC-D-045.md`; SPEC v001.32): recall-fix candidate 3c441e6 recorded (equal-start tie-break; verbatim quotes; heading fallback for `source_title`; C189 hold and terminal failure; one extractor cap; D-007 pair field). Codebook r17 signed (`71f3576e…8b0d4`): the measured construct is AI adoption (any activity the institution's own page calls AI or machine learning), and generative AI is an attribute (`core.genai_mechanism_basis` gains `no_generative_signal`); pass-1 and pass-2 prompt pins and the residual question-set hash moved. Discovery and triage still search for generative AI (decided after C2).

Current ruling overlay (2026-11-18, RC-D-043, APPROVED 2026-11-18 chat "approve delta, lock"; text `planning/deltas/RC-D-043.md`; SPEC v001.31): T-041 re-run fixes (R1 a unformatted quote-step date carries set_by_rule support, R4 a confirming page with no supported activity may sit under unclear, R5 a role part after an all-"not covered" relationship). Previous overlay: (2026-11-18, RC-D-042, APPROVED 2026-11-18 chat "approve delta, lock"; text `planning/deltas/RC-D-042.md`; SPEC v001.31): T-041 result fixes (Q-T1 a, Q-T2 b, Q-T3 a, a), pass-1 prompt pin 48f7c2ed…, T-041 on the droplet, T-071 complete.

Current ruling overlay (2026-11-10, RC-D-025, APPROVED 2026-11-10 chats "1a 2a 3 wording ok 4b, accept all" and "5bp; go ahead!"; 11-07 rulings "sounds good, whats next"; 11-09 rulings in `agent-workspace/2026-11-09-plan/DECISIONS.md`; text `planning/deltas/RC-D-025.md`; SPEC v001.27): source confidence and `permanent_pilot` (classifier, support-checked; override only from pilot/production) go into codebook r14 (pending PI signature); new cards T-066 (unlocker cap, before T-071), T-075/T-076 (waves 6/7 right after T-071, before T-070/T-072; cost gate from own smoke inside the $3,500 envelope); waves after W17 renumbered +2 (W18 T-075 + T-062, W19 T-076, W20 T-070 ...); T-028 claim widened; quote-match provenance internal.

RC-D-024 recovery overlay (2026-11-07): approved chat rulings in deltas/RC-D-024.md; SPEC v001.26-candidate. T-011 contact field approved; exact P-2c pair question approved. T-021 restores signed order and tolerates fewer than75% failed verdict-request parts by count, with timing. T-023 uses earlier span start for pair lhs and preserves linked_activity through T-024; same-start direction is set by the RC-D-044 tie-break. T-030 must ask newly eligible questions after support re-gating before publishing final answers. T-040 known-limit expectations match ruled behavior; existing labels r11, new r13; optional fixtures included including the approved A021-16 newly-opened-gate scenario. T-011/021/023/040 stay in-progress; T-030/T-031 integration and validation remain open. No completion or landing inferred from local implementation. Joint re-lock pending verification.

Current ruling overlay (2026-11-08, RC-D-023, APPROVED 2026-11-08 chats "make recs for each based on my earlier choices" and "accept all"; text `planning/deltas/RC-D-023.md`; SPEC v001.25): pass-1 parts combined on the 0.8 bar for gates, then re-combined and re-gated after the support check (B-Q2 b); one shared `g3o/common/part_combine.py` takes over T-020's combination half (B-Q1 b); `source_type` asked by T-015, not pass 1 (B-Q3 a); contact items get a chrome field, name pending PI approval (B-Q4 b); extractor once per page before following, each followed page its own call (C-1 a, replaces RC-D-021 "once per run, after T-025"); same URL = discovery dedup key; nearness = gap to nearest T-024-supported quote from the located link passage, unlocated last; every URL tried counts against the cap (C-Q1 b, C-Q2 a, C-Q3 b (i), C-Q4 a, C-Q5 b); wording A-1..A-6 a.

Current ruling overlay (2026-11-08, RC-D-022, APPROVED 2026-11-08 chat "accept all"; rulings of 2026-11-05, chat "all recs accepted; plan is good, give me card and close"; text `planning/deltas/RC-D-022.md`): W3-1 a, W3-2 a, W7 (i a, ii b, iii a) and W8 (i-iv a) fix the field names and forms that W-03 a, W-07 a and W-08 a left open (earlier answers labelled by codebook item name, missing answers left out; `page_url`, `supporting_quotes`, `pool_note`, `quote_text`, `source_publication_date`, `page_part`); F-1 b year forms ("2014-15 to 2019-20" gives 2014, 2015, 2019, 2020; a chain gives every year); P-3 a P-2 prompt unchanged. Status sync of the same date (integrator, evidence on `main` `3f077de`): T-022, T-024, T-032, T-065 complete; T-011 in-progress.

Current ruling overlay (2026-11-05, RC-D-021, APPROVED 2026-11-05 chats "w1a w2a w3a w4a w5a w6a w7a w8a p1a p2a p2b a p2c a r1a r2a r3b r4a r5a r6a , d1a, d2a, d3a -- procedural accepted" and "w4a w6a p2c draft ok"; text `planning/deltas/RC-D-021.md`): wording packet ruled (W-01..W-08 a; W-04 marks `[[Ak]]`/`[[/Ak]]`; W-06 field `stated_number`; P-1, P-2, P-2b a; P-2c a with `linked_activity`, one quote task per pair); R-2 a, R-3 b (1900-2099 bound per range end), R-4 a; T-012 test caveat dropped (R-5 a); T-041 names two match limits (R-6 a); readability reason in the support record, unreadable pages `reviewed` (D-1 a, D-2 a); support check once after pass 1 (D-3 a; SPEC v001.24). Every card reference to merging into or working on `reclass/v2.7` now reads: a feature branch landed on `main` by PR through the landing script (that branch is merged into `main`).

Current ruling overlay (2026-11-05, RC-D-020, APPROVED 2026-11-05 chat "3 b"; text `planning/deltas/RC-D-020.md`): T-063 superseded; the calendar-conversion heads-up is not sent; D-010 superseded by T-064 (SPEC v001.23).

Current ruling overlay (2026-11-05, RC-D-019, APPROVED 2026-11-05 chat "I approve the delta"; text `planning/deltas/RC-D-019.md`): six more answer values exempt from supporting text, global by value (r13); quote matches if the matcher or the 80% rule passes; entailment window quote + 200 characters each side; contact with no address = `not_documented`; year label = converted CE year; one-year labels and era years in 1900-2099; two-digit pivot (current year mod 100) + 25; era years named in r13; R-015 markers = F4 spike set. Codebook parts take effect with r13 once signed.

Current ruling overlay (2026-11-04, RC-D-015, APPROVED 2026-11-04 chat "I approve delta"; text `planning/deltas/RC-D-015.md`):
- T-003 jev wording approved; controls both kinds; jev 4+ = most probable level.
- T-003 paid run done ($0.13); "strongly" bar met for Latin and CJK on expected score (R1 b); OR gold kept (R2 a); per-script cutoffs to be tuned (R3 b).
- T-040 labels confirmed at most-likely 4+ (R4 a); low ones relabelled and re-scored (R5 a).
- RC-D-016 (APPROVED 2026-11-04, chat "approve delta"): cutoffs 0.80 Latin and CJK, Thai default 0.80 (".8 for both is fine"); the Alberta fixture keeps its v2 label with no further re-score ("no need to rescore again"). Calendar conversion built in this plan as new task T-064 ("let's go with a for multilingual"); card to follow; T-063 heads-up not sent while multilingual is frozen.
- RC-D-017 (APPROVED 2026-11-04, chat "1 yes"; rulings chat "1a, 2a, 3 200 (put in prompt as cap too) 4 a 5 a 6 change this, show answer -- confirmatory test & biased, it's fine) 7 b 8 a 9aiii biii ciii dii eii 10a ; accept all"): T-003 matcher token_set_ratio, one threshold 93, display cap 200 (also an extraction-prompt cap; reverses the X19 drop), chrome matching untested; T-022 loses C22/C23 to T-032; quote step sees the chosen answer (reverses r2#18); r12 adds the year-owner phrase, year_announced conversion and the quote-step rule; T-064 card ruled (fiscal-year labels only, both years, form-keyed, all three items, no fixtures); F1 nearness = character distance; T-002 verified. Follow-ups "5a" (cap covers quotes, link passages, field support) and "1 yes, 2 whole, 3 a 4 yes 5 b 6 a" (over-cap kept whole; one-year fiscal label = that year; r12 wording approved; F4 adds a letter-share cut, value open; droplet bytes check authorized). Text `planning/deltas/RC-D-017.md`.
- RC-D-018 (APPROVED 2026-11-05; chats "1 c, 2 a, 3a 4 a 5a 6 a just give the lower year 7 lower year 8 a 9 b …; accept all", "1b, 2b", "ii is good, 4-10 all as rec", "yes", "all as rec"): F4 letter cut < 10%; r12 strips local paths and updates the builder declarations; T-040 stays r11; ranges give both end years (window lifted to 1900–2099 for range ends; reverses the lower-year rulings); T-064 converts per-language fiscal markers, Japanese era, Buddhist Era, ROC and Unicode digits by written form alone; T-065 carded (stdlib DOCX, no re-fetch); r12 rules 1–2 W-R12-2b/3c. Text `planning/deltas/RC-D-018.md`.
- T-014 complete (PR #145, follow-ups PR #157: `<base href>` honoured, mailto split, pre-change cache gaps accepted).
- T-020 code merged (PR #156).
- Thai word fix merged (PR #155).
- T-040 agent labels accepted, label wording approved.
- Link ranking by nearness to evidence; first-discoverer parent; RQ-003 owners as verified; unreadable PDFs re-extracted, then not_assessable; re-pilot covers reworded items; row-50 extras untested.
- Calendar conversion to be built before release, reversing RC-D-012's deferral.
- One combined codebook re-sign (state pin sentence, finding items one round later).

Current ruling overlay (2026-11-04, RC-D-014; rulings by Simone on decision page a1c28a08 and in chat, approved chat "1 approve", text `planning/deltas/RC-D-014.md`): quote match = 80% original-language word presence; calibration labels = jev 4+ or the 80% rule, revisited if they do not correlate strongly; per-script thresholds where needed; wording approval later, one packet before the T-030 merge; URL cap 10; Haiku legs kept; T-016 closed without re-test; real-page fixtures labelled by agent + jev, not the PI; new wave window after 2027-01-01, dates decided at the 2026-12-01 check; DP-003/004/008/009/031/060/061/062/064/068 ruled per their recommendations. Second round: words counted in every script; no blind 30-pair check; held-out split and the "strongly" bar (Spearman 0.5) picked by the integrator under PI delegation. Open: window dates.

Current bounded-phase ruling (2026-11-02, RC-D-012): Simone accepts the separate corrected T-016 probability summary as the reporting record, retaining original records and approved wording; remaining closure provenance is still required. Calendar conversion is deferred and no longer blocks the signed literal-year method. Preserve literal four-digit 2015–2030 activity/context years, no publication-year fallback and earliest chosen year across chunks. D-010 remains unsent and Simone-owned. Other prerequisites remain; no task status is promoted. Exact replies: archive/records/Safe-review-PI-rulings.json.

Current execution overlay (2026-11-02, RC-D-011; integrator 20261102-codex-v2-53c1342c65a05a30): bounded T-012 email normalization is independently VERIFIED locally at 36d88bc7e20b3347b92f72e749d12f43a36ccc27; 326 engineer regressions, 22 independent conformance tests and 192 independent regressions pass. Whole-address lowercase and per-actual-page case deduplication, internal full normalized addresses, public domain/count pairs, distinct plus/aliases and verbatim quotes are verified for local fixtures. Renewed T-050B local email conformance is accepted; full T-050B remains incomplete. Source checkout retains r8; exact r11/LABELS assembly, T-024/T-028 actual integration, T-030/T-035 runtime binding, PI send/Colin A-019 and T-031 stay gated. T-027 acceptance, prior T-012 Windows-I/O qualification and six strict T-035 exceptions are preserved. SPEC v001.15 / RESOURCES v001.3 unchanged; task IDs, dependencies and waves unchanged. Evidence: handoffs/RC-D-011-local-verification.json; next gates: handoffs/RC-D-011-next-stage.md. Earlier pending implementation statements in signed/adoption records describe their original source snapshot, not current execution status.

Status: READY-WITH-BLOCKS
Spec: `C:/Users/spaci/repos/G3O/planning/SPEC.md` v001.16 (v001.16 by RC-D-014, 2026-11-04, approved chat "1 approve"; v001.4 APPROVED 2026-10-28; v001.5 by RC-D-001, v001.6 by RC-D-002, 2026-10-29; v001.7 by RC-D-003, v001.8 by RC-D-004, v001.9 by RC-D-005, v001.10 mechanical, 2026-10-30; v001.11 mechanical, 2026-10-31); resources: `C:/Users/spaci/repos/G3O/planning/RESOURCES.md` v001.3 (v001 APPROVED 2026-10-27; v001.1 by RC-D-001; v001.2 by RC-D-002)
Baseline lock: 2026-10-28T09:50-07:00 by Simone Paci (RC-BL-001, chat "lock")
Deadline: none
Source draft plan/review: `C:/Users/spaci/repos/G3O/planning/Plan-Draft.md` (v001-draft1), `C:/Users/spaci/repos/G3O/planning/Plan-Review.md` (27 findings); rulings `C:/Users/spaci/repos/G3O/planning/Stage5-Rulings.md`
Mode: PLAN_ONLY
Delta RC-D-001 (approved 2026-10-29, Simone, chat "approve delta"; text `planning/deltas/RC-D-001.md`): the extractor is now Claude Haiku 5.5 (`claude-haiku-5-5`, medium effort, direct Anthropic API, RS-037). **Throughout this plan, "nano", "gpt-5-nano" and "OpenAI" in extraction context mean the extractor** (C-001, SPEC v001.5). Calls are sync for testing (T-002, T-041, T-072, T-096) and Message Batches for full runs (T-073, ordinary runs after deploy). Berivox reviews (T-031; card PRs, non-blocking). W1 runs sequentially: T-010 → T-002 → T-020 → T-001. Waves 6 and 7 run after deploy as ordinary v2.7 runs; wave 5 is finished.
Delta RC-D-002 (approved 2026-10-29, Simone, chat "approve delta"; text `planning/deltas/RC-D-002.md`; change schedule `planning/t010/governance-impacts.md`, whose Resolutions table overrides any conflicting row): the codebook (`codebook/codebook.yaml`†, SPEC R-007) is the machine-readable single source of truth; jev questions, extractor prompts, enums, schema, the data dictionary and the contract docs are generated from it (new T-013). **Throughout this plan, "contract v2.7" or "the signed contract" as a T-010 output means the signed codebook release and the contract docs generated from it, and "`contract_version`" on a row means the codebook release label plus the setup pointer and `evidence_channel`** (SPEC R-050 v001.6; extract v2.7 / validate v1.5 are recorded only in the setup record, C3 a). New cards (plain IDs, per this plan's convention; RC-D-002 names the first two T-013† and T-014†): T-013 (codebook schema, generators, CI), T-014 (scraper chrome text and links), T-015 (source-level field coder), T-016 (re-pilot of the re-signed items, paid, Simone-run), T-062 (D-009 handoff, after v2.7 deploys), T-063 (D-010 calendar-conversion heads-up). T-002 now requires T-010 and T-013 (RC-D-002 D); W1-W4 re-laid. Coding-rule wording is the PI's: SPEC v001.6 carries `[wording: PI ...]` markers where a rule's text must change, and the six choices the schedule left unruled were resolved as RC-D-002 O1-O6 (PI, 2026-10-29, chat "all accepted"): O1 R-043 unchanged; O2 T-015 owns every source-level field; O3 T-010 and T-013 are soft both ways; O4 T-024 ships its checks as a library the passes call; O5 lanes T-014 and T-015 to eng-a, T-016 to the integrator (Simone runs the paid re-pilot); O6 the inferred priorities and missing-input behaviour stand.
Delta RC-D-003 (approved 2026-10-30, Simone, chat "all accepted"; text `planning/deltas/RC-D-003.md`; record `planning/t010/t010-rulings.md`): the SPEC departures of codebook review round 3 and the sign-off of its open items O1-O16 (SPEC v001.7: R-002, R-003, R-004, R-005, R-007, R-014, R-015, R-017, R-023, R-040, R-041, R-044, R-045, R-090, D-001, D-009, A-001, A-003, A-007, A-021). The item template `planning/t010/item-template.md` (27 fields, generator checks 1-16) is approved with it, which meets the T-013 input gate. Card impacts: T-020 implements the check-then-combine step, the temporary part answer "not covered by this part", first-part skipping, the missing-answer rank, the most-sure quote, the mapping steps and the two-tier verdict order (R-044, R-045; A-021); T-011 / T-021 / T-023 carry the part-prompt sentence, `content_data` as a page question and the allowed-pairs flag; T-022 / T-032 run the quote step on skipped items too (R-040), which T-002 counts in the quote-step cost; T-024 / T-027 / T-012 carry the support-status spellings and the items `support_rule_name` and `support_status_second_reason` (R-041); T-026 takes the reverse relation values, per-pair links and pooled-evidence order (R-017, R-044); T-028 / T-052 / T-053 publish the relationship and role as one column and report `unresolved` and `not_assessable` as `unknown` in summaries (R-014, R-005, R-015; A-007); T-015 and T-062 / T-090 take the date-origin map and `date_upper_bound` (D-009, R-090). No new card, no RESOURCES change, no version steps beyond the v2.7 release's two (C-007, r2#5).
Delta RC-D-004 (approved 2026-10-30, Simone, chat "approved"; text `planning/deltas/RC-D-004.md`; record `planning/t010/t010-rulings.md`): the PI signs the CX-01.3 questionnaire items in one batch signature on the listed items instead of item by item (SPEC v001.8: R-025; ruling S2 b). PLAN: the T-010 gate, its task-graph row and the W1 gate text. No card scope, dependency, acceptance or RESOURCES change; no version steps.
Delta RC-D-005 (approved 2026-10-30, Simone, chat "approved! go forth"; text `planning/deltas/RC-D-005.md`; record `planning/t010/t010-rulings.md`; clean copy `planning/t010/RC-D-005-clean-copy.md`): codebook release 2.7 re-signed at sha256 `f0b1348cddbbe1ab0de8e16b80dae64a3e3400fe71788a6673f5cfc52348c72f` after T-013's checks failed on `d24bbc7c…` (superseded, never used for a row); SPEC v001.9: R-007, R-015, R-040, R-041, R-044, R-045, R-074 (re-scrape under 200 characters), R-076 (every stored page), C-004. PLAN: T-010, T-013, T-016 (re-pilot scope), T-020, T-029, T-072. No RESOURCES change; no version steps.
Delta RC-D-006 (approved 2026-10-31, Simone, chat 2026-10-31 "approve delta"; text `planning/deltas/RC-D-006.md`): T-014 write claim widened to `g3o/scrape/render.py` and the record-building hunks of `g3o/scrape/fetcher.py`, field rules 7a-10a; T-012 done condition (version-pin test `xfail(strict=True)` naming T-035, 13a) and owner assignment (12a); T-016 and T-002 results recorded (run by Simone 2026-10-31); T-020 estimator constants (2 a); T-061 outputs column. No SPEC, RESOURCES or codebook change.
Delta RC-D-008 (approved 2026-10-31, Simone, chat "delta approved"; rulings "A a; accept all"; text `planning/deltas/RC-D-008.md`): T-012 inventory owners assigned (12a); write claims widened on T-012, T-022, T-026, T-028, T-035, T-090; the OpenAI Stage 6 path is retired by T-026 (A a). No SPEC, RESOURCES or codebook change.

Prepared by: session `20261028-claude-v2-20be995c13d4020f` (Claude Code, claude-opus-5-5, researcher persona) under `planning-adjudication-protocol.md` v0.3; task cards converted by three forks of that session from the Plan-Draft cards and the integrator's delta brief, then assembled and checked by the parent.
Base refs (fetched 2026-10-28): G3O `origin/main` `375f1ff` (Plan-Draft used `c6349d6`; #135 since changed `g3o/run/presweep/orchestrator.py` and `tests/test_presweep.py`); g3o-api `origin/main` `acdb030`; g3o-website `origin/main` `282ca6a`. Local G3O checkout is on `perf/validate-jev-parallel`; work branches from `origin/main`.
Path notes: paths marked † are proposed names, confirmed by the executing engineer; a rename is a mechanical delta.


Current continuation (2026-11-01): sole integrator 20261101-codex-v2-62e267ac31cb419f; authoritative local branch planning/r11-rcd009 at C:/Users/spaci/worktrees/G3O-orch-20261101. Prior governance 3b98b92 verified unchanged before approved startup B. T-012 local scope remains proposed verified. T-027 local library independently verified at 6868825; no push, merge, deploy or next-card launch. See handoffs/T-027-local-verification.json. SPEC v001.14 and RC-D-010 are unchanged.

RC-D-009 execution overlay: T-050A contract milestone PI-approved. T-012 Q2a PROPOSED VERIFIED at 6cbd551, with explicit Windows I/O test qualification; T-027 local library independently verified at 6868825 after that milestone; RC-D-010 applied and the no-rule 2.7 projection bypass corrected. Graph T-050 node is remaining T-050B: implemented T-012/T-027 conformance plus separately authorized delivery and Colin acceptance. T-028 retains B and integrated upstream inputs. No API/site/runtime readiness follows from fixtures.

Approved claim overlay: T-012 additionally owns the Q2a writer subset and the three exception/import test files; T-028 owns remaining writer/integrity work sequentially. T-035 removes temporary exceptions only at the final pin step.

## Fixed decisions and preserved strengths

PI rulings (Stage 5, 2026-10-28; verbatim answers in `Stage5-Rulings.md`):

- DEC-001 a: correction layer = new g3o-api correction tables linked to original observation ids + most-recent projection view; loader reuses the `scripts/backfill_verdicts.py` safety pattern (dry-run default, `--apply`, shared parse function, explicit refresh with watermark check). Rejected: c (in-place UPDATE breaks R-073, cannot carry 1:N activities), b / b′ (run rows conflict with C-005 and wave windows; silent-miscount risk).
- DEC-002 a: first-class `backfill` command, Stages 4-7 on a fixed list from stored pages, no re-triage.
- DEC-003 b: link following is a separate follow-up leg after pass 1, ≤3 hops; option d closed by RC-D-001 (B): Message Batches for full runs, sync for testing.
- DEC-004 a: jev answers in per-institution JSON artifacts + DB columns (confidence, model id, request id) + full distribution in jsonb; the API does not serve the distribution.
- DEC-005 a: explicit `contract_version` column on every CSV / DB row. RC-D-002 N24 (r2#32): becomes the codebook release label, plus the setup pointer and `evidence_channel` (SPEC R-050 v001.6).
- DEC-006 c: synthetic fixtures for mechanics, real pages for verdicts / CX (agent then PI labels).
- DEC-007 a: pinned fuzzy-match library (rapidfuzz); threshold from T-003, PI approves (Q-020 b).
- DEC-008 c: page chunker splits by estimated tokens, halve-and-retry fallback.
- DEC-009 a: free-text routing table (SPEC R-006 note). Superseded by RC-D-002 N24 (r2#28): the per-item `coder` column in the codebook (SPEC R-006, R-007 v001.6).
- DEC-010 a: nano returns character spans only; jev pass 2 sees the page with the span marked.
- DEC-011 a + item 27: 400 = 100 per stratum; Sonnet 100 = 25 per stratum, fixed seed; overall figures weighted.
- DEC-012 a: integrator = a researcher session acting for the PI, started by Simone; sole writer of SPEC / RESOURCES / PLAN / CHANGELOG / delta log.
- DEC-013 a: labels extract v2.7 + validate v1.5. Amended by RC-D-002 C3 a (N24): the two labels are recorded only in the setup record; each row carries one codebook release label.
- DEC-014 b: procurement delta after the fixture run passes (T-041; T-044 since RC-D-047), before deployment. RC-D-038 138 a: T-060 is not blocking for T-071 (post-hoc), accepted before T-095 (Q210 b); RC-D-040 P5 a keeps it after the narrowed T-041.
- DEC-015 a: API default most recent row; older rows via history parameter / endpoint.
- DEC-016 c: full supporting text in API; website display cap (value set by PI after T-003). Unchanged (RC-D-002 N24, r2#17).
- DEC-017 b: agent read compares institution verdict + page verdicts; agents read blind.
- DEC-018 b: rewrite consolidation against jev Stage 6; `052fcb2` reference only, its 30 fixtures as tests.
- SD-g: both R-086 inferences confirmed.
- Items 20 a (all pages of unclear institutions), 21 b (ordinary runs load hidden until release), 22 b (per-institution URL cap), 23 i/ii (transfer owners on top of the 400; `none` owners included), 24 b (keep waves; PI opens windows), 25 i/ii (GitHub issues to Colin; engineer fallback), 26 a (§4.3 in v2.7), 27 (100 per stratum) — carried into SPEC v001.4.

Mechanical (unchanged from Plan-Draft §1): DEC-019 freeze record from public API `meta.coverage`; DEC-020 one feature branch per card into `reclass/v2.7`† (integration branch since 2026-11-16: `reclass/o1116-night`, successor of `reclass/o1112-combined`; RC-D-041); DEC-021 pins are regenerated once, at the final integration step (T-035, moved from T-030 after the second review); DEC-022 agent-read model ids recorded at T-081 launch.

Global red line added 2026-10-28 (Simone, `~/.claude/CLAUDE.md` red line 4): agents never run anything that costs money. Every paid step (jev, extractor Batch/sync, VM compute) is prepared by the card's agent with the exact command and a cost estimate and run by Simone as a one-line `! <command>`. Applies to T-002, T-016 (RC-D-002 N28), T-041, T-044, T-072, T-073, T-096; T-081 carries a decision point on whether the Claude subagent swarm counts.

Preserved strengths (Plan-Review): per-card stop/continue and spec-delta rules; sole integrator per shared surface; T-096 / Stage 8 reconciliation; complete gate list for paid / SSH / DB / push / deploy / external; T-072 smoke never touches the live DB; the plan proposes spec fixes without editing; R-083 / C-006 guarded.

## Finding disposition ledger

| Finding | Disposition | Evidence/reason | Plan change | User decision |
|---|---|---|---|---|
| PF-001 | ACCEPT-MODIFIED | T-022 runs before pass 2, so nothing produced quotes for activity-level codes (R-040) | New T-032 (pass-2 supporting-text call) after T-023; T-024 requires T-032 | procedural default accepted 2026-10-27 |
| PF-002 | ACCEPT | Confirmed: `g3o/extract/batch.py:49` `DEFAULT_TEXT_CAP_CHARS = 60_000` (head+tail) loses mid-page quotes; R-044 needs the quote from the producing chunk | T-022 and T-032 extract per chunk; the cap does not apply on the v2.7 path; edge T-020→T-022 added | procedural default |
| PF-003 | USER-DECISION → resolved | Unreclassified pages would keep 4-value answers inside a reclassified institution | SPEC R-076 v001.4: all pages of unclear institutions; T-001, T-029, T-072 scope widened | item 20 a |
| PF-004 | ACCEPT | Confirmed: g3o-api `scripts/ingest.py` upserts `ON CONFLICT (run_id, institution_uid, source_id) DO UPDATE` (L105, L162) | Fresh release id, never an original run_id (T-029, T-052 guard); T-054 rehearsal on a branch cut from live; T-074 pre-load snapshot | procedural default |
| PF-005 | USER-DECISION → resolved | DEC-001 c breaks R-073 / G-001; b conflicts with C-005 and wave windows | DEC-001 a in T-050, T-051, T-052, T-074 | DEC-001 a |
| PF-006 | ACCEPT | Back-fill rows would be public before the PI audit | Release flag (SPEC R-056): T-050/T-051/T-052 implement; new T-055 takes the schema and ingest live before deploy so ordinary v2.7 runs load hidden; T-074 loads back-fill hidden; T-095 releases | procedural default; item 21 b |
| PF-007 | ACCEPT | No owner for `v_wave_*` views, materialized aggregates, `sql/013..020`, refresh; `sql/007` trigger does not fire on UPDATE (per `backfill_verdicts.py` header) | T-050 specifies, T-051/T-052 (Colin) own; T-054 and T-074 run explicit refresh + watermark check | procedural default |
| PF-008 | ACCEPT | Wave-5 wait sat on T-070 only; deploy could precede wave-5 publication | T-071 carries an external gate: wave 5 `r20261023T134656Z-be8a` published | procedural default |
| PF-009 | USER-DECISION → resolved | Ordinary runs between deploy and release were unplanned | Ordinary v2.7 runs load hidden until release (R-056); T-052, T-095 | item 21 b |
| PF-010 | USER-DECISION → resolved | Link fan-out unbounded within 3 hops | SPEC R-032 v001.4 per-institution URL cap; T-002 measures fan-out; T-025 implements + records cap reached; PI sets the value | item 22 b |
| PF-011 | USER-DECISION → resolved | No mechanism for the 114 transfers; owners may be `none`; sample placement unclear | New T-034 (WS10 transfer path); T-070 draws the 45 owners incl. `none`; T-080 adds a transfer stratum on top of the 400; SPEC R-077, R-086, N-001 v001.4 | item 23 i, ii |
| PF-012 | USER-DECISION → resolved | Agent read not blinded; audit load unstated | T-081 blind read (verdict + page verdicts); T-082 reports the disagreement count = PI audit load | DEC-017 b + blind |
| PF-013 | ACCEPT | Agent-read traceability missing | T-081: input manifests, prompt hash, identical inputs across models, transcripts kept, per-record model id; page pull under SSH gate | procedural default |
| PF-014 | ACCEPT-MODIFIED | Unclaimed enum / contract touchpoints across 3 repos (34 G3O files) | T-012 chunk 1 inventories every touchpoint and the integrator assigns each file to one card before chunk 2; g3o-api / website files to T-050..T-053; procurement to T-060 | procedural default |
| PF-015 | USER-DECISION → resolved | "Most recent row" replaced per-wave latest-run-wins; w001 expires 2027-01-01 | Keep waves for ordinary runs, correction rows wave-free (T-050/T-052); T-097 standing check that a window is open beyond 2027-01-01 | item 24 b |
| PF-016 | ACCEPT | ~8 sequential Batch rounds per run; no runtime estimate | T-002 measures rounds and latency; DP in T-025 for sync vs Batch (DEC-003 d) | DEC-003 option d deferred to T-002 |
| PF-017 | ACCEPT | Droplet disk unchecked | T-001 records free disk and run-dir footprint; T-071 re-checks | procedural default |
| PF-018 | ACCEPT | No e2e on the integrated back-fill path | New T-035 merges T-029 and T-034, owns the `cli.py` hunks, runs the e2e through new-run, back-fill and transfer entry points and regenerates pins once; T-041 runs fixtures through the new-run path; T-043 through the back-fill and transfer paths (RC-D-040, Q184 a) | procedural default |
| PF-019 | USER-DECISION → resolved | Colin lanes labelled slack; channel and fallback unstated | Colin lane on the critical path (T-050→T-051→T-052→T-054→T-071); GitHub issues on g3o-api / g3o-website; fallback engineer session under PI sign-off | item 25 i, ii |
| PF-020 | ACCEPT | No notice to the locked validation plan (BL-001) | New T-061 (notice to the validation plan's integrator), required before T-071 | procedural default |
| PF-021 | ACCEPT | Spec-changing options were unlabelled | Labels applied in the 2026-10-27 relay; every chosen option that changes the SPEC is carried in SPEC v001.4 | none further |
| PF-022 | ACCEPT | DEC-014 a impossible under the T-012 edge; delta lacked mapping, pins, §4.3 status | DEC-014 b: edge T-041→T-060; T-060 delta lists old→new mapping, pins (extract v2.7, validate v1.5), §4.3 status (R-087) | DEC-014 b, item 26 a |
| PF-023 | ACCEPT | g3o-api `scripts/export_bulk.py` and the #175 README not updated | T-050 specifies, T-052 updates `export_bulk.py` + `test_export_bulk.py`; T-090 updates the #175 README | procedural default |
| PF-024 | USER-DECISION → resolved | Both chunker options were byte-based; jev's limit is tokens | DEC-008 c in T-020; T-002 calibrates the estimator (soft edge) | DEC-008 c |
| PF-025 | ACCEPT | Stale SPEC version and g3o-api ref in Plan-Draft header | Header: SPEC v001.4; g3o-api `acdb030`; G3O `375f1ff` | none |
| PF-026 | ACCEPT | Edge errors: T-050→T-028, T-020→T-022; soft vs hard edges | Both edges added as hard; only T-002→T-020 is soft (estimator calibration) | none |
| PF-027 | ACCEPT | Missing rerun agreement criterion, cap-reached record, full-set projection | T-096 agreement criterion; T-025 / T-072 cap-reached record; T-072 full-set cost / runtime projection | none |
| RV2-C1 | ACCEPT | Second review (fresh-context subagent, 2026-10-28): migration 021 reached live only at T-074 (W19 then), after the T-071 deploy, so ordinary v2.7 runs could not load hidden (item 21 b, R-056); T-052 gate named production while its done condition was staging | New T-055 (pre-apply snapshot, 021 live, production ingest deploy, hidden-row and v2.5-ingest checks) between T-054 and T-071; T-052 gate staging only | entailed by item 21 b |
| RV2-H1 | ACCEPT | T-030 e2e needed the back-fill entry point built later by T-029; no card merged T-029/T-034 or owned their `cli.py` hunks; pins regenerated before those merges | New T-035 (see PF-018); T-030 new-run only; T-031, T-041 require T-035 | none |
| RV2-H2 | ACCEPT | T-051 self-check wrote to a disposable Neon branch with no gate | PI gate on every Neon branch creation, snapshot and DB write (T-051, T-054, T-055, T-074) | none |
| RV2-M1 | ACCEPT-MODIFIED | Neon branch / compute billing was unverified | Simone confirmed 2026-10-28 that Neon branches and snapshots are free ("1 free"); agents run those commands under the existing PI DB-write gates | Neon billing: free |
| RV2-M2 | ACCEPT | T-096 used SSH without a gate | SSH gate added; rerun output loads to no DB | none |
| RV2-M3 | ACCEPT | T-083 and T-095 shared W23 though T-095 requires T-083 | Waves re-laid: T-083 W25, T-095 W26, T-096 W27 | none |
| RV2-M4 | ACCEPT | T-003 consumed quotes T-002 never produced | T-002 adds a nano quote leg inside its paid gate | none |
| RV2-M5 | ACCEPT | T-054 rehearsed on fixture output with no original observation ids | T-043 (from T-041, RC-D-040 Q184 a) adds a ≤5-institution real-id back-fill subset (paid, Simone-run) feeding the T-054 real-id step before T-074 (Q211 b) | none |
| RV2-M6 | ACCEPT | T-022 limited pass-1 quotes and follow-up links to the 5 R-003 verdicts, below R-040 / R-030 / R-031 / R-006 | T-022: quotes for every positive/substantive page code on every page (Q-010 a), links for every incomplete page, segmentation only on the 5 verdicts, free-text values carry support | entailed by SPEC |
| RV2-M7 | ACCEPT | R-043, R-051, R-055, R-087 had no real check | Checks added to T-054, T-095, T-031 | none |
| RV2-M8 | ACCEPT | Cards named the shared checkout (on `perf/validate-jev-parallel`) as cwd | Every engineer card uses its lane worktree `C:/Users/spaci/worktrees/G3O-<lane>/`† | none |
| RV2-L1..L7 | ACCEPT | Chunker path mismatch; T-061 RS-016→RS-033; T-021 input vs hard edge; DP-005 vs signed-contract inputs; #175 README repo; transfer stratum weighting; stale line in Stage5-Rulings.md | Fixed in the named cards and files; transfer stratum reported separately, excluded from weighted figures | none |

## Requirement traceability

Reading rule (RC-D-047): in the producer and verifier columns below, and in the card lines "Acceptance tests: … (via T-041)" and "(run in T-041)", T-041 means the fixture run. From RC-D-047 the run that counts is T-044 (the r17 fixture set); T-041 holds the r16 runs.

| Spec ID | Producer task/output | Verifier/review evidence | Status |
|---|---|---|---|
| G-001 | T-010..T-034, T-051..T-053, T-095 | T-096 | mapped |
| G-002 | T-022, T-032, T-024 | T-041, T-082 (A-002) | mapped |
| G-003 | T-029, T-073, T-074 | T-074 (A-005), T-096 | mapped |
| G-004 | T-095 (single versioned state), T-052 export_bulk, T-090 #175 README | T-096 | mapped (guard N-006) |
| G-005 | T-011, T-021, T-023 | T-095 (A-009) | mapped |
| D-001 | T-010, T-013, T-011, T-012 | T-031, PI gate T-010 (A-001), CI drift check (T-013) | mapped |
| D-002 | T-020..T-030, T-032, T-034 | T-031, T-041 | mapped |
| D-003 | T-029, T-034, T-070, T-072..T-074 | T-074, T-082, T-096 | mapped |
| D-004 | T-051..T-053, T-095 | T-054, T-095 (A-007) | mapped |
| D-005 | T-080..T-083 | T-083 (A-008) | mapped |
| D-006 | T-090 | PI (A-017) | mapped |
| D-007 | T-050 | Colin acceptance (A-019) | mapped |
| D-008 | T-060 | procurement integrator (A-018) | mapped |
| D-009 | T-062 | AI-text-detection owner acceptance | mapped (RC-D-002 N35) |
| D-010 | T-063 | multilingual subproject reply | superseded by T-064 (RC-D-020) |
| R-001 | T-021, T-023, T-026 | T-031 (no nano output read as a code) | mapped |
| R-002 | T-011, T-021, T-010 (`content_data` stays a page question, RC-D-003) | T-041 (A-011) | mapped |
| R-003 | T-022 (spans), T-023, T-024 (`no` on non-GenAI pages, RC-D-003) | T-041 (A-003) | mapped |
| R-004 | T-011, T-023, T-010 (allowed-pairs table, RC-D-003) | T-041 (A-003) | mapped |
| R-005 | T-026, T-028, T-052, T-053 (published `unknown`, RC-D-003) | T-041 (A-010) | mapped |
| R-006 | T-011 (Choice), T-022 (nano), T-024 (deterministic) per DEC-009 a (superseded by the codebook coder column, RC-D-002 row 5) | T-041, T-082 | mapped |
| R-007 | T-010 (items), T-013 (schema, generators, CI) | T-031, CI drift check, A-001 linkage | mapped (RC-D-002 N35) |
| R-008 | T-011 (round / gate order), T-021, T-023 | T-041 | mapped (RC-D-002 N35) |
| R-010..R-014 | T-010, T-011, T-023, T-026, T-052, T-053 (one published relationship column, RC-D-003) | PI gate T-010 (A-001), T-041 | mapped |
| R-015 | T-010, T-012, T-028, T-051, T-052, T-053 (published `unknown`, RC-D-003) | T-041 (A-011), T-031 | mapped |
| R-016 | T-010, T-011 | T-041 (A-012) | mapped |
| R-017 | T-010, T-011, T-022 (segmentation), T-023, T-026 | T-016, T-041 (A-003) | mapped (RC-D-002 N35) |
| R-020..R-024 | T-011, T-021, T-023, T-024 | T-041 (A-020) | mapped |
| R-025 | T-010 (re-signed CX version), T-011 | T-016 (re-pilot), T-031 (byte diff vs the re-signed CX version, RC-D-002 row 39) | mapped |
| R-026 | T-027, T-051 | T-041, T-082 (A-013) | mapped |
| R-030 | T-011, T-021 | T-041 (A-004) | mapped |
| R-031..R-034 | T-022, T-025 (hop limit + URL cap) | T-041 (A-004) | mapped |
| R-035 | T-025, T-029 | T-074 (A-014) | mapped |
| R-036 | T-025, T-051, T-074 | T-074 (A-006 diff + denominator check) | mapped |
| R-040 | T-022 (pass 1), T-032 (pass 2), T-028 (skipped-item copies internal, RC-D-003) | T-041 (A-002) | mapped |
| R-041 | T-024, T-027, T-012 (companion items, RC-D-003) | T-041, T-082 | mapped |
| R-042 | T-003, T-024 | T-003 PI gate (Q-020 b), T-082 (A-002) | mapped |
| R-043 | T-028, T-052 (full text), T-053 (display cap) | T-095 (A-007) | mapped |
| R-044 | T-020, T-022, T-032, T-011, T-021, T-023, T-026, T-015 (RC-D-003) | T-041 (A-021) | mapped |
| R-045 | T-010, T-013, T-012, T-020 (`_NA_`, temporary part answer, RC-D-003) | T-031 | mapped (RC-D-002 N35) |
| R-050 | T-012, T-028, T-051 (`contract_version`) | T-095 (A-007) | mapped |
| R-051 | T-051..T-053 (projection, history parameter) | T-054, T-095 (A-007) | mapped |
| R-052 | T-050, T-052, T-053 | A-019, T-095 | mapped |
| R-053 | T-053 (Q-021 a residual) | T-095 | mapped |
| R-054 | T-053 (guard) | T-095 (A-009) | mapped |
| R-055 | T-051, T-052; T-097 wave-window check | T-054, T-095 | mapped |
| R-056 | T-050, T-051, T-052 (release flag), T-074 (load hidden), T-095 (release) | T-054, T-095 | mapped |
| R-057 | T-050, T-028, T-052, T-053 | T-095 (A-007) | mapped (RC-D-002 N35) |
| R-058 | T-012 (local storage), T-024 (e-mails), T-028, T-052, T-053 | T-095 (A-007) | mapped (RC-D-002 N35) |
| R-059 | T-014, T-029 (`text_source`), T-028, T-090 (translation table, methods note) | T-095, A-017 | mapped (RC-D-002 N35) |
| R-070 | T-070 (DEC-019) | T-074 (A-005) | mapped |
| R-071 | T-070 (filter, transfer-owner exception) | T-074 | mapped |
| R-072 | T-073 | T-074 | mapped |
| R-073 | T-051, T-074 | T-054, T-074 (A-006) | mapped |
| R-074 | T-001, T-029 | T-074 (A-015) | mapped |
| R-075 | T-029, T-074 | T-074 (A-005) | mapped |
| R-076 | T-001 (counts), T-029 (all pages) | T-072, T-074 | mapped |
| R-077 | T-034, T-070, T-074 | T-074 (A-022), T-081 | mapped |
| R-080 | T-082 | T-083 (A-008) | mapped |
| R-081 | T-024 | T-082 (A-016) | mapped |
| R-082 | T-080, T-081, T-083 | T-083 | mapped |
| R-083 | T-082 | T-083 | mapped |
| R-084 | T-040, T-041 | PI (A-020) | mapped |
| R-085 | T-060 | A-018 | mapped |
| R-086 | T-080, T-081, T-082 | T-083 | mapped |
| R-087 | T-010 (§4.3 text), T-060 | T-031, A-018 | mapped |
| R-090 | T-090, T-015, T-062 (date-origin map, RC-D-003) | PI (A-017) | mapped |
| A-001 | T-010 | PI | mapped |
| A-002 | T-082 | PI | mapped |
| A-003 | T-040, T-041 | T-041 | mapped |
| A-004 | T-040, T-041 | T-041 | mapped |
| A-005 | T-074 | PI | mapped |
| A-006 | T-054 (rehearsal), T-074 | PI | mapped |
| A-007 | T-095 | PI | mapped |
| A-008 | T-083 | PI | mapped |
| A-009 | T-095 | agent | mapped |
| A-010 | T-040, T-041 | agent | mapped |
| A-011 | T-040, T-041 | agent + PI | mapped |
| A-012 | T-040, T-041 | PI | mapped |
| A-013 | T-041, T-082 | agent | mapped |
| A-014 | T-074 | agent | mapped |
| A-015 | T-074 | PI | mapped |
| A-016 | T-082 | PI | mapped |
| A-017 | T-090 | PI | mapped |
| A-018 | T-060 | PI | mapped |
| A-019 | T-050 | PI | mapped |
| A-020 | T-040, T-041 | agent + PI | mapped |
| A-021 | T-040, T-041 | agent | mapped |
| A-022 | T-034, T-074 | PI | mapped |
| C-001 | T-022, T-023 (spans only, DEC-010 a); T-022, T-032 (named selections, RC-D-002 row 33) | T-031 (incl. the named selections, RC-D-002 N30) | enforced by review |
| C-002 | Simone-run paid steps: T-002, T-016, T-041, T-043, T-044, T-072, T-073, T-096; T-081 per DP | integrator | gate |
| C-003 | all cards | integrator | gate |
| C-004 | T-020; T-026 (pooled Stage 6 split, RC-D-002 row 34) | T-041 (A-021, A-010) | enforced by test |
| C-005 | T-034, T-051, T-074 | T-074 denominator check | enforced by check |
| C-006 | T-040, T-080, T-082 | T-031 (grep for pilot v1 inputs) | enforced by review |
| C-007 | T-012, T-013 (release versioning), T-030, T-060, T-062 (DEC-013 a as amended by C3 a) | T-031 (pin test) | enforced by test |
| C-008 | all | T-031 (no write path under `inputs/`) | boundary |
| N-001 | T-070 filter (transfer-owner exception) | T-074 | guard |
| N-002 | T-081 scope note | integrator | guard |
| N-003 | T-053 | T-095 (A-009) | guard |
| N-004 | T-025, T-029 | T-031 (diff scope) | guard |
| N-005 | T-034 (only the 114) | T-031 | guard |
| N-006 | T-095 boundary | integrator | guard |
| N-007 | T-082, T-090 boundary | integrator | guard |

## Lanes

| Lane | Display name | Persona |
|---|---|---|
| researcher | You | researcher (human) |
| integrator | Plan integrator | researcher (agent session acting for the PI, DEC-012 a) |
| eng-a | Engineer A | engineer |
| eng-b | Engineer B (code integrator) | engineer |
| eng-c | Engineer C | engineer |
| colin | Colin (API / website) | Colin; fallback engineer under PI sign-off |
| reviewer | Independent reviewer | engineer or researcher, fresh context, read-only (T-096) |
| berivox | Berivox review (Harsh, Geet) | human reviewers (RC-D-001 D): T-031, plus non-blocking review of card PRs into `reclass/v2.7`† after merge; findings as GitHub issues labelled `reclass-v2.7` |
| quality | Agent-read coordinator | researcher |

## Task graph

| Task | Lane | Waves | Status | Requires | Soft | Enables | Resources | Delivers | Write claim | Researcher gates | Acceptance IDs |
|---|---|---|---|---|---|---|---|---|---|---|---|
| T-001 | eng-b | W1 | verified | none | none | T-029, T-072 | RS-004, RS-006, RS-007, RS-025, RS-036 | none | spikes folder (`count-backfill.json`, `SPIKE-T001*`); droplet `~/reclass-spike-*/` | PI authorises read-only droplet SSH | A-015 |
| T-002 | eng-c | W2 | verified | T-010, T-013 | none | T-003, T-021, T-025 | RS-004, RS-008, RS-009, RS-012, RS-015, RS-024, RS-031 | none | spikes folder, files prefixed `SPIKE-T002*` | PI approves the paid spike budget; Simone runs the paid command (red line 4, ruling 2026-10-28) | A-004, A-021 |
| T-003 | eng-c | W3 | verified | T-002 | none | T-024 | RS-009, RS-011, RS-025 | none | spikes folder, files prefixed `SPIKE-T003*` | PI approves metric and threshold (Q-020 b) and sets the website display cap (DEC-016 c); calibration labels per RC-D-014 (jev 4+ or the 80% rule); the jev scoring run is paid and run by Simone via `!` | A-002 |
| T-010 | integrator | W1 | complete | none | T-013 | T-002, T-011, T-012, T-016, T-022, T-040, T-050, T-060, T-061, T-063, T-064, T-090 | RS-004, RS-010, RS-011, RS-024, RS-026, RS-039 | D-001 | `codebook/codebook.yaml`† and the three (generated) contract files | PI writes or line-edits every coding rule; PI approves the item template (r2#59) and signs the CX items in one batch signature (CX-01.3†, RC-D-004); PI signs the codebook hash (A-001); push gate | A-001 |
| T-011 | eng-a | W3 | in-progress | T-010, T-013, T-016 | T-064 | T-015, T-021, T-023, T-026 | RS-013, RS-024 | none | `g3o/classify/questions/v27/`† | PI approves question wording that is not verbatim contract or CX text; push gate | A-011, A-012 |
| T-012 | eng-b | W2 | verified (local verification; not complete) | T-010, T-013 | none | T-015, T-021, T-022, T-024, T-026, T-027, T-028, T-050, T-060, T-090 | RS-010 | none | `contract.py`, `schema.py`, enum modules, schema test; inventory; Q2a writer/tests; instrument/storage modules, fixtures and narrow integrity compatibility; import/telemetry/reproducibility tests (RC-D-009); `g3o/report/health.py`, `g3o/report/outcomes.py`, `g3o/common/institution_report.py`, `g3o/persist/__init__.py` and their tests; `tests/test_contract.py`, `tests/test_consolidated_contract.py`, `tests/test_adversarial_llm_outputs.py`, `tests/test_genai_definition_adherence.py`, `tests/test_uid_stamping.py`; the v2.5-column hunk of `g3o/codebook/checks.py` (line 889 at `a5b1d30`, repointed at the frozen v2.5 list) (RC-D-008) | T-050A approved; local fixtures only; push gate | A-011, A-013 |
| T-013 | eng-b | W1 | verified | none | T-010 | T-002, T-011, T-012, T-016, T-022, T-032 | RS-010, RS-013, RS-039 | none | `g3o/codebook/`†, `codebook/schema.json`†, `tests/test_codebook*.py`†, the codebook step in `.github/workflows/ci.yml` | PI approves the item template and generator checks (r2#59); push of the branch | A-001 |
| T-014 | eng-a | W2 | complete | none | none | T-022, T-025, T-065 | RS-016 | none | `g3o/scrape/html.py`, the stored-record hunk of `g3o/run/presweep/stage_scrape.py`, their tests; `g3o/scrape/render.py` (optional `RenderedPage` fields) and the record-building hunks of `g3o/scrape/fetcher.py` (HTML path, unlocker path, page cache) (RC-D-006, PI 6a) | push of the branch | none |
| T-015 | eng-a | W4 | pending | T-011, T-012, T-022, T-027 | none | T-026, T-028 | RS-012 | none | `g3o/common/source_fields.py`† and its tests | push of the branch | none |
| T-016 | integrator | W2 | complete | T-010, T-013 | none | T-011 | RS-004, RS-005, RS-008, RS-009, RS-024, RS-031 | none | re-pilot folder `agent-workspace/2026-10-27-reclass-plan/repilot-v27/`† | PI approves the cost estimate; Simone runs the paid command via `! <command>` (red line 4); PI rules on the results | none |
| T-020 | eng-a | W1 | blocked | none | T-002 | T-021, T-022, T-023 | RS-004, RS-014, RS-024 | none | the two new files | none beyond push | A-021 |
| T-021 | eng-a | W4 | in-progress | T-002, T-011, T-012, T-020, T-027 | none | T-023, T-025, T-030 | RS-012, RS-019 | none | the new modules and tests | none beyond push | A-011, A-013 |
| T-022 | eng-c | W3 | complete | T-010, T-012, T-013, T-014, T-020 | none | T-015, T-023, T-024, T-025, T-032 | RS-015 | none | the listed extract files; install of the generated `g3o/extract/prompts/system_prompt.md` and `g3o/extract/prompts/output_contract.md` (RC-D-008) | PI approves the nano prompt text; push gate | A-003, A-021 |
| T-023 | eng-a | W5 | in-progress | T-011, T-020, T-021, T-022, T-027 | none | T-026, T-032 | RS-012 | none | the new modules and tests | none beyond push | A-003 |
| T-032 | eng-c | W6 | complete | T-013, T-022, T-023 | none | T-024, T-030 | RS-015 | none | `g3o/extract/pass2_support.py`† and its tests | PI approves the pass-2 nano prompt text; push gate | A-003, A-021 |
| T-024 | eng-c | W7 | complete | T-003, T-012, T-022, T-032, T-064 | none | T-026, T-028, T-041, T-043, T-044 | none | none | `g3o/common/support_check.py`† and its tests | push of the branch | A-002, A-016 |
| T-025 | eng-b | W5 | pending | T-002, T-014, T-021, T-022 | none | T-029, T-030 | RS-016 | none | new modules `g3o/scrape/follow.py`†, `g3o/run/presweep/stage_follow.py`† and their tests | URL cap = 10 per institution (PI, RC-D-014 S4); push of the branch | A-004, A-014 |
| T-026 | eng-a | W8 | in-progress | T-011, T-012, T-015, T-023, T-024, T-027 | none | T-028 | RS-011, RS-014 | none | the listed Stage 6 files and tests; retirement of the OpenAI Stage 6 path: the import hunk of `g3o/validate/stage_validate.py`, `g3o/validate/{client,qc,salvage}.py`, `tests/test_validate.py`, `tests/test_validate_salvage.py` (archived, PI A a), `scripts/verify_jev_validate_live.py`; install of the generated `g3o/validate/prompts/system_prompt.md` and `g3o/validate/prompts/output_contract.md` (RC-D-008) | push of the branch | A-010 |
| T-027 | eng-b | W3 | verified (local library; downstream acceptance retained) | T-012 | none | T-015, T-021, T-023, T-026, T-028, T-050 | RS-012, RS-013, RS-014 | none | new module `g3o/common/jev_record.py`† and its tests | push of the branch | A-013 |
| T-028 | eng-a | W9 | pending | T-012, T-015, T-024, T-026, T-027, T-050 | none | T-030, T-052, T-090 | RS-018 | none | `g3o/persist/writer.py` and its tests; `g3o/persist/integrity.py`, `tests/test_integrity.py` (RC-D-008); RC-D-025 P6/P7: `g3o/common/storage.py` quote-check hunks, the mechanical-final hunk of `g3o/common/jev_record.py`, new `g3o/persist/stage6_adapters.py` and its tests; internal `6_support_provenance.json` (B5 b) | push of the branch | A-007, A-017 |
| T-030 | eng-b | W10 | in-progress | T-021, T-025, T-028, T-032 | none | T-029, T-041, T-044 | none | none | instrument-binding hunks of presweep/planning.py and run manifest; the listed orchestrator, config, telemetry and e2e files; `g3o/common/credentials.py` and `g3o/common/cost_monitor.py` hunks (RC-D-021); merges of the new-run card branches into `reclass/v2.7`†; `g3o/run/presweep/v27_entry.py` and `config.v27_runtime` (RC-D-038 132 a) | push of the integration branch | none |
| T-029 | eng-a | W11 | pending | T-001, T-025, T-030 | none | T-034, T-035 | RS-017 | none | new package `g3o/run/backfill/`† and its tests | push of the branch | A-005, A-015 |
| T-034 | eng-a | W12 | pending | T-029 | none | T-035 | RS-026 | none | `g3o/run/backfill/transfers.py`† and its tests | push of the branch | A-022 |
| T-035 | eng-b | W13 | pending | T-029, T-034 | none | T-031, T-043 | none | D-002 | `g3o/cli.py` hunks, the two pin files, e2e test additions; merges of T-029 and T-034 into `reclass/v2.7`†; `g3o/common/contract_pin.py`, `tests/fixtures/run_contract/{FIELDS.md,manifest.json}`, the contract H1 template line of the T-013 generator (version token for `parse_version()`) (RC-D-008) | push of the integration branch | none |
| T-031 | berivox | W14 | pending | T-035 | none | T-072 | none | none | the review file only | none | none |
| T-040 | integrator | W2 | complete (new-run scope, Q191 a) | T-010 | none | T-041, T-044, T-043, T-042 | RS-005, RS-008, RS-009, RS-011, RS-024 | none | `tests/fixtures/v27/`† and the label sheet | an agent labels expected values for real-page fixtures and jev scores them (RC-D-014 P4; replaces PI labelling) | A-003, A-004, A-010, A-011, A-012, A-020, A-021 |
| T-041 | eng-b | W11 | superseded | T-024, T-030, T-040, T-065 | none | none | RS-031 | none | the fixture-run folder | PI approves the cost estimate and runs the paid fixture run via `! <command>`; PI rules on fixture failures; PI posts the g3o_validation#3 notice before this first paid v2.7 run | A-003, A-004, A-010, A-011, A-012, A-013, A-020, A-021 |
| T-044 | eng-b | W11 | blocked | T-024, T-030, T-040, T-065 | T-071 | T-043, T-054, T-060, T-075 | RS-031 | none | the fixture-run folder, `r17/`† | PI approves RC-D-048 to RC-D-051 (r18 signed 2026-11-24); owner lands and deploys; PI approves the dry estimate and runs the paid fixture run via `! <command>` (cap USD 5); PI rules on fixture failures | A-003, A-004, A-010, A-011, A-012, A-013, A-020, A-021 |
| T-043 | eng-b | W14 | blocked | T-024, T-035, T-040, T-044, T-065 | none | T-072, T-074 | RS-031 | none | the fixture-run folder (`backfill/`†, `real-id-subset/`†) | PI approves the cost estimate and runs the paid fixture run and the real-id subset via `! <command>`; SSH to read the subset's stored pages needs PI authorisation; PI rules on fixture failures | A-003, A-004, A-010, A-011, A-012, A-013, A-020, A-021, A-022 |
| T-042 | eng-b | W11 | pending | T-040 | T-044 | none | none | none | the injected-fixture adapters and their tests†; `injected/`† results | push of the branch; tests on Cloud Build | A-004, A-010, A-011, A-021 |
| T-050 | integrator | W4 | in-progress | T-010, T-012, T-027 | none | T-028, T-051 | RS-020, RS-023 | D-007 | `C:/Users/spaci/repos/G3O/planning/handoffs/D-007-interface-spec.md`† | A approved; B implementation conformance and Colin acceptance; PI authorizes send; posting the GitHub issues is an external message | none |
| T-051 | eng-c | W5 | pending | T-050 | none | T-052, T-054 | RS-020 | none | `sql/028*`, `sql/down/028*`, `scripts/load_corrections.py`† | PI authorises creation of and writes to the disposable branch used by this card's self-check; Neon branch creation, snapshots and writes each need a named PI gate; Neon branches and snapshots are free (Simone, 2026-10-28), so the agent runs these commands itself once the PI gate has passed; live apply is the T-055 gate; push on Colin's branch | none |
| T-052 | eng-c | W10 | pending | T-028, T-051 | none | T-053, T-054, T-055, T-074 | RS-023 | none | the files listed in Outputs (eng-c: Ingest, API worker; Colin: Aggregates, Bulk export, contract doc; RC-D-038 147 a) | deploy to staging only (production deploy is T-055); push of the g3o-api branches | none |
| T-053 | colin | W11 | pending | T-052 | none | T-095 | RS-022 | none | Colin's files listed in Outputs | PI approves public copy and the display cap value; deploy gate | none |
| T-054 | eng-b | W15 | blocked | T-044, T-051, T-052 | T-043 | T-055, T-074 | none | none | the disposable Neon branch; rehearsal folder† | PI authorises creation of and writes to the disposable branch; Neon branch creation, snapshots and writes each need a named PI gate; Neon branches and snapshots are free (Simone, 2026-10-28), so the agent runs these commands itself once the PI gate has passed | none |
| T-055 | eng-c | W16 | blocked | T-052, T-054 | none | T-074 | none | none | live DB schema (migration 028); production worker; golive folder† | PI authorises the live DB write (snapshot + apply) and the production deploy; Neon branch creation, snapshots and writes each need a named PI gate; Neon branches and snapshots are free (Simone, 2026-10-28), so the agent runs these commands itself once the PI gate has passed | none |
| T-060 | integrator | W15 | pending | T-010, T-012, T-044 | none | T-095 | RS-029 | D-008 | `planning/handoffs/D-008-procurement-delta.md`† | PI approves delta text; posting and email are external | none |
| T-061 | integrator | W2 | complete | T-010 | none | T-071 | RS-033 | none | `planning/handoffs/validation-notice.md`†; GitHub issue `simonepaciphd/g3o_validation#3` plus Simone's e-mail (DP-063; RC-D-006) | PI approves the notice text | none |
| T-062 | integrator | W18 | pending | T-071 | none | none | RS-038 | D-009 | `planning/handoffs/D-009-ai-text-delta.md`† | PI approves delta text; sending is external | none |
| T-063 | integrator | W2 | superseded | T-010 | none | none | RS-040 | D-010 | `planning/handoffs/D-010-multilingual-heads-up.md`† | PI approves the text; sending is external | none |
| T-064 | eng-c | W3 | complete | T-010 | none | T-024 | RS-008, RS-009 | none | `g3o/extract/years.py`†, `tests/test_years_v27.py`†, spikes folder `SPIKE-T064*` | push of the branch | none |
| T-065 | eng-a | W3 | complete | T-014 | none | T-041, T-043, T-044 | none | none | `g3o/scrape/fetcher.py` (routing block only), `g3o/scrape/docx.py`†, `g3o/scrape/readability.py`†, `tests/test_scrape_binary_route.py`† | push of the branch (DP-065a/b ruled, RC-D-018) | none |
| T-066 | eng-a | W16 | complete | none | none | T-071 | RS-016 | none | `g3o/scrape/unlocker.py`, `tests/test_unlocker.py`, the mock hunk of `tests/test_spend_all_apis.py` | push of the branch | none |
| T-071 | eng-a | W17 | complete | T-061, T-066 | T-031, T-060 | T-062, T-070, T-075 | none | none | droplet checkout; deploy folder† | PI approves merge and deploy; SSH authorisation; external gate — wave 5 published | none |
| T-075 | eng-a | W18 | verified | T-044, T-071 | none | T-076 | RS-026, RS-030 | none | wave-6 frame, run dir and archive; re-pinned wave scripts† | PI approves the cost estimate (own 20-institution smoke projected to 92k, inside the $3,500 envelope; wave-5 resume spend recorded first) and runs the paid command via `! <command>` (red line 4); SSH authorisation; Serper balance; T-097 confirms an open wave window | none |
| T-076 | eng-a | W19 | verified | T-075 | none | T-070 | RS-026, RS-030 | none | wave-7 frame, run dir and archive† | as T-075; the T-072 per-92k figure gates T-076 if T-072 has run, else T-075 actuals; stop at the $4,250 envelope (RC-D-054) | none |
| T-070 | eng-a | W20 | blocked | T-071, T-076 | none | T-072 | RS-026, RS-030 | none | freeze folder† | PI confirms the freeze date | none |
| T-072 | eng-a | W21 | blocked | T-001, T-031, T-043, T-070 | none | T-073 | none | none | smoke run dir; smoke folder† | paid run — the agent prepares the exact command and cost estimate and Simone runs it via `! <command>` (red line 4, 2026-10-28); SSH authorisation; PI reviews the smoke report | none |
| T-073 | eng-a | W22 | blocked | T-072 | none | T-074 | none | none | back-fill run dir | paid run — the agent prepares the exact command and a cost estimate from the T-072 projection, and Simone runs it via `! <command>` (red line 4); SSH authorisation | none |
| T-074 | eng-a | W23 | blocked | T-043, T-052, T-054, T-055, T-073 | none | T-080, T-082, T-095 | none | D-003 | live DB under the release id; reconciliation folder† | PI approves live writes (snapshot + load); Neon branch creation, snapshots and writes each need a named PI gate; Neon branches and snapshots are free (Simone, 2026-10-28), so the agent runs these commands itself once the PI gate has passed | none |
| T-080 | eng-b | W24 | pending | T-074 | none | T-081 | none | none | quality sample files† | none | none |
| T-081 | quality | W25 | blocked | T-080 | none | T-082 | none | none | `quality/reads/`† | PI approves the read prompt and authorises the swarm launch (see DP-065); SSH authorisation for the page pull | none |
| T-082 | integrator | W26 | pending | T-074, T-081 | none | T-083 | none | D-005 | `quality/QUALITY-PACKET.md`† | none | none |
| T-083 | researcher | W27 | pending | T-082 | none | T-095 | none | none | `quality/PI-AUDIT.md`† | this card is the gate | none |
| T-090 | integrator | W10 | pending | T-010, T-012, T-028 | none | T-095 | none | D-006 | the docs files in the G3O repo listed in Outputs (and the #175 README text only, not its file in another repo); also `docs/replication.md`, `docs/architecture.md`, `CONTRIBUTING.md`, `data/README.md`, `g3o/extract/README.md`, `g3o/validate/README.md`, `g3o/persist/README.md`, and the `g3o/extract/__init__.py` and `g3o/validate/__init__.py` docstrings (RC-D-008) | PI approves public prose; push | none |
| T-095 | colin | W28 | blocked | T-053, T-060, T-074, T-083, T-090 | none | T-096 | none | D-004 | release flag; deploys; release folder† | PI release sign-off; deploy; live DB write (release flag) | none |
| T-096 | reviewer | W29 | pending | T-095 | none | none | none | none | `planning/reviews/TRACE.md`† | paid rerun — the agent prepares the command and cost estimate and Simone runs it via `! <command>` (red line 4); SSH authorisation; PI approves the agreement criterion | none |
| T-097 | integrator | W1-W29 | pending | none | none | none | none | none | SPEC.md, RESOURCES.md, PLAN.md, CHANGELOG.md (sole writer after lock) | PI approves every delta | none |

Approved milestone expansion: T-050A (satisfied artifact) -> T-012 -> T-027 -> T-050B -> T-028. T-050A is not a new task or lane. Graph T-050 denotes B; remaining waves retain their meaning. Verification: archive/records/D-007-remap-check.json.

## Parallel waves

| Wave | Target | Ready condition | Lanes/tasks | Collision result | Integration/review gate |
|---|---|---|---|---|---|
| W1 | after lock | lock + per-card gates | eng-b: T-001, integrator: T-010, eng-b: T-013, eng-a: T-020, T-097 (standing W1-W29) | disjoint claims (one writer per path) | T-001: PI authorises read-only droplet SSH; T-010: PI writes or line-edits every coding rule; PI approves the item template and signs the CX items in one batch signature (RC-D-004); PI signs the codebook hash (A-001); push gate; T-013: PI approves the item template and generator checks (r2#59); push of the branch; T-020: none beyond push (RC-D-002 N34: T-002 moved to W2, T-013 added) |
| W2 | after W1 | verified: T-010, T-013 | eng-c: T-002, eng-b: T-012, tbd: T-014, tbd: T-016, integrator: T-040, integrator: T-061, integrator: T-063 | disjoint claims (one writer per path) | T-002: PI approves the paid spike budget; Simone runs the paid command (red line 4, ruling 2026-10-28); T-012: approved T-050A, local implementation only, push gate; T-014: push of the branch; T-016: PI approves the cost estimate; Simone runs the paid command; PI rules on the results; T-040: PI labels and approves expected values for real-page fixtures; T-061: PI approves the notice text; T-063: PI approves the text; sending is external |
| W3 | after W2 | verified: T-002, T-010, T-012, T-013, T-014, T-016, T-020 | eng-c: T-003, eng-a: T-011, eng-c: T-022, eng-b: T-027 | disjoint claims (one writer per path) | T-003: PI approves metric and threshold (Q-020 b) and sets the website display cap (DEC-016 c); T-011: PI approves question wording that is not verbatim contract or CX text; push gate; T-022: PI approves the nano prompt text; push gate; T-027: push of the branch |
| W4 | after W3 | verified: T-002, T-010, T-011, T-012, T-020, T-022, T-027 | eng-a: T-021, integrator: T-050B, tbd: T-015 | disjoint claims (one writer per path) | T-021: none beyond push; T-050B: implementation conformance, PI send and Colin acceptance; posting the GitHub issues is an external message; T-015: push of the branch |
| W5 | after W4 | verified: T-002, T-011, T-020, T-021, T-022, T-027, T-050 | eng-a: T-023, eng-b: T-025, eng-c: T-051 | disjoint claims (one writer per path) | T-023: none beyond push; T-025: PI sets the per-institution URL cap value after T-002; push of the branch; T-051: PI authorises creation of and writes to the disposable branch used by this card's self-check; Neon branch creation, snapshots and writes each need a named PI gate; Neon branches and snapshots are free (Simone, 2026-10-28), so the agent runs these commands itself once the PI gate has passed; live apply is the T-055 gate; push on Colin's branch |
| W6 | after W5 | verified: T-022, T-023 | eng-c: T-032 | disjoint claims (one writer per path) | T-032: PI approves the pass-2 nano prompt text; push gate |
| W7 | after W6 | verified: T-003, T-012, T-022, T-032 | eng-c: T-024 | disjoint claims (one writer per path) | T-024: push of the branch |
| W8 | after W7 | verified: T-011, T-012, T-023, T-024, T-027 | eng-a: T-026 | disjoint claims (one writer per path) | T-026: push of the branch |
| W9 | after W8 | verified: T-012, T-024, T-026, T-027, T-050 | eng-a: T-028 | disjoint claims (one writer per path) | T-028: push of the branch |
| W10 | after W9 | verified: T-010, T-012, T-021, T-025, T-028, T-032, T-051 | eng-b: T-030, eng-c: T-052, integrator: T-090 | disjoint claims (one writer per path) | T-030: push of the integration branch; T-052: deploy to staging only (production deploy is T-055); push of the g3o-api branches (by output, RC-D-038 147 a); T-090: PI approves public prose; push |
| W11 | after W10 | verified: T-001, T-025, T-030, T-052 | eng-a: T-029, colin: T-053, eng-b: T-041 (needs T-030 Cloud Build green, not verified; RC-D-040), eng-b: T-044 (RC-D-047; successor of T-041; runs after the T-071 deploy, a soft edge), eng-b: T-042 | disjoint claims (one writer per path) | T-029: push of the branch; T-053: PI approves public copy and the display cap value; deploy gate; T-041: PI approves the cost estimate and runs the paid fixture run via `! <command>`, PI rules on fixture failures, PI posts the g3o_validation#3 notice before this first paid v2.7 run (Q213 a); T-042: push of the branch, tests on Cloud Build; T-044: PI approves RC-D-048 to RC-D-051 (r18 signed 2026-11-24); owner lands and deploys; PI approves the dry estimate and runs the paid fixture run via `! <command>` (cap USD 5); PI rules on fixture failures |
| W12 | after W11 | verified: T-029 | eng-a: T-034 | disjoint claims (one writer per path) | T-034: push of the branch |
| W13 | after W12 | verified: T-029, T-034 | eng-b: T-035 | disjoint claims (one writer per path) | T-035: push of the integration branch |
| W14 | after W13 | verified: T-024, T-035, T-040 | berivox: T-031, eng-b: T-043 | disjoint claims (one writer per path) | T-031: none; T-043: PI approves the cost estimate and runs the paid fixture run and the real-id subset via `! <command>`; SSH to read the subset's stored pages needs PI authorisation; PI rules on fixture failures |
| W15 | after W14 | verified: T-010, T-012, T-044, T-051, T-052 | eng-b: T-054, integrator: T-060 | disjoint claims (one writer per path) | T-054: PI authorises creation of and writes to the disposable branch; Neon branch creation, snapshots and writes each need a named PI gate; Neon branches and snapshots are free (Simone, 2026-10-28), so the agent runs these commands itself once the PI gate has passed; T-060: PI approves delta text; posting and email are external |
| W16 | after W15 | verified: T-052, T-054 | eng-c: T-055, eng-a: T-066 | disjoint claims (one writer per path) | T-055: PI authorises the live DB write (snapshot + apply) and the production deploy; Neon branch creation, snapshots and writes each need a named PI gate; Neon branches and snapshots are free (Simone, 2026-10-28), so the agent runs these commands itself once the PI gate has passed; T-066: push of the branch |
| W17 | after W16 | verified: T-061, T-066 (T-031, T-060 post-hoc; T-055 not an input; T-044 before the T-075 smoke) | eng-a: T-071 | disjoint claims (one writer per path) | T-071: PI approves merge and deploy; SSH authorisation; external gate — wave 5 published |
| W18 | after W17 | verified: T-071; T-044 report filed (Q209 a; RC-D-047) | eng-a: T-075, integrator: T-062 | disjoint claims (one writer per path) | T-075: PI approves the cost estimate and runs the paid command via `! <command>`; SSH authorisation; wave window open (T-097); T-062: PI approves delta text; sending is external |
| W19 | after W18 | verified: T-075 | eng-a: T-076 | disjoint claims (one writer per path) | T-076: PI approves the cost estimate and runs the paid command via `! <command>`; SSH authorisation; stop at the $4,250 envelope (RC-D-054) |
| W20 | after W19 | verified: T-071, T-076 | eng-a: T-070 | disjoint claims (one writer per path) | T-070: PI confirms the freeze date |
| W21 | after W20 | verified: T-001, T-031, T-043, T-070 | eng-a: T-072 | disjoint claims (one writer per path) | T-072: paid run — the agent prepares the exact command and cost estimate and Simone runs it via `! <command>` (red line 4, 2026-10-28); SSH authorisation; PI reviews the smoke report |
| W22 | after W21 | verified: T-072 | eng-a: T-073 | disjoint claims (one writer per path) | T-073: paid run — the agent prepares the exact command and a cost estimate from the T-072 projection, and Simone runs it via `! <command>` (red line 4); SSH authorisation |
| W23 | after W22 | verified: T-052, T-054, T-055, T-073 | eng-a: T-074 | disjoint claims (one writer per path) | T-074: PI approves live writes (snapshot + load); Neon branch creation, snapshots and writes each need a named PI gate; Neon branches and snapshots are free (Simone, 2026-10-28), so the agent runs these commands itself once the PI gate has passed |
| W24 | after W23 | verified: T-074 | eng-b: T-080 | disjoint claims (one writer per path) | T-080: none |
| W25 | after W24 | verified: T-080 | quality: T-081 | disjoint claims (one writer per path) | T-081: PI approves the read prompt and authorises the swarm launch (see DP-065); SSH authorisation for the page pull |
| W26 | after W25 | verified: T-074, T-081 | integrator: T-082 | disjoint claims (one writer per path) | T-082: none |
| W27 | after W26 | verified: T-082 | researcher: T-083 | disjoint claims (one writer per path) | T-083: this card is the gate |
| W28 | after W27 | verified: T-053, T-074, T-083, T-090 | colin: T-095 | disjoint claims (one writer per path) | T-095: PI release sign-off; deploy; live DB write (release flag) |
| W29 | after W28 | verified: T-095 | reviewer: T-096 | disjoint claims (one writer per path) | T-096: paid rerun — the agent prepares the command and cost estimate and Simone runs it via `! <command>` (red line 4); SSH authorisation; PI approves the agreement criterion |

## Task cards

### T-001 — Count stored-text availability for documented and unclear institutions

Status: verified
Progress (2026-10-30, integrator): counts file and spike report in the spikes folder (`count-backfill.json`, `SPIKE-T001.md`; scripts on `reclass/t001-counts` `4f0460e`, local). Totals reconcile exactly with RS-025 / RS-036 (9,705; 27,648). Integrator re-ran 20 uids of its own sample plus 4 with missing files: 24/24 match (`SPIKE-T001-integrator-review.md`). Report-when trigger met at page level: usable stored text is missing for 8.71% of documented and 10.33% of unclear pages (institution level 0.15% / 0.78%); disk trigger not met (55.8 GB free). Raised to the PI 2026-10-30. PI rulings 2026-10-30 (chat "1b, 2ok"): R-076 "all pages of the latest run" means every stored page of the run (263k: 96,535 documented, 166,170 unclear), not only the published source URLs; the trigger is read at page level, and T-029 / T-072 size the re-scrape load from these counts. PI ruling 2026-10-30 (chat "3b"): pages under 200 characters of stored text are also re-scraped live (about 40.2k pages: 27,644 short, 2,632 raw PDF, 9,930 published URLs with no stored file), which amends R-074. The R-076 clarification and the R-074 amendment go into the next delta (pending).
Type: spike
Priority: required
Spec refs: R-074, R-076, A-015
Decision refs: none

#### Objective
Per-institution counts for the latest run of every documented and every unclear institution: pages, pages with at least 200 characters of usable stored text, and raw `%PDF` pages. Also whether the RS-006 scratch files still exist, the droplet's free disk, and the run-directory footprint (PF-017). Blocked until the PI authorises read-only droplet SSH.

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| RS-004 `enumerate.py`, `count_pages.py` | `H:/My Drive/Research/G3O/agent-workspace/2026-10-27-unclear-screen/` | as of 2026-10-27 | stop, report |
| RS-025 documented and unclear lists | Drive (RS-025 / RS-036 strata) | parsed | stop, report |
| RS-007 stored runs | droplet `/home/g3o/runs` | read-only | report UNVERIFIED |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Counts file | `H:/My Drive/Research/G3O/agent-workspace/2026-10-27-reclass-plan/spikes/count-backfill.json`† | T-029, T-072, integrator | per-uid counts for both groups (pages, pages ≥200 chars, raw `%PDF`), group totals, script hash |
| Spike report | `.../spikes/SPIKE-T001.md`† | T-029, T-072, PI | totals reconciled to RS-025 (9,705 documented; 27,648 unclear); free disk and run-dir footprint; RS-006 scratch status |

#### Execution resources
- Persona/role: engineer
- Tools/connectors: Bash, SSH with `id_ed25519_g3o` only (memory: ssh-keys-blocked-by-codex-sandbox-ace), Python
- Skills/protocols: none beyond this plan
- Working directory/environment: lane worktree `C:/Users/spaci/worktrees/G3O-eng-b/`† (scripts, branched from `origin/main` `375f1ff`; never the shared checkout `C:/Users/spaci/repos/G3O`); outputs to the spikes folder above; droplet scratch `~/reclass-spike-*/`

#### Dependencies
- Requires: none
- Enables: T-029, T-072
- Can run with: T-010, T-013, T-020, T-097
- Researcher gates: PI authorises read-only droplet SSH

#### Ownership and collision control
- Read scope: RS-004, RS-025, RS-007 (read-only)
- Write claim: spikes folder (`count-backfill.json`, `SPIKE-T001*`); droplet `~/reclass-spike-*/`
- Shared surfaces: spikes folder shared with T-002/T-003 by distinct file prefixes

#### Procedure boundary
- Included: enumeration and counting only; disk and footprint read-out
- Excluded: fetching, any pipeline run, any DB access
- Fixed decisions: R-076 v001.4 page sets (all pages of the latest run, both groups)

#### Spec-change reporting
- Spec version: SPEC v001.4 → Stage 6 locked version
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: usable stored text is missing for more than 5% of either group (changes the R-074 re-scrape load), or free disk cannot hold the projected back-fill run directories
- Stop boundary: none (report only)
- Safe continuation: all
- Forbidden: editing `SPEC.md`, `RESOURCES.md`, `PLAN.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: group totals reconcile with RS-025 counts (9,705 documented; 27,648 unclear)
- Independent review: integrator re-runs the count on 20 uids
- Acceptance tests: feeds A-015
- Failure/rollback: delete droplet scratch; spike outputs are read-only evidence

#### Decision points
none

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
Counts file and spike report written, reconciliation note against RS-025 included, integrator's 20-uid re-run matches.

#### Chunking trigger
Runtime over 2 hours → split by run.

### T-002 — Measure jev two-pass cost, latency and fan-out on a small set

RC-D-014 (2026-11-04; rulings by Simone, approved): PI S5 a ("yes -- let's just switch to haiku 5.5") closes the PI 3 b question: the Haiku extraction legs stay (the extractor has been Claude Haiku 5.5 since RC-D-001). S4 set the URL cap at 10 without fan-out data, so the fan-out hand-off in the done condition no longer gates T-025. Status stays `in-progress`: the `SPIKE-T002.md` report named in the outputs is not yet written.

Status: verified
Progress (2026-11-04, integrator; RC-D-017 P6): integrator spot-check passed (hashes, per-leg table, 5 request ids): `agent-workspace/2026-11-05-v27-orch/SPIKE-T002-spotcheck.md`. Status proposed `verified`.
Note (2026-10-31, integrator, RC-D-006): run 2026-10-31 by Simone (`!`): 50 pages, $0.3663 against a $0.78 central estimate and a $6 cap. Both Batch rounds ended with every request succeeded (170 s and 124 s round trips). Haiku accepted `effort="medium"` on all 161 calls. jev refused one page's 4 parts as too long at 29.6k-50.1k estimated tokens; one halving fixed each (largest accepted request 26.1k estimated tokens). Code and aggregates: PR #147 (`reclass/t002-spike`); raw answers in the spikes folder. Measured: cost, latency, Batch round trips, the token estimator. Not measured: link fan-out (only 3 of 50 pages had activities; page links are stored only after T-014). PI 3 b: whether the Haiku legs stay is decided after an offline Haiku-vs-jev agreement check (P4, free; done 2026-10-31, `SPIKE-T002-agreement.md`, awaiting the PI's decision).
Type: spike
Priority: critical-path
Spec refs: R-002, R-003, R-004, R-008, R-032, R-044, C-002, C-004
Decision refs: DEC-003, DEC-008, DEC-010

#### Objective
Measured on at most 50 real pages, using proxy questions (re-pilot 2 + CX pilot v2), for pass 1 + segmentation + pass 2:
- per-page and per-activity jev call counts, tokens, latency and failure rate;
- link fan-out per page and per institution within 3 hops (PF-010; Simone sets the R-032 URL cap from it, item 22 b);
- Batch round-trip latency and the number of sequential rounds per run (PF-016; feeds DEC-003 d);
- a calibrated token estimator per script, Latin / CJK / Thai, against jev's token counts (DEC-008 c);
- a nano supporting-quote extraction leg on the same pages: verbatim quotes for the positive / substantive pass-1 proxy codes, written to `SPIKE-T002-answers.jsonl`† so T-003 has quote-vs-page pairs to calibrate on (review M4);
- RC-D-002 row 37 (ruling N2 a): the extractor leg measures the extractor prompts generated by T-013 from the signed codebook (T-010). Sizing drivers: the r2#41 round structure (R-008), C11 functions, four safeguard questions per activity (r2#10), CX-61 over the page, `governance_direction`, `service_domain`, X35 per (code, quote), X30 every pair, X31 pooled with split. X21 is mostly deterministic now (r2#25), and A05's relationship moves to pass 2. The free question-load count comes first: it exists as `planning/t010/question-load.md` (r2#52), and the PI kept the full question set (RC-D-002 L, item 52).

Paid (jev and nano legs, one paid gate): the agent prepares the command and a cost estimate, and Simone runs it.

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| RS-004 `unclear2.py` | Drive, `agent-workspace/2026-10-27-unclear-screen/` | as of 2026-10-27 | stop |
| RS-024 `pilot/pilot.py` | Drive | frozen CX pilot v2 | stop |
| RS-009 / RS-008 pages | local corpora | — | stop |
| RS-031 jev and OpenAI keys | environment | valid | stop |
| Signed codebook | T-010 | signed | stop |
| Generated extractor prompts | T-013 generators run on the signed codebook | generated | stop |
| Question-load count (r2#52) | `C:/Users/spaci/repos/G3O/planning/t010/question-load.md` | 2026-10-29 | report |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Spike report | `H:/My Drive/Research/G3O/agent-workspace/2026-10-27-reclass-plan/spikes/SPIKE-T002.md`† | T-003, T-020, T-021, T-025, DEC-003 d, risk register, PI (URL cap) | cost per 1k pages; p50/p95 latency; chunk counts; fan-out distribution; Batch round count and latency; estimator constant and error per script |
| Raw answers | `.../spikes/SPIKE-T002-answers.jsonl`† | T-003 (quotes), integrator | every request id and response kept; nano quotes with page id and chunk id, one row per (code, quote) |
| Paid-run command | `.../spikes/SPIKE-T002-command.md`† | Simone | exact `! <command>` line plus cost estimate |

#### Execution resources
- Persona/role: engineer
- Tools/connectors: Python, jev client (RS-012), Anthropic Messages client for `claude-haiku-5-5` at medium effort (sync), plus a small Message Batches subset (RC-D-001 A, B); load the `claude-api` skill; records the account's rate-limit tier (RS-037) and confirms how the effort setting is applied
- Skills/protocols: none beyond this plan
- Working directory/environment: lane worktree `C:/Users/spaci/worktrees/G3O-eng-c/`† (scripts, branched from `origin/main` `375f1ff`; never the shared checkout `C:/Users/spaci/repos/G3O`); outputs to the spikes folder; Simone's shell for the paid run

#### Dependencies
- Requires: T-010, T-013 (RC-D-002 D, row 37; was: none)
- Enables: T-003, T-021, T-025
- Can run with: T-012, T-014, T-016, T-040, T-061, T-063 (W2)
- Researcher gates: PI approves the paid spike budget; Simone runs the paid command (red line 4, ruling 2026-10-28)

#### Ownership and collision control
- Read scope: RS-004, RS-008, RS-009, RS-024
- Write claim: spikes folder, files prefixed `SPIKE-T002*`
- Shared surfaces: spikes folder shared with T-001/T-003 by distinct prefixes

#### Procedure boundary
- Included: measurement, estimator calibration and the nano quote leg; preparing the paid command
- Excluded: any coding-rule choice; executing any paid call (Simone runs it)
- Fixed decisions: the proxy questions are not v2.7 (jev legs); the extractor leg uses the generated v2.7 prompts (RC-D-002 D); DEC-003 b placement; DEC-008 c token-based chunking

#### Spec-change reporting
- Spec version: SPEC v001.4 → Stage 6 locked version
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: cost or latency makes the back-fill (R-070, R-076 all pages) or R-086 infeasible at scale; jev cannot take segmented context; the fan-out leaves no workable URL cap
- Stop boundary: T-021 design
- Safe continuation: T-010, T-020
- Forbidden: editing `SPEC.md`, `RESOURCES.md`, `PLAN.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: call counts equal page count × passes; estimator error reported per script; every positive proxy code has a quote row (or a recorded empty result) in `SPIKE-T002-answers.jsonl`
- Independent review: integrator spot-checks 5 request ids against raw answers
- Acceptance tests: none directly (informs A-004, A-021)
- Failure/rollback: none needed (measurement only)

#### Decision points
- DP-001: Composition of the up-to-50-page sample
  - Default: documented and unclear pages in proportion, drawn from RS-008/RS-009
  - Recommendation: include at least 10 CJK/Thai pages and some long PDFs — the estimator and chunking need non-Latin and long-page evidence
- DP-002: Batch timing subset (RC-D-001 B; was: whether to time synchronous nano calls as well as Batch)
  - Default: sync on all pages, plus a small Message Batches subset
  - Recommendation: keep the subset — it is the only source of the Batch round-trip figure for projecting T-073's runtime

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
Report with all measured numbers, raw logs and the paid-run record (command, estimate, actual cost) written. Integrator spot-check passed. Fan-out figures handed to Simone for the URL-cap ruling.

#### Chunking trigger
More than 50 pages requested → new paid gate.

### T-003 — Calibrate the fuzzy quote matcher (Q-020 b)

RC-D-014 (2026-11-04; rulings by Simone, approved): Match rule (S1 a, confirmed): a quote matches when at least 80% of its original-language words are present in the source text; text may only be removed for conciseness or reformulated for clarity. Labels (P1 a + follow-up): a pair is a true match if jev scores it 4+ on a 1-5 fidelity scale ("how accurately does the quote represent the source") or if the 80% rule holds; if the 80% rule does not correlate strongly with jev, the PI revisits the rule (bar below; also report the agreement table). A light offline script computes the 80% rule, counting words in every script (PI, 2026-11-04; character presence kept as a diagnostic). Held-out split (integrator pick under PI delegation): 20% of institutions held out, stratified by dominant script, seed 20261104, institutions with 100+ candidates kept in tuning (38 institutions: 30 tuning, 8 held out; held-out candidates Latin 27, CJK 33, Thai 5; Thai tuning n=1, so Thai cutoffs are not tunable and Thai held-out errors are flagged not estimable). "Strongly" (integrator pick under PI delegation): Spearman rank correlation of 80%-rule word presence with jev 1-5 scores of at least 0.5, per script with n of at least 30 (Latin, CJK), computed with near-miss controls included; below 0.5 the rule is revisited. Cohen's kappa on the binary decisions is reported, not used as the bar, because about 99% of candidates pass the rule. The jev scoring run is paid: dry-run estimate, $1 cap, Simone's `!` line. No blind 30-pair PI check (PI, 2026-11-04).

Input-recovery update (2026-11-02): PI-requested delegated search found no approved calibration within22 local worktrees/named Drive evidence/targeted Git history. Recovered331 unlabeled quote candidates,718 empty results and50 source pages with9readback checks; no gold labels/split chosen. Missing exact chunk reconstruction, language labels, real chrome pairs, PI independent30-pair review and metric/threshold/display-cap approvals. Input recovery does not complete T-003 or unblock T-024. Evidence: Drive agent-workspace/2026-11-02-safe-review/t003-recovery/HANDOFF.txt.

Status: verified
Progress (2026-11-04, integrator; RC-D-017): PI set metric `token_set_ratio` (normalized), one pooled threshold 93, rapidfuzz ==3.14.3, website display cap 200 characters (also an extraction-prompt cap); chrome-text matching untested ("4 a"). Report `spikes/SPIKE-T003.md`; code PR #163 (merged, 4d98568). Done condition met; proposed `verified`.
Type: spike
Priority: critical-path
Spec refs: R-042, R-043, A-002
Decision refs: DEC-007, DEC-016

#### Objective
Using pinned `rapidfuzz` (DEC-007 a), choose a metric and threshold for matching quotes against pages, with false-match and false-reject rates on labelled pairs that include non-English pages. Also produce a quote-length distribution for proposing the website display cap (DEC-016 c). The PI approves the metric, the threshold and the cap. RC-D-002 N33: the calibration pairs include quotes matched against chrome text, since the check uses the text the quote came from (r2#48; chrome text from T-014); the DEC-016 c cap proposal stays (r2#17).

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| T-002 quotes | spikes folder, `SPIKE-T002-answers.jsonl`† | done | stop |
| RS-011 `check_quotes` | ref `archive/exval-v2.6` `052fcb2` | — | use as baseline only |
| RS-009 pages (43+ languages via RS-025 mix) | local | — | stop |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Spike report | `.../spikes/SPIKE-T003.md`† | T-024, PI | metric, threshold, error table by language/script; `rapidfuzz` version pin, licence and wheel availability for droplet Python |
| Labelled pairs | `.../spikes/SPIKE-T003-pairs.csv`† | T-024, PI | true/false labels, hold-out split marked |
| Display-cap proposal | in `SPIKE-T003.md` | PI, T-050, T-053 | quote-length distribution and a proposed website cap value |

#### Execution resources
- Persona/role: engineer
- Tools/connectors: Python, `rapidfuzz` (pinned)
- Skills/protocols: none beyond this plan
- Working directory/environment: lane worktree `C:/Users/spaci/worktrees/G3O-eng-c/`† (scripts, branched from `origin/main` `375f1ff`; never the shared checkout `C:/Users/spaci/repos/G3O`); outputs to the spikes folder

#### Dependencies
- Requires: T-002
- Enables: T-024
- Can run with: T-011, T-022, T-027 (W3)
- Researcher gates: PI approves metric and threshold (Q-020 b) and sets the website display cap (DEC-016 c)

#### Ownership and collision control
- Read scope: T-002 outputs, RS-011, RS-009
- Write claim: spikes folder, files prefixed `SPIKE-T003*`
- Shared surfaces: spikes folder shared by distinct prefixes

#### Procedure boundary
- Included: calibration; length distribution; cap proposal
- Excluded: entailment checking (R-042 checks presence only); choosing the cap (the PI sets it)
- Fixed decisions: DEC-007 a (library), DEC-016 c (cap on the website only, full text in the API)

#### Spec-change reporting
- Spec version: SPEC v001.4 → Stage 6 locked version
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: no threshold separates true from false matches for some script (e.g. CJK); `rapidfuzz` cannot be installed on the droplet
- Stop boundary: T-024
- Safe continuation: others
- Forbidden: editing `SPEC.md`, `RESOURCES.md`, `PLAN.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: hold-out split; error rates reported on the hold-out
- Independent review: none by the PI (RC-D-014: no blind 30-pair check); labels from jev 4+ or the 80% rule
- Acceptance tests: A-002 (via T-024, T-041)
- Failure/rollback: n/a

#### Decision points
- DP-003: A single threshold or one per script
  - Default: ruled by the PI (RC-D-014, 2026-11-04): per-script thresholds only where the hold-out error table shows a single one fails (PI S2 b). Original default: a single threshold
  - Recommendation: per-script thresholds only where the hold-out error table shows a single one fails — keeps the rule simple unless the evidence forces otherwise
- DP-004: Rule for the proposed website display cap
  - Default: ruled by the PI (RC-D-014, 2026-11-04): show the quote-length distribution and the share each candidate cap would truncate; the PI sets the value (PI P2 b). Original default: propose the length that covers 90% of quotes
  - Recommendation: propose from the observed distribution and show what share of quotes each candidate cap would truncate — the PI sets the value

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
PI-approved metric and threshold, plus the PI-set display cap, recorded by the integrator. Hold-out error table attached.

#### Chunking trigger
More than 1 day of labelling → split labelling from calibration.

### T-010 — Draft Output Contract v2.7 and the validate-contract v1.5 bump

Status: complete
RC-D-025 A1/A2/P2: codebook r14 (integrator) from r13 with only the source-confidence rule (`core.confidence`) and `core.permanent_pilot` as a support-checked classifier item (B2 a, B3 wording); signed by the PI sending the r14 SHA256 in chat. Until then r13 stays the signed release.
RC-D-025 signature (2026-11-10): r14 signed, SHA256 7972b8c1989af5e182c19d9d73c4ab20cb2440b06c7be33dff1701071658123b (chat "Signed and approved!"; record t010/signoff-record.md, branch codebook/r14-20261110 4fa3959). T-010 stays complete. Follow-up: D-007 field map `permanent_pilot` coder -> classifier (P16) and T-015 on r14.
RC-D-026 signature (2026-11-10): r15 signed, SHA256 ca1bf616d596213dad7064bd24921928186bce42d912a7b54e5723f41fc73d3a (chat "signed & lock"; record t010/signoff-record.md, branch codebook/r15-20261110 6748fa0). T-010 stays complete. Follow-up: T-015 on r15.
RC-D-041 signature (2026-11-17): r16 signed, SHA256 381e41f8144bb68066c50fcf0241327943a9840f90a6239b9d8eabc0de881b8a (chat "1 i sign the codebook & approve the rest of the work as proposed -- use up to 5 subagents as needed"; record t010/signoff-record.md, branch codebook/r16-20261116 41695e7; checks without `--previous`, Q204 a). T-010 stays complete. Follow-ups: generated files and v2.7 question sets regenerated on reclass/o1117-r16sign (34e9659); D-007 field map under r16 (Q200 a, 02b8ab3; governance copy synced by RC-D-041); `MAP_SOURCE_SHA256` re-pin; pass-1 prompt pin (Q203 b).
RC-D-045 signature (2026-11-21): r17 signed, SHA256 71f3576ecf96e47733f63849423e744f884e9876fc3669a1e1a87be7da08b0d4 (chat "signed, go ahead"; record t010/signoff-record.md and t010/r17-provenance.json, branch codebook/r17-20261121, cb4ecce; checks without `--previous`; with `--previous` r16, check 12 flags `core.genai_mechanism_basis`, the C-007 record of RC-D-045). T-010 stays complete. Follow-ups: generated files and v2.7 question sets on the r17 code line; D-007 field map under r17 (governance copy changed by RC-D-045) and the `MAP_SOURCE_SHA256` re-pin; pass-1 and pass-2 prompt pins (ruling P).
Progress (2026-11-25, integrator; RC-D-048, RC-D-049): r18 cleaned before signature (PI 2026-11-23, 1 c) and signed 2026-11-24 (chat "ok i sign the codebook r18"), SHA256 `64a8a2d8…e7dc5`, record `t010/signoff-record.md` and the provenance file on `reclass/o1123-codebook-clean` (provenance file `planning/t010/codebook-history.json`; the signature commit re-aimed its one r18 pointer to `t010/signoff-record.md` and wrote no `r18-provenance.json`, RULINGS-1124 s31 A4) `e84a5bc`; check 12 against r17: PASS on `16bc4be`; prompt pins: pass 1 and pass 2 moved (`e2a6b491…8277`, `fbb438f5…e197`; "pins approved", `RULINGS-1123.md` section 28); pass 1 moved again by RC-D-051 on `fb98d00` (`2c702f9f…b9f4`, s37); X35, Stage 6 quote and P-2c unchanged; the redrafts (R1 (c), P1 to P7) ruled "procedural all accepted" and "all as rec" (section 25); field map and `MAP_SOURCE_SHA256` moved by the signature commit; the supported-observation rule is a codebook slot (`core.has_genai_activity/rules/2`, 3 D).

RC-D-027..030 (2026-11-10): T-012/T-023/T-026/T-028/T-030 implementation rulings (deltas/RC-D-027.md to RC-D-030.md); RC-D-028 1 a Stage 6 quote step with wording approved and SHA256-pinned (RC-D-029 O3 b, Q3 a); RC-D-030 Z1 b adds one R-044 sentence (pooled Stage 6 failed requests held), SPEC v001.29, joint re-lock chat "28 LOCK". Builds: local branch reclass/t030-runtime-20261110 (integrated T-012, T-015, T-023, T-026, T-028, T-030, T-066 line). T-026 card note: override re-applied after combining (RC-D-027 6 a) and RC-D-028 items built there. 2026-11-16 (141, PI "all as rec"): RC-D-029 O3 b closes RC-D-028 1 a; no new wording; paid-run gate 4 closed.
Progress (2026-11-05, integrator; RC-D-019): codebook r13 signed by the PI, SHA256 07610cc92c5c49f6fb80d22bfa128a1b4db7f6fb429a62f0ea8789943569c527 (chat 2026-11-05, the hash sent as the signature); candidate and pins on `orch1106/f-r13`; SPEC pins v001.22.
Progress (2026-10-30, integrator): item template approved with RC-D-003 (27 fields, generator checks 1-16); codebook skeleton built by `planning/t010/build_skeleton.py` from SPEC v001.7 (120 items, sha256 `23cb4857…`, reproducible, untracked until sign-off, P4); codebook review round 3 done and RC-D-003 applied (SPEC v001.7). Wording review done (round 4: 546 slots, fixes FX01-FX13, translation table). **Codebook release 2.7 and CX-01.3 signed** 2026-10-30 by the PI (one batch signature, RC-D-004): sha256 `d24bbc7c8ad7f5b9165977d86ca33094a0e6a979944f8fcf6515e78570d20764`, `reclass/t010-contract` `cb13571`; record `planning/t010/signoff-record.md`. T-013 checks (2026-10-30): 7 of 16 fail on the signed file, so A-001 is not met; a codebook delta and re-signature are needed before T-010 can be verified. Left for done: generated contract docs and generator checks 1-16 (T-013), checklist regenerated against the signed hash. RC-D-005 (approved 2026-10-30): the codebook is re-signed at sha256 `f0b1348cddbbe1ab0de8e16b80dae64a3e3400fe71788a6673f5cfc52348c72f` (record `planning/t010/signoff-record.md`; `d24bbc7c…` superseded). Done when T-013's generated contract docs are committed and checks 1-16 pass on the re-signed file; then `verified`, and the PI is asked for `complete`. Verified 2026-10-30 (integrator): checks 1-16 pass on `f0b1348c…` (12 N/A) and the generated contract docs are committed on `reclass/t013-codebook` `45f6d88`; checklist regenerated against the new hash (`reclass/rc-d-005-codebook` `7c76315`, mapping unchanged). Awaiting PI `complete`. Complete 2026-10-30 (PI, chat "1 yes").
Type: build
Priority: critical-path
Spec refs: D-001, R-006, R-007, R-010, R-011, R-012, R-013, R-014, R-015, R-016, R-017, R-020, R-021, R-022, R-023, R-024, R-025, R-030, R-040, R-041, R-043, R-044, R-045, R-050, R-087, C-007, A-001
Decision refs: DEC-009, DEC-013, DEC-016
Progress (2026-11-01, integrator; RC-D-007/009): r11 release/signature applied locally under RC-D-007/009; all applicable generator checks pass (12 N/A). Prior signatures remain history; remote merge and live prompt installation are separate gates.

#### Objective
RC-D-002 row 38: the output is the signed codebook `codebook/codebook.yaml`† plus the contract docs generated from it (generators: T-013); the hash is the codebook file's at sign-off (A-001). The first step (RC-D-002 B) is done: the adversarial codebook review, rounds 1 and 2, with the PI's per-item rulings (RS-039; SPEC SRC-10, SRC-11) and the open sub-choices (RC-D-002 J). The PI's choices seed the item slots (ruling 1 a for items that keep their SPEC wording); the final CX text is drafted in the codebook and the PI signs it item by item as CX-01.3† (r2#3). The integrator writes the item template and the generator checks (r2#59) for PI approval. The PI writes or line-edits every coding rule.

PI-signed texts, with a hash:
- the v2.7 extract contract and system prompt;
- the validate contract, labelled **v1.5** (DEC-013 a; v1.4 is taken by `052fcb2`).

Contents:
- procurement's owed §4.3 amendment (R-087, item 26 a), now the removal of purchase language, no longer waiting on procurement's owed text (r2#14; RC-D-002 row 38);
- the free-text routing of DEC-009 a, replaced by the per-item coder column (r2#28; RC-D-002 row 38);
- per-chunk supporting quotes (R-044);
- the supporting-text rule: full text in the API, website display cap (R-043 v001.4; DEC-016 c stays, r2#17).

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| RS-010 v2.5 contract docs | G3O `origin/main` | `375f1ff` | stop |
| RS-011 v2.6 rulings | ref `archive/exval-v2.6` `052fcb2` | — | stop |
| RS-004 re-pilot 2 wording | Drive, `unclear2.py` L32-55 | — | stop |
| RS-024 CX-01.2 | Drive | frozen | stop |
| RS-026 WS10 D1-D6 | Drive | — | stop |
| Procurement §4.3 amendment text | no longer an input: §4.3 is the removal of purchase language (r2#14; RC-D-002 row 38). Was: procurement integrator, by email via Simone (procurement DEC-010) | — | — |
| Codebook-review rulings, rounds 1-2, and sub-choices | RS-039; RC-D-002 J, K, L | PI-ruled 2026-10-29 | stop |
| Generators | T-013 | merged | sign the codebook first; generate the contract docs once T-013 merges |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Codebook | `codebook/codebook.yaml`† on branch `reclass/t010-contract`† | T-011, T-012, T-013, T-016, T-022, T-032, T-040, T-050, T-060, T-062, T-063, T-090 | every item in the r2#59 template; signed wording verbatim; `core.*` for v2.7 (RC-D-002 A) |
| Extract contract | `g3o/extract/prompts/output_contract.md` (generated from the codebook) on branch `reclass/t010-contract`† | T-011, T-012, T-022, T-040, T-050, T-060, T-061, T-090 | every A-001 rule present; 9-value verdict (R-015 v001.6); label v2.7 in the setup record (C3 a); §4.3 (R-087) |
| System prompt | `g3o/extract/prompts/system_prompt.md` | same | R-016 amendment to the "chatbot" rule |
| Validate contract | `g3o/validate/prompts/output_contract.md` | same | label v1.5 |
| Signed hash | integrator record | T-031, T-097 | hash of the codebook file at PI sign-off (A-001, RC-D-002 row 1); was: hash of the three files |

#### Execution resources
- Persona/role: integrator (researcher session) for structure and cross-references; the PI writes or line-edits every coding rule (researcher persona drafts no prose)
- Tools/connectors: Read/Edit on the branch; git (push gated)
- Skills/protocols: `planning-output-specification-protocol.md` for ID tagging
- Working directory/environment: session cwd `H:/My Drive/Research/G3O` with absolute paths; contract edits in the integrator worktree `C:/Users/spaci/worktrees/G3O-integrator/`† on branch `reclass/t010-contract`†, branched from `origin/main` `375f1ff` (never the shared checkout `C:/Users/spaci/repos/G3O`, which is on `perf/validate-jev-parallel`)

#### Dependencies
- Requires: none
- Soft: T-013 (generators emit the contract docs; see the open note in T-013)
- Enables: T-002, T-011, T-012, T-016, T-022, T-040, T-050, T-060, T-061, T-063, T-090
- Can run with: T-001, T-013, T-020, T-097
- Researcher gates: PI writes or line-edits every coding rule; PI approves the item template (r2#59; approved 2026-10-30 with RC-D-003) and signs the CX items in one batch signature (CX-01.3†, r2#3 as amended by RC-D-004); PI signs the codebook hash (A-001); push gate

#### Ownership and collision control
- Read scope: inputs above
- Write claim: `codebook/codebook.yaml`† and the three contract files (generated; RC-D-002 row 38)
- Shared surfaces: codebook and contract docs — owned by T-010 until signed, then frozen (changes only by delta); generator code is T-013's

#### Procedure boundary
- Included: contract text, cross-references, §4.3 integration
- Excluded: enums in code (T-012); jev questions (T-011); schema, loader and generators (T-013); procurement's own files
- Fixed decisions: all SPEC v001.4 rulings; DEC-009 a (superseded by the coder column), DEC-013 a (as amended by C3 a), DEC-016 c, R-087; the RC-D-002 rulings (SPEC SRC-10..SRC-12)

#### Spec-change reporting
- Spec version: SPEC v001.4 → Stage 6 locked version
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: a ruling cannot be written without contradicting another (e.g. R-014 vs R-041); the §4.3 text conflicts with a v2.7 rule
- Stop boundary: T-011, T-012
- Safe continuation: T-020, spikes
- Forbidden: editing `SPEC.md`, `RESOURCES.md`, `PLAN.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: checklist mapping R-010..R-044 and R-087 to contract section anchors; every codebook item fills the r2#59 template (RC-D-002 row 38)
- Independent review: T-031 reviewer cross-check
- Acceptance tests: A-001
- Failure/rollback: branch only

#### Decision points
- DP-005: (closed by RC-D-002 row 38, r2#14: §4.3 is the removal of purchase language and no longer waits on procurement's text) How to proceed if procurement's §4.3 text has not arrived when the rest is ready
  - Default: T-011 and T-012 wait for the signed contract hash; drafting of T-010 itself may proceed with a §4.3 placeholder
  - Recommendation: T-011 and T-012 wait for the signed contract hash; drafting of T-010 itself may proceed with a §4.3 placeholder — consistent with T-011 / T-012 requiring the signed contract (stop)

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
Codebook and the three generated files on the branch, §4.3 included, checklist complete, PI-signed codebook hash recorded by the integrator (RC-D-002 row 38).

#### Chunking trigger
More than 2 review rounds → split extract contract from validate contract.

### T-011 — Build the v2.7 jev question sets (pass 1, pass 2, Stage 6)

RC-D-025 A2: after r14 signature, regenerate `activity.json` with `permanent_pilot` asked alongside `adoption_stage` (pass 2, round 3, same gate).
RC-D-024 recovery update (2026-11-07; supersedes conflicting older progress notes): Contact field chrome_text and exact reused P-2c classifier question approved. Earlier notes saying chrome name or pair wording pending are superseded. Pair questions are a separate activity-set group; pooled Stage6 membership is unchanged. Source and integrated checks remain due before completion.

RC-D-014 (2026-11-04; rulings by Simone, approved): S3 b: question wording that is not verbatim codebook/contract text is approved later. The build proceeds and stops before merge. The integrator puts one approval packet (T-011 questions, T-022 pass-1 prompt, T-032 pass-2 prompt) to the PI before the T-030 integration merge.

RC-D-012 disposition (2026-11-02): calendar conversion deferred by explicit PI reply; proceed with the signed literal-year method when other inputs are satisfied. This supersedes earlier calendar-blocking statements below. T-016 corrected reporting is accepted, but full T-016 closure remains open. Superseded by RC-D-016 and RC-D-018: calendar conversion is built in-plan as T-064 (RC-D-019 F5).

Preparation update (2026-11-02): signed r11/LABELS sources assembled and independently verified at 2812ca22253adfa1f70f81d08f377fa15a8619f9; source artifacts are not installed runtime question sets. Later r9/r10 rulings and the r11 signature are preserved. T-016 corrected-probability disposition and the existing calendar/fiscal gate remain; do not infer a paid rerun. Preserve four-digit2015–2030 activity/context years, no publication-year fallback, earliest chosen year across chunks; Simone owns D-010 contact. See handoffs/Preparation-next-stage.md.

Status: in-progress
Progress (2026-11-08, integrator; RC-D-023): A-1..A-6 a (role part `searched_institution_role`; multi-answer label lists in codebook order; earlier answers in question order; missing pair-record values and missing quote dates left out; pooled `source_type` as signed label); `source_type` leaves the page set (B-Q3 a); contact chrome field added, name pending PI approval (B-Q4 b). Branch `orch1108/a-wording`.
Progress (2026-11-08, integrator; RC-D-022): W3-1 a, W3-2 a, W7 (i a, ii b, iii a), W8 (i-iv a) fix the W-03, W-07 and W-08 field names and forms; entered on wording lane branch `orch1108/a-wording`. Status in-progress: the page set is built and merged (PRs #171, #188); `activity.json` and `institution.json` still carry `approval: pending` for W-03, W-07 and W-08 until that branch lands.
Progress (2026-11-05, integrator; RC-D-021): wording packet ruled: W-01..W-08 a; W-04 marks `[[Ak]]`/`[[/Ak]]`, no explaining sentence; W-05 year alone, rules after "not documented"; W-06 field `stated_number`; W-05-P2 declarations refreshed. Entered into `g3o/classify/questions/v27/build.py` by a wording lane (branch `orch1107/w-wording`).
Progress (2026-11-05, integrator; RC-D-019): year-choice declaration aligned with T-064, codes are the converted CE year (C1 a), merged PR #171 (af5292f). W-05 DRAFT with option (d) and the year-context width (E4: proposed 200 characters each side of the activity span) goes into the wording packet: `agent-workspace/2026-11-06-v27-orch/lane-c-W05-draft.md`.
Type: build
Priority: critical-path
Spec refs: R-002, R-004, R-005, R-006, R-015, R-016, R-020, R-021, R-022, R-023, R-024, R-025, R-030, G-005
Decision refs: DEC-009, DEC-010

#### Objective
Versioned jev question and choice sets implementing the signed contract:
- pass 1, per page;
- pass 2, per activity, with the activity's span marked in the page text (DEC-010 a);
- Stage 6.

Year Choice questions for `year_announced` and `year_deployed`, and the CX-60/61 normalisation as Choice questions (DEC-009 a). CX-01.2 wording byte-identical to RS-024.

RC-D-002 row 39: CX wording is byte-identical to the re-signed version (CX-01.3†), not RS-024 (r2#3). Questions are generated from the codebook by T-013 and ordered by round and gate (R-008, r2#41). Year candidates come from C16 / r2#50, with calendar conversion (D-010, T-063); dynamic choice sets only for year candidates (the r2#2 (a) path was not chosen). The Stage 6 set adds X29-X31.

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| T-010 signed contract | branch `reclass/t010-contract`† | signed | stop |
| RS-024 frozen CX-01.2 wording | Drive | frozen | stop (history only after RC-D-002 row 39) |
| Re-signed CX wording (CX-01.3†) | codebook, T-010 | signed | stop |
| T-013 generators | branch `reclass/t013-codebook`† | merged | stop |
| T-016 re-pilot results | re-pilot folder | PI-ruled | stop |
| Calendar and fiscal-year conversion rule | multilingual subproject via T-063 (D-010) | built in-plan as T-064 (RC-D-016, RC-D-018; PRs #167, #173) | year choices take T-064 candidates (PR #171, RC-D-019 C1 a) |
| RS-013 question-set pattern | G3O `origin/main` | `375f1ff` | follow the pattern |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Question sets | `g3o/classify/questions/v27/{page,activity,institution}.json`† + `JEV_QUESTION_SET_VERSION` on branch `reclass/t011-questions`† | T-021, T-023, T-026, T-040 | each question cites its contract section and codebook item id and hash; version stamped; CX text identical to the re-signed version (RC-D-002 row 39) |

#### Execution resources
- Persona/role: engineer, with researcher review
- Tools/connectors: Python, JSON schema validation
- Skills/protocols: none beyond this plan
- Working directory/environment: lane worktree `C:/Users/spaci/worktrees/G3O-eng-a/`† on `reclass/t011-questions`†, branched from `origin/main` `375f1ff` (never the shared checkout `C:/Users/spaci/repos/G3O`)

#### Dependencies
- Requires: T-010, T-013, T-016 (RC-D-002 rows 39, N34)
- Enables: T-015, T-021, T-023, T-026
- Can run with: T-003, T-022, T-027 (W3)
- Researcher gates: PI approves question wording that is not verbatim contract or CX text; push gate

#### Ownership and collision control
- Read scope: T-010 outputs, RS-024, RS-013
- Write claim: `g3o/classify/questions/v27/`†
- Shared surfaces: none

#### Procedure boundary
- Included: question text and choice sets
- Excluded: stage code
- Fixed decisions: R-025 wording (the re-signed version); the codebook coder column (replaces DEC-009 a routing); DEC-010 a span marking

#### Spec-change reporting
- Spec version: SPEC v001.4 → Stage 6 locked version
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: a contract field has no closed choice set (affects DEC-009 a routing)
- Stop boundary: the affected question
- Safe continuation: other questions
- Forbidden: editing `SPEC.md`, `RESOURCES.md`, `PLAN.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: diff of CX questions against the re-signed CX version is empty (RC-D-002 row 39); schema validation passes
- Independent review: T-031
- Acceptance tests: A-011, A-012 (via T-041)
- Failure/rollback: branch

#### Decision points
- DP-006: (obsolete per RC-D-002 row 39: year candidates come from C16 / r2#50 with calendar conversion) Bounds of the year choice set for `year_announced` / `year_deployed`
  - Default: the engineer proposes a closed range covering every year present in published v2.5 data, plus a "not stated" choice
  - Recommendation: same, with the PI approving the range and the "not stated" wording — a data-derived range avoids inventing bounds

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
Sets merged to `reclass/v2.7`† with version stamp; CX diff empty; PI-approved non-verbatim wording recorded.

#### Chunking trigger
Split per pass.

### T-012 — Update enums, schema and contract constants in code

RC-D-025 P9: fix the legacy `ConsolidatedInstitutionResponse` check that requires every source on a `no` institution to be `confirms_absence` (conflicts with v2.7 negatives such as `no_genai`, `background_only`).
RC-D-011 execution update (2026-11-02): Bounded email slice independently verified at 36d88bc7; full-address internal normalization, domain counts, map provenance and roundtrips pass. Preserve other qualified local evidence; this is not runtime acceptance. See handoffs/RC-D-011-local-verification.json.

Status: verified (local verification; not complete)
Progress (2026-11-25, integrator; RC-D-049): RC-D-027 2 a (as widened by RC-D-043 R4 a) and RC-D-029 O2 b are amended for the page-verdict roll-up (SPEC section RC-D-049, contract bullet); the contract model's internal field has no producer (review F4).
Progress (2026-11-17, integrator; RC-D-037): 119 b (contract change under RC-D-028 4 a): the v2.7 `6_validate.json` metadata model `ConsolidationMetadataV27` keeps `n_input_rows` as a count of observations and accepts 0; the v2.5 `ConsolidationMetadata` is unchanged. 95 a: the instrument builder and storage validator accept the second question-set version `source_type_residual`.
Progress (2026-11-05, integrator; RC-D-021): R-5 a: the full-suite CI run on Linux on `main` counts as the full run, and the test-invocation qualification is dropped. The 11-01 Windows `run_state.py` failure has no owner. Inventory addendum §11 (grep re-run on `4e956ad`) merged as PR #183. `test_contract_version_pin` stays `xfail(strict=True)` for T-035.
Type: build
Priority: critical-path
Spec refs: R-015, R-020, R-021, R-022, R-023, R-024, R-050, C-007
Decision refs: DEC-005, DEC-013
Progress (2026-11-01, integrator): proposed verified at clean local unpushed 6cbd55126bb1d1d6097156546133fcd464a356ee. All 2409 selected offline tests have passing evidence across frozen-byte invocations; final broad run had one Windows os.replace error, and all 38 unchanged run-state tests passed in a fresh temp rerun. No single green full invocation is claimed. Focused77, independent9, Ruff and map audit pass. See handoffs/T-012-Q2a-verification.json. Shared writer claim released; remaining integrated work belongs to T-028.

#### Objective
`contract.py` and `schema.py` carry:
- the 8-value page verdict replacing `genai_evidence`, in both enum copies (including the NoNA variants);
- the new CX columns;
- an explicit `contract_version` field on every row schema (DEC-005 a).

RC-D-002 row 40: enums and schema are generated from the codebook (T-013); `contract_version` becomes the codebook release label + setup pointer + `evidence_channel` (r2#32, R-050 v001.6); the page verdict has 9 values (R-015 v001.6). Schema-test fix (ruling N3 a; schedule N26, placed here by RC-D-002 L): freeze `PILOT_V1_DATA_COLUMNS` and assert pilot v1 against it instead of the live `DATA_COLUMNS` (`tests/test_schema_consistency.py:93-97` at `375f1ff`); the sibling "extras exactly five" test (`:114-122`) gets the same treatment, since the version and channel columns break it. Pilot v1 stays retired as evidence (C-006).

The first chunk is an inventory of every enum, contract and version touchpoint (PF-014: 34 G3O files per the review, plus lists for g3o-api, website and procurement for T-050/T-060). The integrator assigns each listed file to one owner card before chunk 2.

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| T-010 signed contract | branch `reclass/t010-contract`† | signed | stop |
| RS-010 code | G3O `origin/main` | `375f1ff` | stop |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Touchpoint inventory (chunk 1) | `C:/Users/spaci/repos/G3O/planning/handoffs/T-012-touchpoints.md`† | integrator, T-050, T-060 | every file with an enum/contract/version reference, by repo; proposed owner card |
| Enum and schema code (chunk 2) | `g3o/common/contract.py`, `g3o/common/schema.py`, enum modules, `tests/test_schema_consistency.py` on branch `reclass/t012-enums`† | T-021..T-028, T-032, T-050, T-051 | v2.5 rows still validate (4-value kept under a version guard); codebook release label, setup pointer and `evidence_channel` fields present (RC-D-002 row 40); pilot v1 asserted against the frozen `PILOT_V1_DATA_COLUMNS` |

#### Execution resources
- Persona/role: engineer
- Tools/connectors: git grep, pytest
- Skills/protocols: none beyond this plan
- Working directory/environment: lane worktree `C:/Users/spaci/worktrees/G3O-eng-b/`† on `reclass/t012-enums`†, branched from `origin/main` `375f1ff` (never the shared checkout `C:/Users/spaci/repos/G3O`)

#### Dependencies
- Requires: T-010, T-013 and completed T-050A contract artifact (not T-050B)
- Enables: T-015, T-021, T-022, T-024, T-026, T-027, T-028, T-050, T-060, T-090
- Can run with: T-002, T-014, T-016, T-040, T-061, T-063 (W2)
- Researcher gates: S1a/P1a/P2 and RC-D-011 email policy approved; bounded email implementation/revalidation verified locally; runtime and push/merge gates retained

#### Ownership and collision control
- Read scope: whole G3O repo, g3o-api and g3o-website (read-only, for the inventory)
- Write claim: g3o/common/{instrument,storage,storage_fields}.py; tests/test_instrument.py, tests/test_storage.py, tests/fixtures/storage_contract/; narrow persist/integrity.py legacy-header compatibility (T-028 retains remaining integrity work); mechanical normalized-header counts/appendix in docs/data_dictionary.md to keep active schema checks (T-090 retains broader documentation); Q2a `g3o/persist/writer.py` and matching tests; `tests/test_imports.py`, `tests/test_run_telemetry.py`, `tests/test_reproducibility_regression.py` (RC-D-009); `contract.py`, `schema.py`, enum modules, schema test; the inventory file; `g3o/report/health.py`, `g3o/report/outcomes.py`, `g3o/common/institution_report.py`, `g3o/persist/__init__.py` and their tests; `tests/test_contract.py`, `tests/test_consolidated_contract.py`, `tests/test_adversarial_llm_outputs.py`, `tests/test_genai_definition_adherence.py`, `tests/test_uid_stamping.py`; the v2.5-column hunk of `g3o/codebook/checks.py` (line 889 at `a5b1d30`, repointed at the frozen v2.5 list) (RC-D-008)
- Shared surfaces: `contract.py` — sole owner T-012; files in the inventory owned by other cards stay with them as the integrator assigns

#### Procedure boundary
- Included: constants, types, inventory, normalized version/questionnaire columns and Q2a writer serialization with matching tests (RC-D-009); approved local instrument builder/validator and Stage7 refusal; actual upstream/runtime production remains T-026/T-028/T-030/T-035
- Excluded: pin regeneration (T-035, DEC-021); files outside the write claim
- Fixed decisions: R-015 mapping (v2.5 rows unconverted); DEC-005 a and DEC-013 a labels, as amended (RC-D-002 N24, C3 a); N3 a

#### Spec-change reporting
- Spec version: SPEC v001.4 → Stage 6 locked version
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: an enum appears in a surface not covered by any card
- Stop boundary: none (report only)
- Safe continuation: all
- Forbidden: editing `SPEC.md`, `RESOURCES.md`, `PLAN.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: `git grep` over all enum touchpoints matches the inventory; pytest schema tests pass
- Independent review: T-031
- Acceptance tests: supports A-011, A-013 (via T-041)
- Failure/rollback: branch

#### Decision points
none

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
All eight D-007 section 8 checks pass: three-institution normalized goldens, keyed support round-trip, page/activity grain, original relation endpoints, version/provenance refusal, S1a and RC-D-011 whole-address lowercase counting. Approved strict T-035 exceptions remain narrow; no broad skips.

Inventory accepted and owners assigned by the integrator; tests pass, except `test_contract_version_pin`, which is marked `xfail(strict=True)` naming T-035 (pin regeneration, DEC-021) (RC-D-006, PI 13a); touchpoint list attached.

Progress (2026-10-31, integrator, RC-D-006): chunk 1 inventory at `planning/handoffs/T-012-touchpoints.md` on `reclass/t012-enums` `2c72fe2` (G3O 80 files, g3o-api 16, website 31, procurement 23; 10 surfaces not covered by any card). Chunk 1 ran alongside T-014 (11a). Owner assignment (12a) by the integrator follows this delta. Done by RC-D-008 (2026-10-31): surfaces 1, 3, 9 and the `checks.py:889` hunk to T-012 chunk 2; 2 to T-028; 4, 7 and the generator H1 line to T-035; 5 and 8 to T-026 (OpenAI path retired, PI A a); 6 and the uninstalled v2.7 contracts to T-022 / T-026 (install); 10 to T-090.

#### Chunking trigger
Sequential chunks: chunk 1 inventory → integrator assignment → chunk 2 code.

### T-013 — Build the codebook schema, loader, generators and CI check (RC-D-002 A)

RC-D-025 P2: generator checks run on the r14 candidate; signed-hash pin moves only on the PI signature.
Preparation update (2026-11-02): explicit r11/LABELS source assembly on accepted email/T-027 base at 2812ca22253adfa1f70f81d08f377fa15a8619f9; all9outputs exact,16source checks pass, DATA_COLUMNS_V25 compatibility retained. Independent92assertions and205focused regressions pass (1optional fixture skipped). Actual stage consumers and T-030/T-035 execution binding remain separate; no full pipeline acceptance.

Status: verified
Progress (2026-10-30, integrator): schema, loader, generators, checks 1-16, CI drift step and 33 tests on `reclass/t013-codebook` `78da0e2` (local). Drift, verbatim, frozen-item, hash and linkage-of-generated-output checks pass; integrator re-ran checks and drift. Checks 1, 6, 7, 9, 10, 11 and 13 FAIL on the signed codebook `d24bbc7c…` (e.g. 38 of 53 classifier items have no instruction slot; every item `status: slot`); per the card the fix is a codebook delta plus re-signature. Generated contract docs are emitted under `g3o/codebook/generated/`; they reach the live prompt paths only with T-012 / T-022 / T-032. System prompt and part-prompt sentence: no codebook wording (R-044 marker open). Raised to the PI 2026-10-30. RC-D-005 (approved 2026-10-30): generator support for the RC-D-005 forms on `reclass/t013-codebook` (`f5cc378`, `0a542ba`, `307517f`): negative verdicts, offered missing token, values not offered, system prompts and part prompts, `codebook/schema.json` for both shapes. Unblocked by the re-signature (`f0b1348c…`); left: regenerate and commit the generated files, checks 1-16 all pass. Verified 2026-10-30 (integrator): generated files regenerated from `f0b1348c…` and committed (`45f6d88`); checks 1-16 pass (12 N/A); suite 2257 passed, 1 skipped, 0 failed; ruff clean on `g3o`, `tests`. The integrator moved the signed-file test pins to the re-signed file (not independently reviewed). Not pushed; P4: merges into `reclass/v2.7` only on the PI's word.
Type: build
Priority: critical-path
Spec refs: D-001, R-007, R-008, R-045, R-050, C-007, A-001
Decision refs: DEC-013 (as amended by RC-D-002 C3 a)
Progress (2026-11-01, integrator; RC-D-007/009): LABELS L1-L5/P1-P3 approved. PR150 open/unmerged at 34f6407. r11 nine outputs installed on integrator branch and pass generation/drift/signature checks. Release-bound test pin update is a mechanical signature change, not final contract pin regeneration.

#### Objective
The machine-readable codebook (`codebook/codebook.yaml`†, D-001) gets a schema, a loader and generators, plus a CI check (RC-D-002 A, row 53). The generators build, from the codebook:
- the jev question and choice sets (consumed by T-011);
- the extractor prompt sections (T-022, T-032);
- the Python enums and the JSON schema (T-012);
- the data dictionary (T-090) and the human-readable `output_contract.md` (T-010).

Generators only assemble the signed wording and never rewrite it, so CX text stays byte-identical (R-025). CI fails when a generated file differs from the codebook. The schema supports the r2#59 item template fields, the pipeline coverage and level tags (r2#29, r2#54) and release versioning (r2#5, C-007), and it implements the A-001 linkage check: each generated question or prompt traces to an item id and hash. v2.7 ships `core.*` and the G3O generators; procurement (D-008) and AI-text detection (D-009) move over later, and neither move blocks v2.7 deployment.

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| Item template and generator checks (r2#59) | integrator, under T-010 | PI-approved (met: approved 2026-10-30 with RC-D-003) | build the schema against the draft template; stop before merge until approved |
| Codebook items | `codebook/codebook.yaml`† on `reclass/t010-contract`† (T-010) | draft, then signed | generate from the draft; regenerate from the signed file |
| RS-010 contract, enum and pin code | G3O `origin/main` `375f1ff` | — | stop |
| RS-013 question-set pattern | G3O `origin/main` `375f1ff` | — | follow the pattern |
| RS-039 codebook-review rulings | `planning/t010/codebook-review/` | PI-ruled 2026-10-29 | stop |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Codebook package | `g3o/codebook/`† (schema, loader, generators), `codebook/schema.json`†, `tests/test_codebook*.py`†, a codebook drift step in `.github/workflows/ci.yml`; branch `reclass/t013-codebook`† | T-002, T-010, T-011, T-012, T-016, T-022, T-032, T-090, T-031 | verbatim assembly only; CI fails on drift; every generated question / prompt / enum carries its item id and hash; release label per C-007 / R-050 |

#### Execution resources
- Persona/role: engineer (lane eng-b)
- Tools/connectors: Python, pytest, YAML and JSON-schema validation
- Skills/protocols: none beyond this plan
- Working directory/environment: lane worktree `C:/Users/spaci/worktrees/G3O-eng-b/`† on `reclass/t013-codebook`†, branched from `origin/main` `375f1ff` (never the shared checkout `C:/Users/spaci/repos/G3O`)

#### Dependencies
- Requires: none
- Soft: T-010 (item template, written by the integrator, r2#59). RC-D-002 O3: soft edges both ways; neither blocks the other (RC-D-002 open item resolved by PI, 2026-10-29, chat "all accepted").
- Enables: T-002, T-011, T-012, T-016, T-022, T-032
- Can run with: T-001, T-010, T-020, T-097 (W1)
- Researcher gates: PI approves the item template and the generator checks (r2#59; approved 2026-10-30 with RC-D-003); push of the branch

#### Ownership and collision control
- Read scope: RS-010, RS-013, RS-039, T-010 drafts
- Write claim: `g3o/codebook/`†, `codebook/schema.json`†, `tests/test_codebook*.py`†, the codebook step in `.github/workflows/ci.yml`
- Shared surfaces: `codebook/codebook.yaml`† content is T-010's; generated files are written only by the generators

#### Procedure boundary
- Included: schema, loader, generators, CI drift check, linkage check
- Excluded: item wording (PI, under T-010); procurement and AI-text adoption (D-008, D-009); stage code
- Fixed decisions: RC-D-002 A (architecture, PI "ok as rec"); C3 a (one release label per row); r2#5; r2#59

#### Spec-change reporting
- Spec version: SPEC v001.6 (RC-D-002)
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: an item cannot be expressed in the template; a generator would have to rewrite signed text
- Stop boundary: the affected generator
- Safe continuation: the other generators
- Forbidden: editing `SPEC.md`, `RESOURCES.md`, `PLAN.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: regenerating from the codebook reproduces the committed generated files byte for byte; CI fails on a seeded drift
- Self-check: a generated CX question is byte-identical to its signed item text; each generated question and prompt carries its item id and hash (A-001 linkage)
- Independent review: T-031 (reviews the generators and CI, RC-D-002 A)
- Acceptance tests: A-001 (linkage check)
- Failure/rollback: branch

#### Decision points
none

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
Tests and CI drift check pass on `reclass/t013-codebook`†; template approved by the PI; return report filed with the integrator.

#### Chunking trigger
Split per generator target (questions, prompts, enums / schema, docs).

### T-014 — Store chrome text and page links in the scraper (RC-D-002 F)

RC-D-011 update (2026-11-02): INT-001 case-preservation repair SUPERSEDED by RC-D-011. Current whole-address lowercase email-link extraction matches the revised case rule; no case-preservation patch is required.

Status: complete
Progress (2026-11-21, integrator; RC-D-044 Def7, D7-1 b): ruling 39 a is lifted. A render-time producer measures the first heading on newly rendered or scraped pages only (HTML: the first heading; PDF: the first non-empty line of the extracted text, length-bounded; DOCX stays not measured, Q12 a); stored pages are not back-filled. `g3o/scrape/render.py`, `g3o/scrape/html.py`, `g3o/scrape/pdf.py` on `reclass/o1120-candidate` 3c441e6 (local, not landed): tests 6e6ef7d, 702ae66, e802a30; producer 5d1aea0, ed986da, 334430d. Status unchanged.
Progress (2026-11-04, integrator, RC-D-015): PR #145 merged 2026-10-31 (ef684f5). Open points ruled: C2 a (pre-change cache hits give None = not measured), C3 a and C4 b, implemented and merged in PR #157 (498f5d5); orchestrator re-ran the full offline suite (0 failed, 6 strict xfails unchanged).
Type: build
Priority: required
Spec refs: R-023 (CX-53), R-031, R-035, R-059, N-004
Decision refs: none (PI ruling N1 a, RC-D-002 F)

Progress (2026-10-31, integrator, RC-D-006): branch `reclass/t014-scrape` `ea31916`, PR #145 open; proposed verified by the lane (2,249 offline tests pass, ruff clean). Open for the integrator: cache hits from before the change lack the fields (`text_source`, R-059); `<base href>` is not honoured; a multi-recipient `mailto:` is kept as one string.

#### Objective
RC-D-006 (PI 7a-10a): fields `chrome_text` and `links` (7a). `links` holds web links only; `mailto:` targets go to a separate `email_links` field, which serves CX-53 alongside e-mail extraction from text (8a). On rendered and PDF pages the new fields are absent (`None`), not empty (9a). Every non-empty chrome line is kept, with no short-line filter (10a).

`g3o/scrape/html.py` strips header / footer / nav / aside (L11, L21 at `375f1ff`) and stores no links. Ruled (PI, 2026-10-29, "n1 a"): the scraper stores the stripped chrome text as a separate field, and the page's links. This serves `content_contact_details`, CX-53 e-mail extraction and follow-up links (R-031). There is no back-fill of stored pages: pages stored before the change lack both, a back-filled institution gains them only for pages fetched live again (R-035), and the row's `text_source` says which (R-059). Procurement is exempt (r2#54).

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| RS-016 scrape modules (`g3o/scrape/html.py`, `extract_links` at `html.py:36` and `pdf.py:53`), `g3o/run/presweep/stage_scrape.py` | G3O `origin/main` `375f1ff` | — | stop |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Scraper change, plus tests | `g3o/scrape/html.py`, the stored-record hunk of `g3o/run/presweep/stage_scrape.py`, tests; `g3o/scrape/render.py` (optional `RenderedPage` fields) and the record-building hunks of `g3o/scrape/fetcher.py` (HTML path, unlocker path, page cache) (RC-D-006, PI 6a); branch `reclass/t014-scrape`† | T-003, T-022, T-024, T-025, T-029 | chrome text in its own field; links stored; main-text field unchanged; records stored before the change load with both fields absent |

#### Execution resources
- Persona/role: engineer, lane eng-a (RC-D-002 O5)
- Tools/connectors: Python, pytest, BeautifulSoup (existing)
- Skills/protocols: none beyond this plan
- Working directory/environment: the lane's worktree `C:/Users/spaci/worktrees/G3O-<lane>/`† on `reclass/t014-scrape`†, branched from `origin/main` `375f1ff` (never the shared checkout `C:/Users/spaci/repos/G3O`)

#### Dependencies
- Requires: none
- Enables: T-022, T-025, T-065
- Can run with: T-002, T-012, T-016, T-040, T-061, T-063 (W2)
- Researcher gates: push of the branch

#### Ownership and collision control
- Read scope: RS-016
- Write claim: `g3o/scrape/html.py`, the stored-record hunk of `g3o/run/presweep/stage_scrape.py`, their tests; `g3o/scrape/render.py` (optional `RenderedPage` fields) and the record-building hunks of `g3o/scrape/fetcher.py` (HTML path, unlocker path, page cache) (RC-D-006, PI 6a)
- Shared surfaces: `stage_scrape.py` (T-025 does not own it, DEC-003 b); orchestrator wiring → T-030

#### Procedure boundary
- Included: chrome-text field, link storage, loading of old records
- Excluded: link following (T-025); re-fetching stored pages; discovery, site pick, triage (N-004)
- Fixed decisions: ruling N1 a (RC-D-002 F); no back-fill of stored pages; procurement exempt (r2#54)

#### Spec-change reporting
- Spec version: SPEC v001.6 (RC-D-002)
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: keeping chrome text changes the main-text output on existing fixtures
- Stop boundary: none (report only)
- Safe continuation: all
- Forbidden: editing `SPEC.md`, `RESOURCES.md`, `PLAN.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: fixture pages give the same main text as at `375f1ff`, plus a separate chrome-text field and the stored links
- Self-check: a record stored before the change loads with both fields absent
- Independent review: T-031
- Acceptance tests: supports A-004 (links) via T-041
- Failure/rollback: branch

#### Decision points
none

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
Tests pass on branch `reclass/t014-scrape`†, return report filed with the integrator.

#### Chunking trigger
none

### T-015 — Build the source-level field coder (RC-D-002 H Q3, N25)

Status: pending
RC-D-025 A1: source confidence per the approved rule (credibility retained when all applicable checks passed; any associated original downgrade -> low; exemptions neutral; pending -> unfinished, not scored; unavailable credibility stays unknown unless a failure sets low). Local work on `reclass/t015-source-fields-20261110`.
Progress (2026-11-21, integrator; RC-D-044 Def7): `source_title` is the title, else the measured heading, else `not_documented`, else refused (SPEC section RC-D-035, 39 a bullet); wiring e2dfc56 on `reclass/o1120-candidate` 3c441e6 (local, not landed). It recovers none of the three study units (untitled PDFs).
Progress (2026-11-17, integrator; RC-D-035 35 a): a T-015 source-row assembler builds the whole source row after coding, page-level fields from `PageUpstream.page_fields` included.
Progress (2026-11-17, integrator; RC-D-036 83 b, RC-D-037 95 a, 108 a, 110 b, 112 a; supersedes the 2026-11-08 line below where they differ): the residual jev `source_type` question runs before T-022 as the second accepted question-set version `source_type_residual`; its quote task rides in the page's first pass-1 extractor request; a page with no first request gets its type with no quote (downgraded); followed pages get the question at coding time. Rules: SPEC R-002 and section RC-D-037.
Progress (2026-11-08, integrator; RC-D-023 B-Q3 a): T-015 asks the residual `source_type` question in its own request (one per page not typed automatically); pass 1 does not ask it.
Type: build
Priority: required
Spec refs: R-002, R-026, R-040, R-045, R-090
Decision refs: none

#### Objective
One coder for the source-level fields X21-X28 plus X37 / X38 (RC-D-002 H Q3, schedule N25):
- `source_type`: domain and address first, then the shared classifier question (r2#25, r2#30);
- the X22 credibility map, without the translation clause;
- per-source confidence (r2#27);
- flags kept only where they add information, as one shared list (r2#38, r2#39);
- verbatim `source_snippet` (r2#35);
- date: metadata first, then the quote step, with the date origin (X26, r2#31; date-origin values use the shared provenance vocabulary, T3);
- language ID; title, url, access date.

It takes the deterministic parts from T-024. RC-D-002 O2: this card owns every source-level field, including the residual `source_type` question and X22 / X27 / X28 / X37 / X38 (RC-D-002 open item resolved by PI, 2026-10-29, chat "all accepted").

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| Source-level question set | T-011 | merged | stop |
| Enums | T-012 | merged | stop |
| Quote-step dates | T-022 | merged | stop |
| jev answer record | T-027 | merged | stop |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Source-level coder module, plus tests | `g3o/common/source_fields.py`†, tests; branch `reclass/t015-source`† | T-026, T-028 | every source carries X21-X28, X37, X38 with coder and basis; date origin recorded |

#### Execution resources
- Persona/role: engineer, lane eng-a (RC-D-002 O5)
- Tools/connectors: Python, pytest; jev client (RS-012) for the residual `source_type` question
- Skills/protocols: none beyond this plan
- Working directory/environment: the lane's worktree `C:/Users/spaci/worktrees/G3O-<lane>/`†, feature branch from `origin/main` `375f1ff` (never the shared checkout `C:/Users/spaci/repos/G3O`)

#### Dependencies
- Requires: T-011, T-012, T-022, T-027
- Enables: T-026, T-028
- Can run with: T-021, T-050 (W4)
- Researcher gates: push of the branch

#### Ownership and collision control
- Read scope: T-011, T-012, T-022, T-024, T-027 outputs
- Write claim: `g3o/common/source_fields.py`† and its tests
- Shared surfaces: orchestrator wiring → T-030 (eng-b)

#### Procedure boundary
- Included: the source-level fields listed above
- Excluded: page and activity codes (T-021, T-023); quote checking (T-024)
- Fixed decisions: r2#25, r2#27, r2#30, r2#31, r2#35, r2#38, r2#39; T3

#### Spec-change reporting
- Spec version: SPEC v001.6 (RC-D-002)
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: a source field has no defined coder in the codebook
- Stop boundary: that field
- Safe continuation: the other fields
- Forbidden: editing `SPEC.md`, `RESOURCES.md`, `PLAN.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: fixture sources cover an official domain, an archive address, a classifier-typed source and a metadata-less date
- Independent review: T-031
- Acceptance tests: supports A-013 via T-041
- Failure/rollback: branch

#### Decision points
none

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
Tests pass on branch `reclass/t015-source`†, return report filed with the integrator.

#### Chunking trigger
Split `source_type` from the date and flag fields.

### T-016 — Re-pilot the re-signed questionnaire items (paid, small; RC-D-002 N28)

RC-D-014 (2026-11-04; rulings by Simone, approved): S6 a ("skip re-test"): no re-test; T-016 closes without the exact executed r10 command. The saved $0.23 estimate and the $0.2155 recomputed cost are recorded as not invoice evidence. With RC-D-012's accepted corrected summary, the done condition is met; status `complete` (integrator).

RC-D-012 disposition (2026-11-02): PI accepts the separate corrected chosen-answer probability summary as the reporting record. This resolves the reporting decision in the historical preparation note below. Original records and signed wording remain; reconcile remaining command/estimate/actual-cost evidence before full closure. No paid rerun.

Preparation update (2026-11-02): later repilot-r9/r10 evidence and accepted RC-D-007/r11 wording supersede the old note that the delta is in preparation. Saved r10 has315result envelopes and321nested response parts/unique request IDs; all5question aggregates,5ID spot checks,5,131,342tokens and historical-rate USD0.2155 reproduce offline. Its reported chosen-probability summaries use saved confidence instead of distribution lookup; corrected summaries are independently verified in Drive agent-workspace/2026-11-02-preparation/integrator/T016-OFFLINE-RECONCILIATION.json. Original records/approved wording unchanged. Full task closure and corrected-summary disposition remain; no paid rerun authorized or inferred.

Status: complete
Note (2026-10-31, integrator, RC-D-006): T-016 run 2026-10-31 by Simone (`!`) on her word, though the PLAN listed it unauthorized; 2,730 requests, 0 errors, 66.1M input tokens, $2.78 against a $4.14 central estimate and an $8 cap. Code and aggregate results: PR #146 (`reclass/t016-repilot`); raw answers stay in the re-pilot folder. PI ruled 2026-10-31 (1 a + c): weak questions are reworded and a not-applicable option is added to forced-choice activity items where coherent with the codebook; a subagent drafts and the PI approves; the change is a codebook delta with a new signature. Rewording and choices C1-C10 ruled 2026-10-31 (drafts `agent-workspace/2026-10-27-reclass-plan/t016-rewording/`); Simone approved a small paid rerun of the reworded items ("3 ok rerun"); codebook delta RC-D-007 in preparation.
Scope (RC-D-005, E9): T-016 re-pilots every jev question generated from the re-signed codebook (52 questions, incl. the role part): the re-signed CX items and the non-CX items its card already lists, plus every item whose question is new in RC-D-005 (W05-W43, W10), the year questions without `unknown` (12 a), and the part-prompt sentence and temporary answer (W01-W03) on the long pages of the RS-008/RS-009 set, each run under the shared system prompt (W04, Stage 6 variant for the cross-page relation); per question: answer distribution, chosen-answer probability and comparison with the prior wording where it exists. The agent prepares the command and cost estimate; Simone runs it; the PI rules on the results before T-011.
Type: spike
Priority: critical-path
Spec refs: R-015, R-016, R-020..R-025, R-084, A-020, C-002
Decision refs: none (r2#3)

#### Objective
A paid re-pilot, run by Simone before the build (r2#3), of every reworded item: the re-signed CX items (CX-01.3†; X01-X11 plus r2#9, #10, #19) and the non-CX items whose rulings commit to a re-pilot: the amended `confirms_activity` / C04, A01, the 9-value verdict question (r2#7), interface (r2#20), `governance_direction` (r2#58), `service_domain` (r2#62) and `governance_form` multi-select (S6 c). The agent prepares the exact command and a cost estimate; Simone runs it via `! <command>` (red line 4). The PI rules on the results before T-011 relies on the wording.

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| Signed items | codebook, T-010 | signed | stop |
| Generated questions for those items | T-013 | generated | stop |
| RS-004 re-pilot pattern (`unclear2.py`), RS-005 prior answers, RS-024 `pilot/` | Drive | as listed | stop |
| RS-008 / RS-009 pages | local | — | stop |
| RS-031 jev key | environment | valid | stop |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Re-pilot report and answers | `H:/My Drive/Research/G3O/agent-workspace/2026-10-27-reclass-plan/repilot-v27/`† (`REPILOT-REPORT.md`†, answers jsonl, command file with the `! <command>` line and cost estimate) | PI, T-011, T-040 | per item: answer distribution, probability, comparison with the prior wording where it exists; every request id kept |

#### Execution resources
- Persona/role: integrator prepares; Simone runs the paid re-pilot via `!` (RC-D-002 O5)
- Tools/connectors: Python, jev client (RS-012); command prepared for Simone to run as `! <command>`
- Skills/protocols: none beyond this plan
- Working directory/environment: a lane worktree `C:/Users/spaci/worktrees/G3O-<lane>/`† (scripts, branched from `origin/main` `375f1ff`); outputs to the re-pilot folder; Simone's shell for the paid run

#### Dependencies
- Requires: T-010, T-013
- Enables: T-011
- Can run with: T-002, T-012, T-014, T-040, T-061, T-063 (W2)
- Researcher gates: PI approves the cost estimate; Simone runs the paid command (red line 4); PI rules on the results

#### Ownership and collision control
- Read scope: codebook, RS-004, RS-005, RS-008, RS-009, RS-024
- Write claim: the re-pilot folder
- Shared surfaces: none

#### Procedure boundary
- Included: preparing the command and estimate; reporting on the run Simone launches
- Excluded: running any paid call itself; rewording any item (PI)
- Fixed decisions: r2#3 (re-pilot before the build); red line 4

#### Spec-change reporting
- Spec version: SPEC v001.6 (RC-D-002)
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: an item's answers suggest the wording does not work as signed
- Stop boundary: T-011 for that item
- Safe continuation: the other items
- Forbidden: editing `SPEC.md`, `RESOURCES.md`, `PLAN.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: every listed item has answers; call count matches pages × items
- Independent review: integrator spot-checks 5 request ids
- Acceptance tests: informs A-020, A-011, A-012
- Failure/rollback: none needed (measurement only)

#### Decision points
none

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
Report, answers and the paid-run record (command, estimate, actual cost) written; PI ruling on the results recorded by the integrator.

#### Chunking trigger
More pages or items than in the approved estimate → new paid gate.

### T-020 — Build the token-based page chunker and combination rule

Current PI disposition (2026-11-02, RC-D-013): DP-007 is resolved as uniform 90% margin, preserving the approved bases; effective rates Latin0.5795/CJK0.6479/Thai0.6346. Earlier no-margin statements below are historical. Implementation, actual whole-request overhead, runtime verification and accepted T-027 composition remain required, so T-020 stays blocked. Exact ruling: archive/records/DP007-PI-ruling.json.

Preparation update (2026-11-02): approved UTF8 tokens/byte Latin0.305/CJK0.341/Thai0.334 implemented and independently verified on separate ffb5be23fe8b25cdf12ee4315002e8c8d88c7bce;66engineer tests plus independent byte/mixed/lossless/guard assertions pass. Thai n3 remains thin. Default/partial margin configurations cannot pass assert_calibrated; no DP-007 margin chosen. Status stays blocked. Unchanged legacy combination code predates RC-D-010/T-027 and is not imported or recertified by this calibration. WholeT020/runtime acceptance remains pending.

Status: blocked
Progress (2026-11-08, integrator; RC-D-023 B-Q1 b): the answer-combination half of T-020 (R-044 rule types and mapping steps) moves to the shared `g3o/common/part_combine.py`, built in the T-021 lane (`orch1108/b-t021`); T-020 keeps chunking.
Progress (2026-11-04, integrator, RC-D-015): the e4e47ab prep was ported byte-identically and merged in PR #156 (35a03ae): 90% margin default, pooled split, local paths stripped from the public fixture (C5 b). It is still blocked on runtime/provider token accounting, the T-026 pooled builder, T-027 call-site composition and the T-031 review.
Note (2026-10-31, integrator, RC-D-006): token estimator constants (PI 2 a): tokens per byte, the T-002 medians: Latin 0.305 (64 requests), CJK 0.341 (10), Thai 0.334 (3, a thin sample). The provisional single constant 0.3947 erred by -32% to +84% on Latin. DP-007 is still required. When the extractor code lands, T-020 pins `anthropic==2.3.0` in `requirements.txt` / `pyproject.toml` (now installed only in the shared venv) (P5). Flag: jev refused requests estimated at 29.6k tokens and accepted one at 26.1k (T-002), below C-004's 32k; size chunks below the observed refusal until settled.
Progress (2026-10-30, integrator): code and 52 tests on `reclass/t020-chunks` `45309d2` (local, not pushed; integrator re-ran the 52 tests, pass). Blocked on: T-002 estimator constants and the DP-007 margin (done condition); five stopped fields needing PI rulings, one of them a signed-codebook gap (`core.activity_relation_cross_page` priority order lacks `has_component` and `governed_by`, so a codebook delta and re-signature are needed); return report items listed for the PI 2026-10-30. RC-D-005 (approved 2026-10-30): the five stopped fields are ruled (7 a, 8 b, 9 a, 10 a, 11 a) and the ten readings settled (SPEC v001.9 R-044, C-004); still waits for T-002 and DP-007.
Type: build
Priority: critical-path
Spec refs: R-044, R-045 (RC-D-003), C-004, A-021
Decision refs: DEC-008

#### Objective
Chunk pages by estimated tokens to fit jev's 32k-token state limit, keeping halve-and-retry as a fallback (DEC-008 c). Combine chunk answers per CX-01.2 §11.1 and record which chunk produced each code (chunk ids carried for R-044). The estimator constant comes from T-002 (soft edge): the build starts in W1 and the constant is filled in after T-002. RC-D-002 row 41: the combination implements the per-item combine rules read from the codebook (r2#42, R-044 v001.6), replacing the X16 three-rule list; the S3 a verdict order; and a split routine that T-026 reuses for pooled Stage 6 evidence (r2#6, C-004).

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| RS-004 `byte_chunks` | Drive | — | fallback logic reference |
| RS-014 Stage 6 split logic | G3O `origin/main` `375f1ff` | — | alternative reference |
| RS-024 §11.1 (L184) | Drive | frozen | stop |
| T-002 estimator constant | `SPIKE-T002.md`† | done | build with a placeholder constant; fill once T-002 reports |
| Per-item combining rules (RC-D-002 row 41) | codebook (T-010) via the T-013 loader | merged | build with the rule types as configuration; read them from the codebook once T-013 merges |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Chunker module | `g3o/common/page_chunks.py`†, `tests/test_page_chunks.py`† on branch `reclass/t020-chunks`† | T-021, T-022, T-023 | deterministic; chunk ids carried; estimator constant per script configurable |

#### Execution resources
- Persona/role: engineer
- Tools/connectors: Python, pytest
- Skills/protocols: none beyond this plan
- Working directory/environment: lane worktree `C:/Users/spaci/worktrees/G3O-eng-a/`† on `reclass/t020-chunks`†, branched from `origin/main` `375f1ff` (never the shared checkout `C:/Users/spaci/repos/G3O`)

#### Dependencies
- Requires: none
- Enables: T-021, T-022, T-023
- Can run with: T-001, T-010, T-013, T-097
- Researcher gates: none beyond push

#### Ownership and collision control
- Read scope: RS-004, RS-014, RS-024
- Write claim: the two new files
- Shared surfaces: none

#### Procedure boundary
- Included: chunking, combination, estimator plumbing
- Excluded: jev calls
- Fixed decisions: DEC-008 c; R-044 combination rule

#### Spec-change reporting
- Spec version: SPEC v001.4 → Stage 6 locked version
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: §11.1 is ambiguous for a field type; T-002 shows the estimator cannot keep chunks under 32k for some script even with the fallback
- Stop boundary: the affected field
- Safe continuation: rest
- Forbidden: editing `SPEC.md`, `RESOURCES.md`, `PLAN.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: unit tests on ordered vocabularies, yes/no items and page fields; tests that over-limit chunks trigger halve-and-retry; one test per combining-rule type and for the S3 a order (RC-D-002 row 41)
- Independent review: T-031
- Acceptance tests: A-021 (via T-041)
- Failure/rollback: branch

#### Decision points
- DP-007: Safety margin below the 32k-token limit for the estimator
  - Default: PI selected uniform 90% margin on all three approved bases (RC-D-013, 2026-11-02); supersedes the original script-specific default.
  - Recommendation: PI-selected uniform 90% — decision resolved by PI; whole-request overhead and runtime checks remain required. Original recommendation is retained in the pre-safe-review archive.

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
Tests pass with the T-002 constant in place.

#### Chunking trigger
none

### T-021 — Build the jev pass-1 page coder stage

RC-D-024 recovery update (2026-11-07; supersedes conflicting older progress notes): Local recovery implements >=75% failed verdict-request parts by current leaf COUNT, successful votes below threshold, full chrome then emails, signed priority restoration and per-institution timing. Reopened gates and descendants are pending until T030 executes their new rounds. Source_type stays T015. Local tests do not establish runtime integration.

Status: in-progress
Progress (2026-11-28, integrator; RC-D-052): the chrome sent to the page coder and extractor is filtered (±30 words around the institution's name and contact signals, 18,000-token backstop, coder sentence); stored record keeps full chrome; a request over budget on its fixed part fails the page (jev_request_overhead_over_limit); failing tests first.
Progress (2026-11-25, integrator; RC-D-051 wording 1, choices a and d): every page request carries the master's `institution_type` and, where not blank, `disambiguation` as `institution_type` and `institution_disambiguation`, after `level_of_government`; a blank cell is left out; followed pages carry the searched page's values (`jev_page_code.py`, `perpage_inputs_v27.py`, `follow_v27.py`; packet item W-09 in `questions/v27/page.json`; commit 6fef4fe on `reclass/o1124-next`).
Progress (2026-11-21, integrator; RC-D-044 C189 detail): the PageFailed error detail is kept (`g3o/classify/jev_page_code.py`; test aa0eb6c, fix 7dfc35d) on `reclass/o1120-candidate` 3c441e6 (local, not landed).
Progress (2026-11-17, integrator; RC-D-036 83 b, RC-D-037 95 a): the page's first pass-1 extractor request carries the residual `source_type` quote task; the RC-D-024 note "Source_type stays T015" and the 2026-11-08 "no `source_type` (B-Q3 a)" are superseded on that point.
Progress (2026-11-17, integrator; RC-D-038 134): the `all_batch` and `mix` modes restructure the per-page stage logic; see T-022 and SPEC C-009.
Progress (2026-11-08, integrator; RC-D-023): readiness check done (lane B). Build on `orch1108/b-t021`: shared `part_combine.py` (B-Q1 b); provisional 0.8-bar combination for gates, re-combine and re-gate after the support check as a pure function for T-030 (B-Q2 b); no `source_type` (B-Q3 a); chrome text for the two contact questions (B-Q4 b); missing request id = failed part (B-Q5); one part layout per page across rounds (B-Q6).
Type: build
Priority: critical-path
Spec refs: R-001, R-002, R-008, R-015, R-020, R-021, R-023, R-026, R-030, R-081
Decision refs: DEC-004

#### Objective
A stage that:
- sends each page, chunked, to jev with the page question set;
- records the answers through the shared jev answer record (T-027): probabilities, confidence, model id, request id;
- applies the 0.8 threshold flags;
- RC-D-002 row 42: asks X17 and the residual `source_type` (the residual `source_type` question moves to T-015, RC-D-002 O2); sets `not_assessable` mechanically (never asked, C1 a); asks no page `content_*` descriptive or safeguard items (they are derived); the A05 relationship moves to T-023; asks in round and gate order (R-008).

The completeness flag comes from jev; the follow-up links come from the T-022 nano call (P5 / Q-018). RC-D-002 F: follow-up link candidates come from the stored page links (T-014), and the quote step selects among them (T-022).

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| T-011 page question set | branch | merged | stop |
| T-012 enums | branch | merged | stop |
| T-020 chunker | branch | merged | stop |
| T-027 record module | branch | merged | stop |
| T-002 numbers | spikes folder | done | stop |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Pass-1 stage | `g3o/classify/jev_page_code.py`†, `g3o/run/presweep/stage_page_code.py`†, tests on branch `reclass/t021-pass1`† | T-023, T-025, T-030 | per-page artifact with verdict, CX page fields, completeness flag, chunk ids |

#### Execution resources
- Persona/role: engineer
- Tools/connectors: jev client (RS-012), pytest with mocks (RS-019 pattern)
- Skills/protocols: none beyond this plan
- Working directory/environment: lane worktree `C:/Users/spaci/worktrees/G3O-eng-a/`† on `reclass/t021-pass1`†, branched from `origin/main` `375f1ff` (never the shared checkout `C:/Users/spaci/repos/G3O`)

#### Dependencies
- Requires: T-002, T-011, T-012, T-020, T-027
- Enables: T-023, T-025, T-030
- Can run with: T-015, T-050
- Researcher gates: none beyond push

#### Ownership and collision control
- Read scope: T-011, T-012, T-020, T-027 outputs
- Write claim: the new modules and tests
- Shared surfaces: orchestrator wiring → T-030 (eng-b)

#### Procedure boundary
- Included: stage module
- Excluded: orchestrator edits; nano call (T-022)
- Fixed decisions: R-081 threshold 0.8; DEC-004 a storage via T-027

#### Spec-change reporting
- Spec version: SPEC v001.4 → Stage 6 locked version
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: jev rejects a question shape
- Stop boundary: T-023
- Safe continuation: T-025 against mocks
- Forbidden: editing `SPEC.md`, `RESOURCES.md`, `PLAN.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: mocked tests for threshold flags and chunked pages
- Independent review: T-031
- Acceptance tests: A-011, A-013 (via T-041)
- Failure/rollback: branch

#### Decision points
none

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
Tests pass.

#### Chunking trigger
More than 1 week → split CX fields from the verdict.

### T-022 — Rework the nano extraction call (spans, pass-1 quotes, links, residual free text)

RC-D-014 (2026-11-04; rulings by Simone, approved): S3 b: the pass-1 prompt text is approved later, in the single wording packet before the T-030 merge (see T-011). P5 a: span offsets count from the start of the whole page (DP-008).

Status: complete
Progress (2026-11-25, integrator; RC-D-051 wording 3): the follow-link task of `extract_v27.md` names any AI activity the page mentions (generative AI or any other tool or activity the page calls AI, artificial intelligence or machine learning); the PI approved the text (chat "approve all", 2026-11-24), and `PASS1_SYSTEM_SHA256` moves from e2a6b491… to 2c702f9f3190cc540929ec56418c811a58e0e7bcfbbd181975c80f1d3e19b9f4 (commit fb98d00).
Progress (2026-11-25, integrator; RC-D-050): the passage matcher of `g3o/extract/parser_v27.py` (named on no card; recorded on this card as the nearest, write claim `g3o/extract/{batch,client,parser,salvage}.py`) takes the two defect fixes of SPEC section RC-D-050.
Progress (2026-11-21, integrator; RC-D-045 ruling P): under codebook r17 the assembled pass-1 and pass-2 system prompts change (the opening line; the translation rule; one "GenAI" in the vendor rule; `agent-workspace/2026-11-21-integrator/r17-rebuild/PROMPT-DIFF.md`); the PI approved the diff together with the signature (chat "signed, go ahead"), and the pins move: `PASS1_SYSTEM_SHA256` 48f7c2ed… -> 2024c61dc6c1600c1f9b20b9acd4ff5fd3c02627f47579269b5ddd08055a6d2b, `PASS2_SYSTEM_SHA256` fdcd47f2… -> b96e903420aca2eb8b342da2128c9e44237fec533ba5be88d05046bcc3174bb9. The X35 instruction, the Stage 6 quote instruction and the P-2c question are unchanged. Status unchanged.
Progress (2026-11-21, integrator; RC-D-044 Def6, Q2 a, Q3 a): one cap covers every extractor call (pass 1, pass 2 and the Stage 6 quote step); the value 21,000 lives in the runtime file (`extractor_max_tokens`), outside the repo, and the repo adds only the guard `SYNC_MAX_TOKENS = 21_333`, which refuses a higher cap (`g3o/extract/anthropic_client.py`, `g3o/run/presweep/instrument_binding.py`; tests 4cc4b26, guard eaa0a2c on `reclass/o1120-candidate` 3c441e6 (local, not landed)). Revises ruling 4 a. No rule exists for a response cut on every retry (known gap). SPEC section RC-D-044. Status unchanged.
Progress (2026-11-17, integrator; RC-D-038 134, 137 b, 143 a; Q152 a, Q174 a, Q175 a, Q178 a): the extractor's Message Batches use is a per-run option (SPEC C-009): `all_batch`, `mix` (first-round page requests batched, follow-ups live) or `no_batch`, default `mix`, spelled as built (`config.py`, `v27_extractor_mode`); the operator sees an estimated cost and time per mode before each run; the first paid run may go `no_batch`. A batch whose id was never journaled is recovered by the operator with `record_submit_outcome`, and the stage stops until then (Q174 a); after a short results stream the operator step `record_batch_abandoned` marks the batch collected and the missing requests queue again (Q175 a); a batched response's request id is `batch:<batch_id>/<message_id>` (Q178 a). Built on the integration line: a4e9655 (merge 3865fa9), 9e0d824, f60bcb4, 310c97f; chunked submit bcf72bc.
Progress (2026-11-17, integrator; RC-D-041 Q203 b): under codebook r16 the assembled pass-1 system prompt gains a `core.developer` section (A8.1 a) and the `core.contracting_party` section loses "from lookup or page" (rules/0 trim); the PI approved the diff (chat "1 approved"), and the pin `PASS1_SYSTEM_SHA256` moves to 393c9b4b17cb8284c311d44f326dc4137f59b0cf92262ef94da14e461d83b375 on `reclass/o1117-r16sign`; pass 2 is unchanged.
Progress (2026-11-08, integrator; RC-D-023 C-1 a): the extractor is called once per page after its pass 1 and before following; each followed page gets its own call (replaces RC-D-021 "once per run, after T-025").
Progress (2026-11-08, integrator; status sync): complete. Done condition met on `main` `3f077de`: tests pass (`test_extract_v27` 52, `test_stage_extract_v27` 13; CI green) and the pass-1 prompt is PI-approved (P-1 a, RC-D-021). The generated prompt install stays at the T-030 merge; T-031 review open.
Progress (2026-11-05, integrator; RC-D-021): the pass-1 prompt is approved (P-1 a, wording packet; RC-D-014 S3 b met). Review fixes F2 (usage of billed-but-failed responses; failed pages not reported as skipped), F3 (empty anchors stay unresolved) and F6 (one bad code no longer stops the stage) go on branch `orch1107/g-pass2`.
Progress (2026-11-05, integrator; RC-D-019): remainder built and merged PR #172 (43c8e7e): `_run_extract_v27` in `g3o/run/presweep/stage_extract.py` (orchestrator call site left to T-030), `anthropic==2.3.0` in `requirements.txt`. Generated prompt install stays at the T-030 merge (RC-D-017 P5). Open: PI prompt approval (packet), T-031.
Progress (2026-11-04, integrator; RC-D-017): C22/C23 move to T-032 ("5 a"); quote tasks show the chosen answer ("6"; reverses r2#18); 200-character cap in the prompt for quotes, link passages and field support, over-cap kept whole and flagged ("3", "5a", "2 whole"). Slice on `orch1105/b-t022` `241aa03` (unpushed); P-1 slot `agent-workspace/2026-11-05-v27-orch/lane-b/v27-wording-packet-P-1.*`. Remaining: `stage_extract.py` wiring, T-030 packaging, packet approval, T-031.
Type: build
Priority: critical-path
Spec refs: R-001, R-003, R-006, R-020, R-021, R-023, R-030, R-031, R-040, R-041, R-044, C-001
Decision refs: DEC-009, DEC-010, DEC-016

#### Objective
One nano Batch call per page after pass 1, scoped per item to match the SPEC (review M6):
1. verbatim supporting quotes for every positive / substantive **pass-1 page code** on **every** page, whatever its verdict (R-040, R-041; Q-010 a: negative, `unknown`, `_NA_` codes need none), per chunk, each from the chunk that produced the code (PF-002, R-044) — so a positive CX page field (R-020, R-021, R-023) on e.g. a `background_only` page is supported rather than downgraded by construction;
2. follow-up links for every page pass 1 marks incomplete (R-030, R-031; P5), whatever its verdict;
3. activity segmentation as **character spans only** (DEC-010 a), so no paraphrase reaches jev — only on pages with one of the 5 R-003 verdicts (`confirms_activity`, `ambiguous_genai`, `ambiguous_attribution`, `other_body`, `event_only`);
4. the residual free-text fields routed to nano under DEC-009 a (`activity_name`, `tool_name`, `vendor`, `reported_outcomes`, `reported_incidents`, `scope_notes`), each value carrying its verbatim supporting text (R-006, R-040).

Pages with no positive page code, complete, and outside the 5 verdicts need no nano request.

RC-D-002 row 43: the quote step is blind to the answer for the field it quotes but may see that a gate is not `none` (r2#18), and makes the named selections of C-001 (SPEC v001.6). Item 2 becomes selecting follow-up links among the page's stored links (r2#48; needs T-014). C22 / C23 spans only when the CX-61 gate is not `none` (r2#9). The A09 scale number is copied verbatim, with the unit picked by the classifier (C4 a), and the X26 date is coded by the quote step. It also extracts C12 `model_name` and the A05 actor name. The residual free-text list in item 4 follows the codebook coder column (r2#28: `scope_notes` gone, `vendor` split into developer and contracting party). X19 is dropped: no extraction-time quote cap (r2#17). The prompts are generated from the codebook by T-013.

The 60,000-character head+tail cap (`g3o/extract/batch.py:49` `DEFAULT_TEXT_CAP_CHARS`) does not apply on the v2.7 path. Quotes for pass-2 codes are T-032's job.

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| RS-015 batch/client/parser/salvage | G3O `origin/main` `375f1ff` | — | stop |
| T-010 contract | branch | signed | stop |
| T-012 enums | branch | merged | stop |
| T-020 chunker | branch | merged | stop |
| T-021 artifact shape | branch | merged or mocked | use mock |
| Generated prompt sections | T-013 | merged | stop |
| Stored chrome text and links | T-014 | merged | stop |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Nano extraction | `g3o/extract/{batch,client,parser,salvage}.py`, `g3o/extract/prompts/extract_v27.md`†, `g3o/run/presweep/stage_extract.py`, plus the new Anthropic client module† (RC-D-001), on branch `reclass/t022-nano`† | T-023, T-024, T-025, T-032 | output never carries a code field (C-001); spans as offsets, only for the 5 R-003 verdicts; a quote (or recorded empty result) for every positive / substantive pass-1 page code on every page; links for every incomplete page; every nano free-text value has supporting text; quotes tagged with chunk id; no head+tail truncation on the v2.7 path |

#### Execution resources
- Persona/role: engineer
- Tools/connectors: new Anthropic Messages + Message Batches client for `claude-haiku-5-5` at medium effort (RC-D-001 A; the OpenAI client in RS-015 stays for the v2.5 path), pytest; load the `claude-api` skill
- Skills/protocols: none beyond this plan
- Working directory/environment: lane worktree `C:/Users/spaci/worktrees/G3O-eng-c/`† on `reclass/t022-nano`†, branched from `origin/main` `375f1ff` (never the shared checkout `C:/Users/spaci/repos/G3O`)

#### Dependencies
- Requires: T-010, T-012, T-013, T-014, T-020 (RC-D-002 row 43, N34)
- Enables: T-015, T-023, T-024, T-025, T-032
- Can run with: T-003, T-011, T-027 (W3)
- Researcher gates: PI approves the nano prompt text; push gate

#### Ownership and collision control
- Read scope: RS-015, T-010, T-012, T-020, T-021 outputs
- Write claim: the listed extract files; install of the generated `g3o/extract/prompts/system_prompt.md` and `g3o/extract/prompts/output_contract.md` (RC-D-008)
- Shared surfaces: `stage_extract.py` — sole owner T-022; the nano Batch client is reused read-only by T-032

#### Procedure boundary
- Included: extraction for pass-1 quotes (all pages), links (all incomplete pages), spans (5 R-003 verdicts), residual free text with supporting text
- Excluded: quote verification (T-024); pass-2 quotes (T-032)
- Fixed decisions: C-001; DEC-009 a; DEC-010 a; R-044 chunk provenance

#### Spec-change reporting
- Spec version: SPEC v001.4 → Stage 6 locked version
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: removing the 60k cap breaks the Batch request size; spans cannot be produced reliably on chunked pages
- Stop boundary: T-024
- Safe continuation: T-023 against mocks
- Forbidden: editing `SPEC.md`, `RESOURCES.md`, `PLAN.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: parser tests; grep confirms no code value is parsed from nano output; tests that quotes carry chunk ids
- Self-check: request-selection tests — a `background_only` page with a positive CX page code gets a quote request; an incomplete `no_genai` page gets a links request; spans are requested only for the 5 R-003 verdicts; every nano free-text value in the fixtures has supporting text
- Independent review: T-031
- Acceptance tests: A-003, A-021 (via T-041)
- Failure/rollback: branch

#### Decision points
- DP-008: Coordinate base for the character spans on chunked pages
  - Default: ruled by the PI (RC-D-014, 2026-11-04): offsets count from the start of the whole page (PI P5 a). Original default: offsets into the full page text
  - Recommendation: full-page offsets — they stay stable whatever the chunker does, and T-023 marks spans on the full page

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
Tests pass; nano prompt approved by the PI.

#### Chunking trigger
Split links from quotes if the parser work exceeds 1 week.

### T-023 — Build the jev pass-2 activity coder

RC-D-025 A2/B2 a: `permanent_pilot` is a classifier answer in the activity request; a supported `yes` sets final `adoption_stage` = `production` only when the stage answer is `pilot` or `production`; other stages keep the classifier answer and the flag is kept as coded.
RC-D-024 recovery update (2026-11-07; supersedes conflicting older progress notes): Exact approved P-2c question codes each activity pair; earlier span start is lhs. Equal starts are ordered by the RC-D-044 tie-break (span start, then activity id in string order) and asked once. linked_activity propagates through quote/support/finalization keys, including3+activities. Reopened gates are pending for T030. Local verification does not establish runtime completion.

Status: in-progress
Progress (2026-11-21, integrator; RC-D-044 Def4 D4-C, Q8 a, Q11 a): equal-start pairs are ordered by span start, then activity id in plain string order, and asked once; no stored member; reverses RC-D-024 row 8 (SPEC R-014). The activity question-set hash moves (the `same_start` builder note changed; no asked text changed). `g3o/classify/jev_activity_code.py`, `g3o/classify/questions/v27/activity.json`; 901e340 on `reclass/o1120-candidate` 3c441e6 (local, not landed).
Progress (2026-11-08, integrator; RC-D-023): T-023 combines parts through the shared `g3o/common/part_combine.py` (mocked until the T-021 lane lands it) and applies the same re-combine and re-gate after the support check (B-Q2 b); missing request id = failed part (B-Q5).
Progress (2026-11-05, integrator; RC-D-021): P-2c a: the T-023 activity record carries, for each `activity_segment` pair, the other activity of the pair; the pass-2 quote task is one per pair, with field `linked_activity` and the approved question (RC-D-021).
Type: build
Priority: critical-path
Spec refs: R-001, R-003, R-004, R-006, R-008, R-017, R-022, R-026
Decision refs: DEC-009, DEC-010

#### Objective
jev coding per (page × activity span), with the span marked in the page text (DEC-010 a): Group D enums and flags under v2.6 rules, the CX-01.2 finding fields, and the jev Choice free-text fields (DEC-009 a).

RC-D-002 row 44: pass 2 adds applicability keyed on `activity_type` (r2#8; governance-only items gate on action type `governance`, T4); C10; C11 per r2#20; developer and contracting party (r2#24; core supplier role = contracting party, T5); A04; the C17 year method (r2#50); C09 as the only purchase home (r2#14); A01; A02 narrowed (r2#11); A03 multi-select (S6 c); A09 unit (C4 a); four-answer safeguards (r2#10); the CX-61 gate (r2#9); `governance_direction`, `service_domain`; the per-activity relationship (r2#23); the C07 relation question with the shared relation list (R-017, r2#22); the discontinuation value inside signed CX-61 (C2 a). It codes activities on all 5 verdicts (r2#51), in round and gate order (R-008).

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| T-011 activity question set | branch | merged | stop |
| T-021 page artifact | branch | merged | stop |
| T-022 spans | branch | merged | stop |
| T-020 chunker, T-027 record | branch | merged | stop |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Pass-2 stage | `g3o/classify/jev_activity_code.py`†, `g3o/run/presweep/stage_activity_code.py`†, tests on branch `reclass/t023-pass2`† | T-026, T-032 | one record per activity, linked to page, span and chunk |

#### Execution resources
- Persona/role: engineer
- Tools/connectors: jev client (RS-012), pytest with mocks
- Skills/protocols: none beyond this plan
- Working directory/environment: lane worktree `C:/Users/spaci/worktrees/G3O-eng-a/`† on `reclass/t023-pass2`†, branched from `origin/main` `375f1ff` (never the shared checkout `C:/Users/spaci/repos/G3O`)

#### Dependencies
- Requires: T-011, T-020, T-021, T-022, T-027
- Enables: T-026, T-032
- Can run with: T-025, T-051
- Researcher gates: none beyond push

#### Ownership and collision control
- Read scope: T-011, T-020, T-021, T-022, T-027 outputs
- Write claim: the new modules and tests
- Shared surfaces: orchestrator → T-030 (eng-b)

#### Procedure boundary
- Included: pass 2
- Excluded: consolidation (T-026); quote extraction (T-032)
- Fixed decisions: DEC-010 a (spans only); DEC-009 a routing

#### Spec-change reporting
- Spec version: SPEC v001.4 → Stage 6 locked version
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: the activity context exceeds the state limit after chunking
- Stop boundary: affected pages
- Safe continuation: rest
- Forbidden: editing `SPEC.md`, `RESOURCES.md`, `PLAN.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: mocked multi-activity tests; tests that no nano text other than span offsets enters the jev request
- Independent review: T-031
- Acceptance tests: A-003 (via T-041)
- Failure/rollback: branch

#### Decision points
none

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
Tests pass.

#### Chunking trigger
Split the CX finding fields from Group D.

### T-032 — Build the pass-2 supporting-text call

RC-D-014 (2026-11-04; rulings by Simone, approved): S3 b: the pass-2 prompt text is approved later, in the single wording packet before the T-030 merge (see T-011). P6 a: one request per page (DP-009).

Status: complete
Progress (2026-11-08, integrator; status sync; RC-D-022): complete. Done condition met: `test_pass2_support` 52 pass on `main` `3f077de`; P-2 a, P-2b a and P-2c a PI-approved (RC-D-021); merged PRs #172, #174, #190. P-3 a: the P-2 system prompt stays unchanged (no sentence on `linked_activity`). T-031 review open.
Progress (2026-11-05, integrator; RC-D-019): pass-2 support call built: `g3o/extract/pass2_support.py`, prompt DRAFT `prompts/pass2_support_v27.md` (PR #172); exemptions read from the codebook only (D1 b); `core.activity_segment` quote-task question slot (D2 c, DRAFT 2) on `orch1106/d-t022` (34c2fcb). Drafts: `agent-workspace/2026-11-06-v27-orch/lane-d-pass2-prompt-draft.md`. Open: packet approval, T-031.
Type: build
Priority: critical-path
Spec refs: R-040, R-044, C-001, A-003, A-021
Decision refs: DEC-010

#### Objective
After jev pass 2, nano extracts verbatim supporting text for every positive or substantive activity-level code. Each quote comes from the chunk that produced the code (PF-001, R-040, R-044). Output carries no code values (C-001). RC-D-002 row 43: the T-022 quote-step rules apply (blind to the answer, gate-aware, r2#18; named selections per C-001 v001.6); C22 / C23 spans only when the CX-61 gate is not `none` (r2#9); prompts generated by T-013.

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| T-022 nano Batch client and chunk-tagged quote format | branch | merged | stop |
| T-023 activity records | branch | merged | stop |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Pass-2 support module | `g3o/extract/pass2_support.py`† + tests on branch `reclass/t032-pass2-quotes`† | T-024, T-030 | one quote record per (activity, code) with chunk id; no code field |

#### Execution resources
- Persona/role: engineer
- Tools/connectors: OpenAI Batch client (RS-015, reused), pytest
- Skills/protocols: none beyond this plan
- Working directory/environment: lane worktree `C:/Users/spaci/worktrees/G3O-eng-c/`† on `reclass/t032-pass2-quotes`†, branched from `origin/main` `375f1ff` (never the shared checkout `C:/Users/spaci/repos/G3O`)

#### Dependencies
- Requires: T-013, T-022, T-023
- Enables: T-024, T-030
- Can run with: none
- Researcher gates: PI approves the pass-2 nano prompt text; push gate

#### Ownership and collision control
- Read scope: T-022, T-023 outputs
- Write claim: `g3o/extract/pass2_support.py`† and its tests
- Shared surfaces: nano Batch client reused read-only (owner T-022); `stage_extract.py` stays with T-022; orchestrator wiring → T-030 (eng-b)

#### Procedure boundary
- Included: pass-2 quote extraction
- Excluded: quote verification (T-024); pass-1 quotes (T-022)
- Fixed decisions: C-001; R-044 chunk provenance; DEC-010 a

#### Spec-change reporting
- Spec version: SPEC v001.4 → Stage 6 locked version
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: a second nano round per page makes runtime or cost infeasible against T-002 numbers
- Stop boundary: T-024 integration of pass-2 quotes
- Safe continuation: T-024 pass-1 path
- Forbidden: editing `SPEC.md`, `RESOURCES.md`, `PLAN.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: fixture tests with multi-activity and chunked pages; grep confirms no code value parsed from nano
- Independent review: T-031
- Acceptance tests: A-003, A-021 (via T-041)
- Failure/rollback: branch

#### Decision points
- DP-009: One nano request per (page × activity) or one per page covering all its activities
  - Default: ruled by the PI (RC-D-014, 2026-11-04): one request per page covering all its activities (PI P6 a). Original default: one request per page covering all activity spans
  - Recommendation: one per page — fewer Batch requests; switch only if T-002 shows per-page requests exceed size limits

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
Tests pass; pass-2 prompt approved by the PI.

#### Chunking trigger
none

### T-024 — Build support check, downgrade and deterministic extraction

RC-D-025 A2: `permanent_pilot` is support-checked (support_required, downgrade to unknown) like other substantive activity codes.
RC-D-024 recovery update (2026-11-07; supersedes conflicting older progress notes): Recovery extension preserves linked_activity in CodeEvidence and SupportResult and in pair quote keys; ordinary non-pair key shape retained. Pair finalization must refuse absent identity instead of mixing different pair votes. Combined regression verification remains due.

RC-D-014 (2026-11-04; rulings by Simone, approved): The support check applies the RC-D-014 match rule (SPEC R-042) with the metric and threshold(s) T-003 calibrates on jev/80% labels; per-script thresholds only where needed (S2 b).

RC-D-011 execution update (2026-11-02): Consume the verified RC-D-011 local normalizer under existing input gates. Actual main/header/footer extraction and contact-gate runtime remain unverified; no task launch.

Status: complete
Progress (2026-11-25, integrator; RC-D-048): the support check reads a bar per checked item from the codebook (`core.support_entailment`, `threshold_by_checked_item`): 0.6 on the page verdict and `action_type`, 0.8 on every other checked item (`g3o/common/support_check.py`).
Progress (2026-11-21, integrator; RC-D-044 Def1, Q10 b): a quote that occurs verbatim in the source, with each edge at a space, the text's end or a character of an unsegmented script, counts as having every word present (SPEC R-042); matcher, threshold and the 0.80 cutoff unchanged. `g3o/common/support_check.py`; tests 5126721, fix 267aef6 on `reclass/o1120-candidate` 3c441e6 (local, not landed). Status unchanged.
Progress (2026-11-08, integrator; status sync): complete. Done condition met: library and follow-ups merged (PRs #175, #178; fixes #187, #189), return reports filed with the integrator (2026-11-06 PR bodies e-t024, e2-t024), `test_support_check` 45 pass on `main` `3f077de`, signed r13 pinned. The X35 entailment call stays a `SupportGateError` stub until T-030/T-035 wire jev; T-031 review open.
Progress (2026-11-05, integrator; RC-D-021): D-3 a amends "It runs between rounds (r2#41)" and O4 below: the extractor makes one call per page after all pass-1 rounds, and the support check runs once, after them (SPEC R-008 v001.24). P-2 a and P-2b a approved; F1, F4, F5 fixes on branches `orch1107/g-pass2` and `orch1107/f-years`; E3 (b) context window for quotes with missing words on `orch1107/f-years`.
Progress (2026-11-05, integrator; RC-D-019): library built on `orch1106/e-t024` (808338c): `g3o/common/support_check.py`. Match rule E1 c (matcher OR 80% rule), entailment window E3 (quote + 200 characters each side, producing part), contact no-address = `not_documented` (E2 a), follow-up on `orch1106/e2-t024`. Still blocked: T-032/T-022 prompt approval, T-012 completion, r13 signature (re-pin of `SIGNED_CODEBOOK_SHA256`).
Type: build
Priority: critical-path
Spec refs: G-002, R-006, R-023 (CX-53), R-040, R-041, R-042, R-044, R-081
Decision refs: DEC-007, DEC-009
Progress (2026-11-01, integrator; RC-D-007/009): Consume handoffs/T-024-label-interface.md: generated multipart labels, first-part alias, signed label_rules, computed-year labels and free-text exception. D-007 per-item support contract is proposed pending approval. No provider call or implementation launch authorized by this note.

#### Objective
A module that fuzzy-matches every supporting quote, from pass 1 (T-022) and pass 2 (T-032), against the stored page text, using pinned `rapidfuzz` and the T-003 threshold. It downgrades unsupported positive or substantive codes, and codes below 0.8 including negatives (to `unclear` / `unknown`), and runs the deterministic extraction for contact emails (when contact = yes) and explicitly stated years (DEC-009 a).

RC-D-002 row 45 adds: X35 entailment per (code, quote) with the chosen-answer probability bar (r2#26); per-item `downgrade_to` except for page verdicts (r2#40); the support-status values incl. "quote does not state the value" and "set by rule" (r2#37, r2#53; SPEC R-041 v001.6); the developer lookup (r2#24), no longer filling `vendor`; contact e-mails stored in full, with domain + count for publication (S4 a, R-058). It runs between rounds (r2#41), not after both passes. RC-D-002 O4: T-024 delivers its checks as a library that T-021 and T-023 call between rounds; no new graph edge (RC-D-002 open item resolved by PI, 2026-10-29, chat "all accepted"). X22 / X27 / X28 / X37 / X38 go to T-015 (RC-D-002 O2).

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| Approved metric and threshold | T-003, spikes folder | PI-approved (Q-020 b) | stop |
| Pass-1 page-code quotes | T-022 | merged | stop |
| Pass-2 activity-code quotes | T-032 | merged | stop |
| v2.7 enums and no-evidence values | T-012 | merged | stop |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Support check, downgrade and deterministic extraction module, plus tests | `g3o/common/support_check.py`†, tests; branch `reclass/t024-support`† | T-026, T-028, T-041 | each downgrade records its reason (`no_quote`, `low_confidence`); matcher library pinned |

#### Execution resources
- Persona/role: engineer (lane eng-c)
- Tools/connectors: Python, pytest, pinned `rapidfuzz` (DEC-007 a)
- Skills/protocols: none beyond this plan
- Working directory/environment: lane worktree `C:/Users/spaci/worktrees/G3O-eng-c/`†, feature branch from `origin/main` `375f1ff` (never the shared checkout `C:/Users/spaci/repos/G3O`)

#### Dependencies
- Requires: T-003, T-012, T-022, T-032, T-064 (RC-D-017)
- Enables: T-026, T-028, T-041, T-043, T-044
- Can run with: none (W7)
- Researcher gates: push of the branch

#### Ownership and collision control
- Read scope: T-003 report, T-022 and T-032 modules, T-012 enum modules
- Write claim: `g3o/common/support_check.py`† and its tests
- Shared surfaces: none

#### Procedure boundary
- Included: quote check, downgrade, deterministic fields (contact emails, explicit years)
- Excluded: the threshold choice (T-003, PI); quote extraction (T-022, T-032)
- Fixed decisions: one threshold 0.8 for all codes (R-081; chosen-answer probability, RC-D-002 row 24); only positive or substantive codes need support (Q-010 a); presence check only, not entailment (R-042), with X35 entailment as a separate layer (RC-D-002 row 17); DEC-007 a; DEC-009 a

#### Spec-change reporting
- Spec version: SPEC v001.4 (`C:/Users/spaci/repos/G3O/planning/SPEC.md`), the Stage 6 locked version once locked
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: a field has no defined no-evidence value
- Stop boundary: that field
- Safe continuation: all other fields
- Forbidden: editing `SPEC.md`, `RESOURCES.md`, `PLAN.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: tests per the R-041 value list (Q-010 a), including a negative code below 0.8
- Self-check: quotes from both passes are checked, and a chunked-page quote is matched in the chunk that produced the code (R-044)
- Independent review: T-031
- Acceptance tests: A-002; A-016 via T-082
- Failure/rollback: branch

#### Decision points
none

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
Tests pass on branch `reclass/t024-support`†, return report filed with the integrator.

#### Chunking trigger
none

### T-025 — Build link following (3 hops, URL cap, once per URL, provenance)

RC-D-014 (2026-11-04; rulings by Simone, approved): S4 a: the per-institution followed-URL cap is 10. The cap gate is met; the build sets 10 as the configured value.

Status: pending
Progress (2026-11-25, integrator; RC-D-051 wording 3): links are chosen for any AI activity the page mentions (T-022 line of the same date); the cap of 10 followed URLs and the 3-hop limit are unchanged.
Progress (2026-11-17, integrator; RC-D-036, RC-D-037): the follow provenance reaches the source row as `discovery_path` = `searched`, `followed_hop_<n>` or `backfill_followed` (61 a); unread follow rows keep `discovery_path` = `not_asked` (116 a). Follow attempts not reviewed enter Stage 6 as failed unreviewed pages with a source row per URL (79 b, built by 96 a / 102 a); followed pages are fetched with the run's searched-page settings (80 a); pages complete only in an extra round are not followed (82 c). Rules: SPEC sections RC-D-036 and RC-D-037.
Progress (2026-11-08, integrator; RC-D-023): built on `orch1108/c-t025` `d721dac` with open rules injected; rulings C-1 a, C-Q1 b, C-Q2 a, C-Q3 b (i), C-Q4 a, C-Q5 b, readings 1-5 and Q6 to be bound in the same lane.
Progress (2026-11-04, integrator; RC-D-017 item 10): R-032 nearness is character distance in the stored page text between the link and the nearest supporting quote; ties to page order ("10a").
Type: build
Priority: required
Spec refs: R-030, R-031, R-032, R-033, R-034, R-035, R-036, N-004, SC-03
Decision refs: DEC-003

#### Objective
Links from incomplete pages enter a separate follow-up leg after pass 1 (DEC-003 b). They are fetched and sent back through pass 1, up to 3 hops and up to the per-institution URL cap (R-032 v001.4). Each URL is fetched once per institution per run, the provenance chain is stored, "cap reached" is recorded per institution, and back-fill fetches are tagged per R-036. RC-D-002 row 46: `discovery_path` (X18) is set on every source in all runs; X39 keeps only `fetch_failed` and link-not-followed states (r2#7); procurement is exempt (r2#54).

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| RS-016 scrape fetcher + `extract_links` (`g3o/scrape/html.py:36`, `pdf.py:53`) | `origin/main` | — | reuse |
| Link fan-out and Batch latency measurements; URL cap value | T-002 report; PI sets cap value | report done; cap value set by PI | build with cap as a config value; stop before merge until set |
| Page completeness flag | T-021 | merged | stop |
| Follow-up link candidates: the page's stored links (T-014) filtered by the quote step's selection (T-022) (RC-D-002 row 46; was "Follow-up links, T-022") | T-014, T-022 | merged | stop |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Follow-up leg modules, plus tests | `g3o/scrape/follow.py`†, `g3o/run/presweep/stage_follow.py`†, tests; branch `reclass/t025-links`† | T-029, T-030 | provenance fields: origin page, hop, fetch date, release id; per-institution "cap reached" record |

#### Execution resources
- Persona/role: engineer (lane eng-b)
- Tools/connectors: Python, pytest; existing fetcher and politeness settings
- Skills/protocols: none beyond this plan
- Working directory/environment: lane worktree `C:/Users/spaci/worktrees/G3O-eng-b/`†, feature branch from `origin/main` `375f1ff` (never the shared checkout `C:/Users/spaci/repos/G3O`)

#### Dependencies
- Requires: T-002, T-014, T-021, T-022
- Enables: T-029, T-030
- Can run with: T-023, T-051 (W5)
- Researcher gates: PI sets the per-institution URL cap value after T-002; push of the branch

#### Ownership and collision control
- Read scope: RS-016 scrape modules, T-021, T-022
- Write claim: new modules `g3o/scrape/follow.py`†, `g3o/run/presweep/stage_follow.py`† and their tests
- Shared surfaces: none; `stage_scrape.py` is not owned (DEC-003 b); orchestrator wiring is done by T-030

#### Procedure boundary
- Included: link following, URL dedup, hop counter, URL cap, provenance, back-fill tagging
- Excluded: discovery, site pick, triage (N-004); orchestrator wiring (T-030)
- Fixed decisions: DEC-003 b (separate leg after pass 1); 3 hops (R-032); any cited link eligible (R-033); per-institution cap (item 22 b)

#### Spec-change reporting
- Spec version: SPEC v001.4, the Stage 6 locked version once locked
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: robots or politeness rules block a large share of cited links
- Stop boundary: none
- Safe continuation: all
- Forbidden: editing `SPEC.md`, `RESOURCES.md`, `PLAN.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: loop, dedup and hop-limit tests (A-004)
- Self-check: cap-reached test: following stops at the cap and "cap reached" is recorded (SC-03)
- Independent review: T-031
- Acceptance tests: A-004, A-014
- Failure/rollback: feature flag off

#### Decision points
- DP-030: closed by RC-D-001 (B): in full runs the extractor calls in the follow-up legs use Message Batches; in test runs (T-041, T-072) they are sync. Original options: Batch queue vs synchronous, decided from T-002.
  - Default: Message Batches in full runs; sync in test runs (RC-D-001 B)
  - Recommendation: as default — ruled by the PI 2026-10-29 (RC-D-001 B)

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
Tests pass on branch `reclass/t025-links`†, cap value configured from the PI's setting, return report filed with the integrator.

#### Chunking trigger
Split back-fill tagging into its own chunk.

### T-026 — Rewrite v2.6 consolidation against jev Stage 6

Status: in-progress (built on the integration line; P12 per RC-D-038 140, Q162 b)
Progress (2026-11-25, integrator; RC-D-049): `consolidate_v27` applies the page-verdict roll-up rule and its refusals, including the reverse refusal (a page that meets the rule and arrives unmarked is refused).
Progress (2026-11-21, integrator; RC-D-044 Def5a, Def5b): a one-value combined list of a single-answer item is stored as that value, and distinct units are not collapsed (`g3o/validate/consolidate_v27.py`; tests 5e5c0de, fix 6d3f5ce); new Stage 6 hold `scale_unit_conflict` for `core.deployment_scale_unit`, with no recorded case yet (`g3o/run/presweep/stage_validate_v27.py`; tests 3f5b713, fix 942e7dd). On `reclass/o1120-candidate` 3c441e6 (local, not landed).
Progress (2026-11-17, integrator; RC-D-038 140, Q161 a, Q162 b): P12 (gate 3): Stage 6 is the only producer of the source row's `core.confidence` (SPEC section RC-D-025, R-026 bullet); a pre-filled value is refused per page; Stage 6 always computes it (a pre-filled reviewed-row value stops the stage, as built, 2112589); a within-page pair record (`core.activity_segment`) is left out of every source claim's records. Built: 99f1a79, 91ab11b, 2112589 (merge 130bf7d), d9ef3d6.
RC-D-025 A1: consumes T-015 source confidence; activity aggregation unchanged.
Type: build
Priority: critical-path
Spec refs: R-005, R-012, R-014, R-015, R-017, R-081, A-010
Decision refs: DEC-018

#### Objective
Stage 6 applies v2.6/v2.7 consolidation (explicit relations, no merge of unresolved relations, the `no` rule per SF-009 b) to the new page and activity records. It is rewritten against the jev Stage 6 (DEC-018 b), using `052fcb2` as reference only and its 30 `exval_cases` as tests.

RC-D-002 row 47: implements SPEC R-005 v001.6 (`background_only` in the `no` set, S2 b; a downgraded page counts as unresolved; `yes` from any pipeline and `no` from web pages only, with supported purchase records able to give `yes`, C5 a; `not_assessable` does not block `no`, C1 a; the chosen-answer probability bar); X30 with the shared relation list (R-017); X31 pooled with split (the T-020 routine); A06 per r2#21; A07 with 9 counts per pipeline; the r2#27 confidence; the unit-credit flag; X33; X34. Activities from non-confirmed pages are used for relations only (r2#51). The Stage 6 identical-name defect (RC-D-002 H Q2, `RC-D-002.md:105`; `g3o/validate/jev_validate.py:113` at `375f1ff` skips the same-activity question when names are identical) is the X30 case.

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| RS-011 `evidence_review` + rules | ref `archive/exval-v2.6` `052fcb2` | — | reference only |
| RS-011 30 `exval_cases` | `052fcb2` | — | adapt as tests |
| RS-014 Stage 6 jev | `origin/main` | — | stop |
| Stage 6 question set | T-011 | merged | stop |
| Enums | T-012 | merged | stop |
| Activity codes | T-023 | merged | stop |
| Support check and downgrade | T-024 | merged | stop |
| jev answer record | T-027 | merged | stop |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Rewritten Stage 6 consolidation, plus tests | `g3o/validate/jev_validate.py`, `g3o/run/presweep/stage_validate.py`, `g3o/common/evidence_review.py`†, tests; branch `reclass/t026-stage6`† | T-028 | institution verdict + dispositions; question-set version stamped |

#### Execution resources
- Persona/role: engineer (lane eng-a)
- Tools/connectors: Python, pytest, git (read `052fcb2`)
- Skills/protocols: none beyond this plan
- Working directory/environment: lane worktree `C:/Users/spaci/worktrees/G3O-eng-a/`†, feature branch from `origin/main` `375f1ff` (never the shared checkout `C:/Users/spaci/repos/G3O`)

#### Dependencies
- Requires: T-011, T-012, T-015, T-023, T-024, T-027
- Enables: T-028
- Can run with: none (W8)
- Researcher gates: push of the branch

#### Ownership and collision control
- Read scope: `052fcb2`, RS-014, T-011, T-012, T-023, T-024, T-027
- Write claim: the listed Stage 6 files and tests; retirement of the OpenAI Stage 6 path: the import hunk of `g3o/validate/stage_validate.py`, `g3o/validate/{client,qc,salvage}.py`, `tests/test_validate.py`, `tests/test_validate_salvage.py` (archived, PI A a), `scripts/verify_jev_validate_live.py`; install of the generated `g3o/validate/prompts/system_prompt.md` and `g3o/validate/prompts/output_contract.md` (RC-D-008)
- Shared surfaces: Stage 6 — sole owner T-026

#### Procedure boundary
- Included: consolidation rules on the v2.7 records
- Excluded: the retired OpenAI Stage 6 path; merging `052fcb2` code
- Fixed decisions: DEC-018 b (rewrite, reference only); R-005 `no` rule (SF-009 b)

#### Spec-change reporting
- Spec version: SPEC v001.4, the Stage 6 locked version once locked
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: a v2.6 rule depends on removed fields
- Stop boundary: that rule
- Safe continuation: the remaining rules
- Forbidden: editing `SPEC.md`, `RESOURCES.md`, `PLAN.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: the 30 `exval_cases`, adapted, pass
- Self-check: A-010 fixtures (complete context vs open signals) pass
- Independent review: T-031
- Acceptance tests: A-010
- Failure/rollback: branch

#### Decision points
none

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
Tests pass on branch `reclass/t026-stage6`†, return report filed with the integrator.

#### Chunking trigger
Split the `no` rule from the merge rules.

### T-027 — Build the shared jev answer record

Status: verified (local library; downstream acceptance retained)
Type: build
Priority: critical-path
Spec refs: R-026, A-013
Decision refs: DEC-004
Progress (2026-11-01, integrator): authorized startup B completed the narrow offline library on reclass/t027-record at 686882547d3390c05019256d6d120f4e6c1eb6b2. 245 focused regressions pass, including 72 T027 tests; independent review passes 260 signed-question cases and closes one P2 implementation defect. Full record JSON retains missingness cause and original/final code; explicit Q2a projection requires real original-code support and companion retention. Local acceptance: handoffs/T-027-local-verification.json. T031, consumer/runtime bindings, T050B and release gates remain.

#### Objective
One record type for every jev answer (probability distribution, confidence, model id, request id, question-set version, chunk id), used by T-021, T-023 and T-026. Under DEC-004 a it is written to per-institution JSON artifacts, with DB columns for confidence, model id and request id plus the full distribution in jsonb, via T-051/T-052. The API does not serve the distribution column (specified in T-050). RC-D-002 row 48: the record type covers every automated coder (P10a), stores the chosen-answer probability (r2#26), and links per-code coder details to the per-run version record (r2#57).

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| RS-012, RS-013 answer-record pattern (Stage 2/3) | `origin/main` | — | follow |
| Enums and local writer | T-012 | proposed verified (E4), exact local commit | stop |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Shared jev record module, plus tests | `g3o/common/jev_record.py`†, tests; branch `reclass/t027-record`† | T-021, T-023, T-026, T-028, T-050 | serialises to per-institution JSON artifacts; fields map to DB columns per DEC-004 a; fixes the RS-014 gap (first-chunk ids only) |

#### Execution resources
- Persona/role: engineer (lane eng-b)
- Tools/connectors: Python, pytest
- Skills/protocols: none beyond this plan
- Working directory/environment: create isolated C:/Users/spaci/worktrees/G3O-eng-b-t027 on reclass/t027-record from exact T-012 commit 6cbd55126bb1d1d6097156546133fcd464a356ee after fresh capacity/claim checks. Path is planned, not yet created. Governance and signed r11 are read from G3O-orch-20261101; do not use stale 375f1ff as this task base.

#### Dependencies
- Requires: T-012
- Enables: T-015, T-021, T-023, T-026, T-028, T-050
- Can run with: T-003, T-011, T-022 (W3)
- Researcher gates: RC-D-010 policy approved; any new policy to PI; push of the branch

#### Ownership and collision control
- Read scope: RS-012, RS-013, T-012
- Write claim: new module `g3o/common/jev_record.py`† and its tests
- Shared surfaces: none

#### Procedure boundary
- Included: record and serialisation
- Excluded: DB columns and migration (T-051); API exposure (T-050)
- Fixed decisions: DEC-004 a

#### Spec-change reporting
- Spec version: SPEC v001.14 plus preserved baseline/deltas
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: jev returns no distribution for a question type
- Stop boundary: any probability/downgrade behavior beyond approved RC-D-010
- Safe continuation: implement approved record and missing-probability cause/downgrade interface within the existing card; no invented provenance or publication policy
- Forbidden: editing `SPEC.md`, `RESOURCES.md`, `PLAN.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: round-trip tests (record → JSON → record) for every field, including chunk id
- Independent review: T-031
- Acceptance tests: A-013
- Failure/rollback: branch

#### Decision points
none

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
Tests pass on branch `reclass/t027-record`†, return report filed with the integrator.

#### Chunking trigger
none

### T-028 — Update the Stage 7 writer for v2.7 rows

RC-D-025 P6/P7/B5 b/P8/P9: write claim widened to `g3o/common/storage.py` (quote check via T-024 `match_quote`) and the mechanical-final hunk of `g3o/common/jev_record.py`; new `g3o/persist/stage6_adapters.py` (local 609dedd); quote-match provenance in internal `6_support_provenance.json`, D-007 contract unchanged; empty second-reason/rule-name stored as `not_asked`; the legacy `confirms_absence`-only check on `no` institutions is a T-012 implementation defect.
RC-D-011 execution update (2026-11-02): Renewed local T-012/T-050B email conformance is available; integrated upstream outputs, full companion/support composition and T-050B external acceptance remain required. No task launch.

Status: pending
Type: build
Priority: critical-path
Spec refs: R-015, R-043, R-050, R-051
Decision refs: DEC-005, DEC-016
Progress (2026-11-21, integrator; RC-D-044 Def2 R8-a, C265 A, Def3 D3-A, Q9 a): a `downgraded_no_quote` original is stored with no supporting text and no segment, the failed quote kept only in the provenance companion as `rejected_quote` (e228add); storage accepts the mechanical FINAL node of a classifier or quote_step downgrade, the failed quote staying in the `source_snippet` ORIGINAL node (Q1 a; test 7052228, fix 47bf867); the stored `core.activity_segment` pair node names the other observation of the pair (`passage.linked_observation_id`; tests 45e7188, e2e879b; fix 5ab6c64; fixture 2db147c; D-007 section 3); `support_id()` adds `date_target` to the key only when the record has one (28b32c2). Stored ids of pair nodes, their downgrade FINAL nodes and `downgraded_no_quote` supports change. On `reclass/o1120-candidate` 3c441e6 (local, not landed). Status unchanged.
Progress (2026-11-01, integrator; P1a): local Q2a subset may be accepted before Colin. Remaining T-028 retains T-050B/Colin acceptance, integrated upstream outputs and explicit writer/integrity claim handoff from T-012. No simultaneous ownership.

#### Objective
The CSV writer emits the page verdict, CX fields, full-length supporting text, jev summary fields and an explicit `contract_version` column on every row (DEC-005 a), with the column list as specified in T-050. RC-D-002 row 49: columns for every published item (R-057); codebook release label + setup pointer + `evidence_channel` in place of `contract_version` (r2#32); legacy-column fill (r2#46); `text_source` and the v2.5-rule label (R-059); support status; 9-value counts; e-mail domain + count and unmasked quotes (R-058); A06 / A07; the full quote text stays in CSV (DEC-016 c, r2#17).

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| RS-018 writer | `origin/main` | — | stop |
| Enums and row schema | T-012 | merged | stop |
| Support check | T-024 | merged | stop |
| Stage 6 output | T-026 | merged | stop |
| jev answer record | T-027 | merged | stop |
| D-007 column list | T-050 | accepted by Colin (A-019) | stop |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Updated writer, plus tests | `g3o/persist/writer.py`, tests; branch `reclass/t028-writer`† | T-030, T-052, T-090 | column list matches T-050; codebook release label + setup pointer + `evidence_channel` on every row (RC-D-002 row 49; was `contract_version`); supporting text not truncated in CSV (DEC-016 c) |

#### Execution resources
- Persona/role: engineer (lane eng-a)
- Tools/connectors: Python, pytest
- Skills/protocols: none beyond this plan
- Working directory/environment: lane worktree `C:/Users/spaci/worktrees/G3O-eng-a/`†, feature branch from `origin/main` `375f1ff` (never the shared checkout `C:/Users/spaci/repos/G3O`)

#### Dependencies
- Requires: T-012, T-015, T-024, T-026, T-027, T-050 (remaining milestone B)
- Enables: T-030, T-052, T-090
- Can run with: none (W9)
- Researcher gates: push of the branch

#### Ownership and collision control
- Read scope: RS-018, T-012, T-024, T-026, T-027, T-050
- Write claim: `g3o/persist/writer.py` and its tests; `g3o/persist/integrity.py`, `tests/test_integrity.py` (RC-D-008)
- Shared surfaces: CSV layout, agreed with T-050; integration by T-030

#### Procedure boundary
- Included: writer
- Excluded: DB ingest (T-052)
- Fixed decisions: DEC-005 a; DEC-016 c (full text in data, cap on the website only)

#### Spec-change reporting
- Spec version: SPEC v001.4, the Stage 6 locked version once locked
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: a field has no CSV home
- Stop boundary: none
- Safe continuation: all
- Forbidden: editing `SPEC.md`, `RESOURCES.md`, `PLAN.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: golden CSV for 3 fixture institutions
- Self-check: every row carries `contract_version` (R-050 rejection condition)
- Independent review: T-031
- Acceptance tests: A-007 (via T-095), A-017 (via T-090)
- Failure/rollback: branch

#### Decision points
none

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
Tests pass on branch `reclass/t028-writer`†, return report filed with the integrator.

#### Chunking trigger
none

### T-030 — Integrate the v2.7 new-run path (code integrator task)

RC-D-025: runtime consumes r14 instruments once signed; permanent_pilot override (B2 a) and source confidence (A1) carried to final CSVs.
RC-D-024 recovery update (2026-11-07; supersedes conflicting older progress notes): Required new integration: populate PageInput.email_links from rendered page; consume separate pair_questions and linked_activity-qualified support keys; after support re-gating, ask newly eligible questions and obtain/check their support before finalization. Pending values and descendants must never be published as final negatives. The local B/D libraries only expose this obligation; extra-round runtime execution is not implemented. Cost estimate/owner-run paid command and remaining T031/runtime gates remain.

Preparation update (2026-11-02): source-only r11/LABELS assembly is available at 2812ca22253adfa1f70f81d08f377fa15a8619f9; this closes the r8-source preparation gap only. Actual upstream stage assembly, executed configuration and immutable instrument binding remain gated. Separate T-020 branch is not part of this source candidate. T-035 final pins/six exceptions and T-031 integrated-candidate requirement remain unchanged.

Status: in-progress (code on the integration line; T-041 needs it green, RC-D-040)
Progress (2026-12-11, integrator; RC-D-053): per-page extractor and X35 retry transient Anthropic errors (429, 5xx, connection) in the journal seam, 6 attempts, each failed attempt journaled before the retry (`extract_transient`, `x35_transient`, unpriced); retries spent → `transient_api_hold`, asked again on the next run; 25 in a row (counting only institutions that attempted an Anthropic call, s72) stop the pass; extractor requests over 900,000 characters are not sent → `oversize_page` (also on a provider 400 "prompt is too long" or "exceed context limit", s64, s75); `request_chars` on transient lines and a worst-case unbilled bound in the cost block, 3 attempts for timeouts over 600,000 characters (s73); Stage 6, 408 and 409 unchanged; limit and retry policy in `extractor_configuration`; traceback at cli.py:192; no second pre-pass pool; pre-pass memo persisted, with a log line when disabled (s74); PR #207 (`fbcebe1`, `585e397`, `5427a70`, `abef4d4`; merge `27795eb`, 2026-12-09), deployed on g3o-run-01 2026-12-11T00:09:43Z; failing tests first.
Progress (2026-11-25, integrator; RC-D-048, RC-D-049): the runtime binds r18 and the pins of the v001.34 record; the package hash, instrument id and every journal key move at the landing; the runtime file's `approval_reference` is the text the PI confirmed on 2026-11-25 (chat "runtime ok"; lock record `runtime_file`); the supported-observation rule is "type or action" (RC-D-048; stated in the codebook, applied in `stage_perpage_v27.py`); the roll-up is applied at the end of the per-page producer (RC-D-049).
Progress (2026-11-25, integrator; RC-D-048): from RC-D-048 the X35 bar is 0.6 when the checked item is the page verdict or `action_type`, 0.8 otherwise; the line below stands for every other item.
Progress (2026-11-25, integrator; RC-D-051 wording 2, choice e): URL triage asks the any-AI question (N-004 amended); threshold 0.5 and criteria unchanged; `stage_classify` writes the version constant `g3o.classify.url_triage.jev.v2` into `3_triage.json` (commit 6b40ca0). The fixture row builder passes optional `institution_type` and `disambiguation` keys through (commit c9c5012).
Progress (2026-11-21, integrator; RC-D-045): the runtime binds codebook r17 (`71f3576e…8b0d4`) and the pins of the v001.32 lock record once the r17 code line lands; the package hash, the instrument id and every journal key move and are recorded at landing; the runtime file's `approval_reference` names RC-D-044 and RC-D-045. Landing is owner-run.
Progress (2026-11-21, integrator; RC-D-044 C189, Q4 a, Q5 a, Q13 b, Q14 a): an institution whose every attempted page failed, with no unread follow row, is held as pending (`no_page_coded`; tests bdbc1f5, c85481d; fix e0c6dd4); after a failed halved retry it is not held and is reported PROCESSING_FAILED (SPEC section RC-D-035, 52 a exception; test 331ada1, fix 762b800), and that failure stays on the report after a later recode (known limit); new run-summary key `n_perpage_failed` (test 93aa619, 91a183f); ruling E2 a recorded (SPEC section RC-D-044). On `reclass/o1120-candidate` 3c441e6 (local, not landed). Evidence before landing: targeted tests and GitHub required checks, plus one full-suite run on the final combined head (candidate plus r17) on cloud compute, as a PI line with its cost stated first. Landing is owner-run.
Progress (2026-11-17, integrator; RC-D-034): 14 and Q150 a: an injected `independence_groups` mapping wins over the producer for now (D1 a); only tests may inject it, through an injected per-page builder or upstream; every production entry (`v27_entry.py`, the default per-page builder) produces the groups in Stage 6; when T-030 removes the injected path, the producer is mandatory everywhere. ON-1 a: on a v2.7 run `budget_usd` stays enforced on Stages 1-4; only the v2.7-stage budget figures are refused until v2.7 stage pricing exists (narrows QA4 M1; see RC-D-036 60 a). B1 a: in the Stage 6 executor `MissingUpstreamError` stops the stage, as RC-D-033 C2 a does per page; the per-institution `ENVELOPE_FAILED` hold of `build_envelope` stays. D1 a: the injected per-page seam stays until the A-section producers exist; T-030 then builds `PageInput` from the stored scrape artifact, with fields copied verbatim from `RenderedPage` and the master row, and `page_id = url_hash(url)`.
Progress (2026-11-17, integrator; RC-D-035): 36 a: a v2.7 run is refused at entry (`_require_v27_dispatch`) while the `followed` / source-row producers are missing, before Stage 1-4 spend. 40 a: the pre-coding completeness check (`require_complete`) runs on the output of whichever per-page builder is used, injected or default, before any paid call. 48 a: the v2.7 reading of `g3o/report/outcomes.py` (SPEC section RC-D-035) is fixed before any v2.7 report is used. Error, hold, archive and `custom_id` behaviour 28 a-33 a, 38 a, 43 a, 44 a, 46 a, 47.1, 47.2 a, 49 a: as built, recorded in `deltas/RC-D-035.md`.
Progress (2026-11-17, integrator; RC-D-036): v2.7 pricing in `cost_monitor.py`: the extractor is priced from each journaled response's own usage, with the long-prompt tier per request (58 a); batched responses at Message Batches rates (57 a), live calls at standard rates (130 a, RC-D-038); a failed batch result with no tokens at $0 (67 a; premise that such requests are not billed unverified). X35 is bound to `claude-haiku-5-5` (139 a) and priced at its standard rates per journaled response, batch rates if ever batched (59 b closed; Q158 a). v2.7 stages stay outside the run budget until every part is priced (60 a), and the v2.7 stage-budget refusal stays until a within-stage v2.7 budget check is designed and built (Q164 a); ruling 1 a (RC-D-034 ON-1 a) unchanged. Followed-page fetch spend is outside the budget (80 a).
Progress (2026-11-17, integrator; RC-D-037): hold, release, re-ask and journal mechanics as built and recorded in `deltas/RC-D-037.md`: 97 b (a page-data refusal holds the institution; the entry gate covers wiring gaps only), 98 b and 105 b (a rebuilt request missing from the journal holds the institution), 103 b (a 97 b hold is not released by `pi_release.json`), 104 b, 113 b, 114 b, 120 c, 122 b (one live re-ask per released key, spent by a marker written before the call), 106 a, 111 a, 117 a, 118 b, 123 a, 124 a, 125 a, 126 a. 127 a: the cost of a released 121 b re-ask is the re-ask plus its X35 calls and possibly jev and extractor extra rounds, all journaled; it is not "one extra jev page-support call".
Progress (2026-11-17, integrator; RC-D-038): X35 runs on `claude-haiku-5-5` behind the pinned `x35_model` field (139 a); its structured output is `{answer, probability}`, the 0.8 bar applies to the stated number, one call per (code, quote) (Q159 a, 27023d2); its instruction wording (effort medium, max 4,000 tokens) is approved and pinned as `X35_INSTRUCTION_APPROVED_SHA256` 6f048d6018bba9cb8ebc9027a45ece29a80b8b9de5ae19173d3f67580900861c (Q160, 765a8e2), carried into the lock; a responseless X35 exception is not journaled (Q163 c, e7bbdc2); a non-answer is an answer with no probability, stored `unknown` (Q169 b, Q181 a). Real new-run path: `v27_entry.py` builds the real v2.7 providers from config and a production entry starts a v2.7 run, with a mocked e2e from the entry through Stages 1-4 (132 a, 8ce85c2); the extractor client has `max_retries=0` (135 a); the Anthropic key stays out of `telemetry()` and the run manifest (136 b). The mocked end-to-end harness is built (129 b, ff42f82); its Cloud Build run waited for codebook r16 (signed 2026-11-17); the lingua timing test rides the next Cloud Build (133 b). Known limits: a sent call that dies without a response is unjournaled and unpriced (131.1 b); a torn last journal line drops at most one call from every report (131.2 a).
Progress (2026-11-17, integrator; RC-D-039, Q166 a): under codebook r16, Stage 6 merges `developer` as an RC-D-030 X1 R3 single-text item, as `contracting_party`, and sets `developer_basis` = `stated` when the merged developer is real, else the developer's missing token (Q165 a); both leave the R1 explicit-input set. Built: 59ab80e, review fix 0f05cc3, c0eb3ff (merge a9ad5aa).
Progress (2026-11-08, integrator; RC-D-023): T-030 calls the extractor per page before each follow round (C-1 a), calls the T-021 re-combine and re-gate after the support check (B-Q2 b), sets `release_id` for followed pages, and maps unfollowed links and `discovery_path` tokens to rows with T-028 (C-Q7).
Progress (2026-11-05, integrator; RC-D-021): item (1) wheel packaging merged (PR #184). D-1 a: T-030 sets `not_assessable` from the readability check and writes the reason as `support_status = set_by_rule`, `support_rule_name = readability_failure:<reason>`; D-2 a: such pages get `page_review_state = reviewed`. The extractor is called once per run, after T-025. Follow-up URL cap already ruled at 10 (RC-D-014). Write claim widened to `g3o/common/credentials.py` (Anthropic key slot) and `g3o/common/cost_monitor.py` (partial cost of an interrupted v2.7 run). `claude-haiku-5-5` price row: fix branch `orch1107/h-price`. The wording packet is ruled (RC-D-014 S3 b gate met).
Progress (2026-11-05, integrator; RC-D-019): items carried here: (1) wheel packaging — the v2.7 path reads `codebook/codebook.yaml` and `g3o/codebook/generated/*.md`, neither ships in the wheel (lane D, D3 accepted); (2) record the R-015 readability failure reason when writing `not_assessable` (`g3o/scrape/readability.readability_failure`; with T-035).
Type: integrate
Priority: critical-path
Spec refs: D-002, R-050, C-007
Decision refs: DEC-013, DEC-020, DEC-021

#### Objective
Integrate the new-run path only: wire the new stages (T-021 to T-028, T-032) into the orchestrator, config and telemetry, merge those card branches into `reclass/v2.7`†, and get a mocked e2e green on the new-run entry point. Pins are not regenerated here; T-035 regenerates them once after the back-fill and transfer paths are merged (DEC-021).

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| Card branches T-021, T-022, T-023, T-024, T-025, T-026, T-027, T-028, T-032 | feature branches | merge-ready | stop |
| G3O base | `origin/main` `375f1ff` (#135 changed `orchestrator.py` and `tests/test_presweep.py`) | rebased | stop on conflict; report |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Integrated v2.7 pipeline | `g3o/run/presweep/{orchestrator,config}.py`, `g3o/run/telemetry.py`, `tests/test_e2e_presweep_smoke.py`; branch `reclass/v2.7`† | T-029 | new-run e2e green; pins untouched (regenerated in T-035) |

#### Execution resources
- Persona/role: engineer (lane eng-b, owner of `reclass/v2.7`†)
- Tools/connectors: git, Python, pytest
- Skills/protocols: none beyond this plan
- Working directory/environment: lane worktree `C:/Users/spaci/worktrees/G3O-eng-b/`†, branch `reclass/v2.7`† (never the shared checkout `C:/Users/spaci/repos/G3O`)

#### Dependencies
- Requires: T-021, T-025, T-028, T-032
- Note: the other integrated branches reach this card transitively through T-028 and T-032.
- Enables: T-029, T-041, T-044
- Can run with: T-052, T-090 (W10)
- Researcher gates: push of the integration branch

#### Ownership and collision control
- Read scope: all card branches
- Write claim: actual configuration-to-instrument binding in g3o/run/presweep/planning.py and run-manifest fields with tests (P1a); the listed orchestrator, config, telemetry and e2e files; `g3o/common/credentials.py` and `g3o/common/cost_monitor.py` hunks (RC-D-021); merges of the new-run card branches into `reclass/v2.7`†; `g3o/run/presweep/v27_entry.py` (new) and `config.v27_runtime` in `g3o/run/presweep/config.py` (RC-D-038 132 a); the CLI flag stays in T-035's `cli.py` hunk
- Shared surfaces: orchestrator and the `reclass/v2.7`† branch — owner eng-b (T-030, then T-035); pins and `cli.py` hunks are T-035's

#### Procedure boundary
- Included: wiring, merging the new-run branches, new-run e2e test
- Excluded: stage logic changes (sent back to the owning card); back-fill and transfer merges, `cli.py` hunks and pin regeneration (T-035)
- Fixed decisions: DEC-020 (branch topology); DEC-021 (pins regenerated once, in T-035); DEC-013 a

#### Spec-change reporting
- Spec version: SPEC v001.4, the Stage 6 locked version once locked
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: stage order conflicts with R-040 ("after jev")
- Stop boundary: the e2e test
- Safe continuation: T-090
- Forbidden: editing `SPEC.md`, `RESOURCES.md`, `PLAN.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: full test suite green on `reclass/v2.7`†
- Self-check: mocked e2e passes through the new-run entry point
- Independent review: T-031
- Failure/rollback: revert merge commits

#### Decision points
none

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
Actual run configuration binds the validated immutable instrument record before any 2.7 row; fixture-only records are insufficient.

Suite green on `reclass/v2.7`† with the new-run e2e passing, return report filed with the integrator.

#### Chunking trigger
none

### T-029 — Build the back-fill entry point

Status: pending
RC-D-005: size the back-fill on every stored page (R-076 as amended) and the amended R-074 (re-scrape under 200 characters of stored text): about 40.2k re-scrapes, before followed links (T-001 counts).
Type: build
Priority: critical-path
Spec refs: R-035, R-036, R-056, R-070, R-071, R-072, R-073, R-074, R-075, R-076, A-005, A-015
Decision refs: DEC-002

#### Objective
A first-class `backfill` command (DEC-002 a) that runs the v2.7 stages for a fixed institution list from stored pages. It covers all pages of the latest run for documented and unclear institutions alike (R-076 v001.4, item 20 a), re-scrapes pages without usable text, follows links, does no re-triage, and gives each institution an end state (R-075). Every back-fill write carries a fresh release id and never reuses an original run_id (PF-004). Rows load hidden until release (R-056). RC-D-002 N32: back-fill rows carry `text_source` (stored vs live re-fetch, R-059); chrome text and links exist only for pages fetched live again (T-014), and the setup record says which.

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| RS-017 runner and resume | `origin/main` | — | reuse |
| Integrated pipeline | T-030, `reclass/v2.7`† | green | stop |
| Link following | T-025 | merged | stop |
| Stored-text counts (documented + unclear) | T-001 | done | proceed, report |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Back-fill package and CLI subcommand | `g3o/run/backfill/`†; the `backfill` subcommand hunk for `g3o/cli.py` handed to T-035 as a patch, not written to `cli.py`; branch `reclass/t029-backfill`† | T-034, T-035 | named failure states enumerated; fresh release id; no run_id reuse; rows marked hidden until release |

#### Execution resources
- Persona/role: engineer (lane eng-a)
- Tools/connectors: Python, pytest
- Skills/protocols: none beyond this plan
- Working directory/environment: lane worktree `C:/Users/spaci/worktrees/G3O-eng-a/`†, feature branch from `reclass/v2.7`† (never the shared checkout `C:/Users/spaci/repos/G3O`)

#### Dependencies
- Requires: T-001, T-025, T-030
- Enables: T-034, T-035
- Can run with: T-053 (W11)
- Researcher gates: push of the branch

#### Ownership and collision control
- Read scope: RS-017, `reclass/v2.7`†, T-001 counts
- Write claim: new package `g3o/run/backfill/`† and its tests
- Shared surfaces: `cli.py` — T-029 hands its subcommand hunk to T-035 (eng-b), the sole writer of `cli.py` hunks

#### Procedure boundary
- Included: entry point, stored-page loading, re-scrape path, end-state accounting
- Excluded: Stages 1-3 (N-004); `none` institutions (N-001), except T-034's transfer owners; the WS10 transfer path (T-034)
- Fixed decisions: DEC-002 a; R-076 v001.4 (all pages for both groups); R-073 (no overwrite)

#### Spec-change reporting
- Spec version: SPEC v001.4, the Stage 6 locked version once locked
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: stored text is missing far above the T-001 counts
- Stop boundary: none
- Safe continuation: all
- Forbidden: editing `SPEC.md`, `RESOURCES.md`, `PLAN.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: mocked back-fill of 5 institutions, including a no-text page and a raw-PDF page
- Self-check: a test that the entry point refuses to write under an existing run_id, and that rows carry the hidden flag
- Independent review: T-031
- Acceptance tests: A-005, A-015 (at release)
- Failure/rollback: branch

#### Decision points
none

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
Tests pass on branch `reclass/t029-backfill`†, return report filed with the integrator.

#### Chunking trigger
Split the re-scrape path into its own chunk.

### T-034 — Build the WS10 transfer path

Status: pending
Type: build
Priority: critical-path
Spec refs: R-077, R-071, N-001, C-005, A-022
Decision refs: —

#### Objective
The back-fill codes the 114 WS10 transfer activities (`activity-review-prepared.csv`, RQ-003) under their 45 verified owners, including owners currently published as `none` (item 23 ii, R-077, the N-001 exception). It produces correction-layer records with WS10 dispositions (A-022), and never invents search records or adds to denominators (C-005).

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| 114-transfer list, 45 owners | RS-026 `activity-review-prepared.csv` (RQ-003 confirmed authoritative) | as listed | stop |
| Back-fill entry point | T-029 | merged | stop |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Transfer module, plus tests | `g3o/run/backfill/transfers.py`†, tests; branch `reclass/t034-ws10`†; any `cli.py` hunk handed to T-035 as a patch | T-035 | each transfer coded under its verified owner with its WS10 disposition; linked to the original source observation; no search record, draw membership or pipeline stamp invented |

#### Execution resources
- Persona/role: engineer (lane eng-a)
- Tools/connectors: Python, pytest
- Skills/protocols: none beyond this plan
- Working directory/environment: lane worktree `C:/Users/spaci/worktrees/G3O-eng-a/`†, feature branch from `reclass/v2.7`† (never the shared checkout `C:/Users/spaci/repos/G3O`)

#### Dependencies
- Requires: T-029
- Enables: T-035
- Can run with: none (W12)
- Researcher gates: push of the branch

#### Ownership and collision control
- Read scope: RS-026 list, T-029 package
- Write claim: `g3o/run/backfill/transfers.py`† and its tests
- Shared surfaces: `cli.py` — any hunk handed to T-035 (eng-b), the sole writer of `cli.py` hunks

#### Procedure boundary
- Included: the transfer path inside the back-fill
- Excluded: the incomplete WS10 combined review (R-077: release does not wait for it); attribution transfers beyond the 114 (N-005)
- Fixed decisions: item 23 ii (owners currently `none` included); R-077; C-005

#### Spec-change reporting
- Spec version: SPEC v001.4, the Stage 6 locked version once locked
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: a listed transfer's source page or owner cannot be resolved from the list and stored pages
- Stop boundary: that transfer
- Safe continuation: the remaining transfers
- Forbidden: editing `SPEC.md`, `RESOURCES.md`, `PLAN.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: mocked run of 5 transfers, including one owner currently published as `none`
- Self-check: sweep and denominator counts are unchanged by the transfer path (C-005)
- Independent review: T-031
- Acceptance tests: A-022 (at release)
- Failure/rollback: branch

#### Decision points
none

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
Tests pass on branch `reclass/t034-ws10`†, return report filed with the integrator.

#### Chunking trigger
none

### T-035 — Integrate the back-fill and transfer paths

Status: pending
Progress (2026-11-05, integrator; RC-D-021): with T-030, sets the readability verdict and reason (D-1 a, D-2 a) on the pages stored before T-065 (about 287) during back-fill.
Progress (2026-11-05, integrator; RC-D-019): records the R-015 readability failure reason (storage name and home) with T-030; see T-030 note.
Type: integrate
Priority: critical-path
Spec refs: D-002, D-003, R-050, R-077, C-005, C-007
Decision refs: DEC-002, DEC-013, DEC-020, DEC-021
Progress (2026-11-01, integrator; RC-D-007/009): At final integration regenerate the approved pins once and retire the temporary contract-version, telemetry-version and raw extract/validate request-schema strict expected failures. Keep remaining request/prompt/generation/serialization golden checks active throughout. Runtime instrument binding for CLI/backfill/transfer is approved by P1a and belongs here.

#### Objective
Merge the T-029 back-fill and T-034 transfer branches into `reclass/v2.7`†, apply their `cli.py` hunks as the sole writer of `cli.py`, get a mocked e2e green through the new-run, back-fill and transfer entry points (PF-018), and regenerate `contract_version_pin.json` and `reproducibility.json` once (DEC-021, moved here from T-030).

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| New-run integration | `reclass/v2.7`† (T-030) | green | stop |
| Back-fill branch + `cli.py` subcommand hunk | T-029, `reclass/t029-backfill`† | merge-ready | stop |
| Transfer branch + any `cli.py` hunk | T-034, `reclass/t034-ws10`† | merge-ready | stop |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Fully integrated v2.7 pipeline | `g3o/cli.py`, `tests/goldens/{contract_version_pin,reproducibility}.json`, `tests/test_e2e_presweep_smoke.py` (back-fill and transfer cases); branch `reclass/v2.7`† | T-031, T-041 | e2e green on new-run, back-fill and transfer entry points; pins regenerated once and match extract v2.7 + validate v1.5 (DEC-013 a) |

#### Execution resources
- Persona/role: engineer (lane eng-b, owner of `reclass/v2.7`†)
- Tools/connectors: git, Python, pytest
- Skills/protocols: none beyond this plan
- Working directory/environment: lane worktree `C:/Users/spaci/worktrees/G3O-eng-b/`†, branch `reclass/v2.7`† (never the shared checkout `C:/Users/spaci/repos/G3O`)

#### Dependencies
- Requires: T-029, T-034
- Enables: T-031, T-043
- Can run with: none (W13)
- Researcher gates: push of the integration branch

#### Ownership and collision control
- Read scope: T-029 and T-034 branches, `reclass/v2.7`†
- Write claim: `g3o/cli.py` hunks, the two pin files, e2e test additions; merges of T-029 and T-034 into `reclass/v2.7`†; `g3o/common/contract_pin.py`, `tests/fixtures/run_contract/{FIELDS.md,manifest.json}`, the contract H1 template line of the T-013 generator (version token for `parse_version()`) (RC-D-008)
- Shared surfaces: `cli.py` and pins — sole owner T-035 (eng-b)

#### Procedure boundary
- Included: merging the back-fill and transfer branches, `cli.py` hunks, back-fill and transfer e2e cases, the single pin regeneration
- Excluded: stage, back-fill or transfer logic changes (sent back to T-029 / T-034)
- Fixed decisions: DEC-002 a; DEC-020; DEC-021 (pins regenerated once, here); DEC-013 a; C-005 (transfers invent no search records)

#### Spec-change reporting
- Spec version: SPEC v001.4, the Stage 6 locked version once locked
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: the back-fill or transfer path cannot run without changing a new-run stage contract, or the pins cannot match the v2.7 / v1.5 labels
- Stop boundary: the pin regeneration and the T-031 handoff
- Safe continuation: e2e cases that do not touch the conflict
- Forbidden: editing `SPEC.md`, `RESOURCES.md`, `PLAN.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: full test suite green on `reclass/v2.7`†
- Self-check: mocked e2e passes through the new-run, back-fill and transfer entry points (PF-018)
- Self-check: pin test matches extract v2.7 + validate v1.5; pins regenerated exactly once (one commit)
- Self-check: the transfer e2e leaves sweep and denominator counts unchanged (C-005)
- Independent review: T-031
- Failure/rollback: revert merge commits

#### Decision points
none

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
CLI/backfill/transfer routes bind actual instrument configuration without synthetic setup pointers or reused original correction run IDs.

Suite green on `reclass/v2.7`† with all three entry-point e2e cases passing, pins regenerated once, return report filed with the integrator.

#### Chunking trigger
none

### T-031 — Independent code and contract review

Status: pending
Progress (2026-11-17, integrator; RC-D-038 138 a, Q210 b): not blocking for T-071; runs post-hoc on the integrated line, before the back-fill smoke T-072.
Type: verify
Priority: required
Spec refs: R-001, R-007, R-025, R-056, R-073, R-087, C-001, C-005, C-006, C-007, C-008, N-004, N-005
Decision refs: DEC-010

#### Objective
A reviewer not involved in T-010 to T-035 checks the fully integrated branch from T-035 (new-run, back-fill and WS10 transfer paths, regenerated pins) against the SPEC and the contract.

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| Fully integrated pipeline (new-run, back-fill, transfer paths; regenerated pins) | `reclass/v2.7`† (T-035) | green | stop |
| Contract v2.7 with the §4.3 amendment (R-087) | T-010 | signed | stop |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Review report | `C:/Users/spaci/repos/G3O/planning/reviews/Code-Review-T031.md`† | integrator, PI | findings ranked; each with file:line |

#### Execution resources
- Persona/role: independent reviewer, fresh session (lane berivox: Harsh `babulpatel1309`, Geet `geet000`; RC-D-001 D)
- Tools/connectors: Read, Grep, git (read-only), pytest
- Skills/protocols: `planning-adversarial-review-protocol.md`; `/code-review` skill
- Working directory/environment: its own read-only worktree `C:/Users/spaci/worktrees/G3O-reviewer/`†, branch `reclass/v2.7`† at the T-035 head (never the shared checkout `C:/Users/spaci/repos/G3O`)

#### Dependencies
- Requires: T-035
- Enables: T-072 (Q210 b; post-hoc for T-071, RC-D-038 138 a)
- Can run with: T-041 (W14)
- Researcher gates: none

#### Ownership and collision control
- Read scope: all
- Write claim: the review file only
- Shared surfaces: none

#### Procedure boundary
- Included: review
- Excluded: fixes (sent back to the owning cards)
- Fixed decisions: all PI rulings in `Stage5-Rulings.md`

#### Spec-change reporting
- Spec version: SPEC v001.4, the Stage 6 locked version once locked
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: a spec conflict is found
- Stop boundary: none
- Safe continuation: all
- Forbidden: editing `SPEC.md`, `RESOURCES.md`, `PLAN.md` or `CHANGELOG.md` directly

#### Verification and review
- Check: no nano-decided code fields (C-001); only character spans from nano reach jev pass 2 (DEC-010 a)
- Check: CX wording byte-diff against the re-signed CX version, CX-01.3† (R-025 v001.6; RC-D-002 row 39; was: against the frozen CX-01.2 text)
- Check (RC-D-002 N30): the codebook generators and CI (T-013): generated files match the codebook, generators assemble signed text verbatim, and the A-001 linkage holds
- Check (RC-D-002 N30): the quote step's named selections stay within the C-001 v001.6 list, each with a quote and a support check
- Check: pin test (C-007) on the pins regenerated in T-035
- Check: the procurement §4.3 amendment is present in contract v2.7 under the same version bumps, extract v2.7 + validate v1.5 (R-087)
- Check: no `pilot_v1` input and no `inputs/` writes (C-006, C-008)
- Check: the Stage 1-3 diff is empty except link intake (N-004)
- Check: no write under an original run_id; the hidden-until-release flag is set on v2.7 rows (R-056, R-073)
- Check: the transfer path invents no search records and adds nothing to denominators (C-005)

#### Decision points
none

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
Review filed; all critical findings closed by the owning cards.

#### Chunking trigger
Split pipeline review from contract review.

### T-040 — Build the v2.7 fixture set

RC-D-024 recovery update (2026-11-07; supersedes conflicting older progress notes): 13 recovery cases added:3readability,3known-limit match,2re-gating,1contact-email,4follow cases. Existing labels retain r11; new labels carry r13; known-limit expected behavior counts as pass. A02116 explicitly tests newly-opened gate and extra round. Integrated T041 and fixture payload verification remain open.

RC-D-014 (2026-11-04; rulings by Simone, approved): P4 a ("skip") + follow-up ("replace with agent + jev"): the PI does not label real-page fixtures. An agent labels expected values and jev scores them. P3 b: at least 3 fixtures per A-ID plus one per page-verdict value (DP-031).

Status: complete for the narrowed T-041 scope (RC-D-040, Q191 a: the 94 fixtures of `synthetic.json` and `real.json`, 160 label rows, approved as they stand); `transfers.json` (3 fixtures, 12 label rows) goes with T-043, its approval open
Progress (2026-11-21, integrator; RC-D-045): the A-012 boundary fixtures and their expected values were written under the generative-only construct; they are reviewed against SPEC R-016 and A-012 as amended (a specific AI strategy; a bare mention of AI; a tool called AI with no generative sign; the A01 basis `no_generative_signal`) before the next fixture run. Status unchanged.
Progress (2026-11-25, integrator; RC-D-047): the review named at RC-D-045 is done (`fixture-review/FIXTURE-EXPECTATIONS-r17.md`). PI rulings 2026-11-22 (chat "a -- go ahead with the 13 values", "all as rec", "all as rec", "as rec, approved"): 7 expected values relabelled with label history, 1 page reworded, 13 new synthetic fixtures (v27-syn-A012-08 to -20), 2 new expectations. The set is 79 synthetic (45 pipeline, 34 injected) and 28 real, 194 label rows, on `reclass/o1122-fixtures-r17` at d050c55, merged into the landing branch of RC-D-048 to RC-D-050 (not landed). This approval replaces Q191 a for the run of T-044. Relabelled real pages carry no new jev score (ruling 6 F), which departs from RC-D-014 P4 for those values by PI ruling. `transfers.json` is unchanged.
Type: build
Priority: required
Spec refs: A-003, A-004, A-010, A-011, A-012, A-020, A-021, A-022, R-084, C-006
Decision refs: DEC-006

#### Objective
Labelled fixtures under DEC-006 c:
- synthetic pages for mechanics: hops, dedup, cap reached, loops, chunk combination;
- real pages for verdicts and CX coding: all 8 page verdicts (RC-D-002 row 50: all 9, incl. page-stated absence), the GenAI boundary, C2-C4, consolidation cases, multi-activity pages;
- RC-D-002 row 50 adds fixtures for: S1 translation; S2 `background_only` in `no`; the S3 order on chunked pages; S5 units and relations (R-017); S6 multi-select; C04 unit / parent / joint; A01 bases; X01 / X03 boundaries; X29 failure cases; applicability by activity_type; four-answer safeguards; the CX-61 gate; the new fields; calendar years; chrome-text contact / e-mail cases;
- WS10 transfer fixtures for T-034.
Real ones are labelled by an agent and scored by jev (RC-D-014 P4); the PI approves the set (Q191 a).

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| RS-011 `exval_cases` (30) | `052fcb2` | — | adapt |
| RS-005 answers, RS-024 readcheck40 | Drive | — | mine |
| RS-008 / RS-009 pages | local | — | mine |
| Contract v2.7 | T-010 | signed | stop |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Fixture set + label sheet | `tests/fixtures/v27/`† + label sheet; branch `reclass/t040-fixtures`† | T-044 (T-041 for the r16 runs), T-043, T-042 | each fixture: expected value + label ref (agent label, jev score; RC-D-014 P4); synthetic/real marked |

#### Execution resources
- Persona/role: researcher session (lane integrator) with engineer support; agent labelling and jev scoring (RC-D-014 P4)
- Tools/connectors: Read, Python
- Skills/protocols: none beyond this plan
- Working directory/environment: integrator worktree `C:/Users/spaci/worktrees/G3O-integrator/`†, feature branch from `origin/main` `375f1ff` (never the shared checkout `C:/Users/spaci/repos/G3O`)

#### Dependencies
- Requires: T-010
- Enables: T-041 (r16 runs), T-044
- Can run with: T-002, T-012, T-014, T-016, T-061, T-063 (W2)
- Researcher gates: none for labels (RC-D-014 P4: an agent labels expected values for real-page fixtures and jev scores them)

#### Ownership and collision control
- Read scope: RS-005, RS-008, RS-009, RS-011, RS-024, T-010
- Write claim: `tests/fixtures/v27/`† and the label sheet
- Shared surfaces: none

#### Procedure boundary
- Included: fixtures and labels
- Excluded: pilot v1 as any source (C-006); agent-read material (T-081)
- Fixed decisions: DEC-006 c

#### Spec-change reporting
- Spec version: SPEC v001.4, the Stage 6 locked version once locked
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: a case has no defined expected value under the contract
- Stop boundary: that case
- Safe continuation: the remaining cases
- Forbidden: editing `SPEC.md`, `RESOURCES.md`, `PLAN.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: every listed A-ID has at least 3 fixtures
- Independent review: jev scores the agent labels (RC-D-014 P4); the PI approves the fixture set (Q191 a)
- Acceptance tests: A-003, A-004, A-010, A-011, A-012, A-020, A-021 (run in T-041)
- Failure/rollback: branch

#### Decision points
- DP-031: How many fixtures per acceptance ID
  - Default: ruled by the PI (RC-D-014, 2026-11-04): at least 3 per A-ID, plus one per page-verdict value for A-011 (PI P3 b). Original default: at least 3 per A-ID, as in the draft card
  - Recommendation: at least 3 per A-ID, more for A-011 (one per page-verdict value) — keeps PI labelling time bounded while covering every value

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
Fixture set committed on its branch, with an agent label and a jev score for every real-page fixture (RC-D-014 P4).

#### Chunking trigger
Split per A-ID.

### T-041 — Run the fixtures on the v2.7 new-run path (paid, small)

RC-D-014 (2026-11-04; rulings by Simone, approved): Fixture expected values come from agent labels plus jev scores (RC-D-014 P4). The PI still approves the cost estimate, runs the paid run via `!` and rules on fixture failures.

Status: superseded
Progress (2026-11-05, integrator; RC-D-021): R-6 a: the report names two known limits of the calibrated quote match: a curly apostrophe on the page against a straight one in the quote, and a quote cut inside an unspaced CJK/Thai run (RC-D-017 1a).
Progress (2026-11-17, integrator; RC-D-040: Q183 a, Q184 a, Q191 a-Q197 a, Q202 c, Q205 a-Q207 b): narrowed to the new-run entry point plus the X35 agreement check (Q184 a); the back-fill entry point, the transfer path and the real-id subset move to T-043, after T-035. T-041 runs first and the T-075 20-institution smoke right after (138 a, Q183 a). Fixture set for this scope: `synthetic.json` (66: 32 `pipeline`, 34 `injected`) and `real.json` (28), 94 fixtures and 160 label rows, approved as they stand (Q191 a); only the 60 pipeline-mode fixtures make paid calls; the 34 injected fixtures run at $0 in T-042, and the paid run does not wait for it (Q192 a). Runner: `scripts/t041_fixture_run.py` on the integration line (merged 17c34eb; readers merged b05a868, d286feb). Its rules: an A-ID passes only if every value of every fixture listed under it passes, is `partial` if some pass and the rest are unread, and fails if any value fails (Q195 a); run-telemetry values (`followed_urls`, `event_order`, `extractor_calls`, `cap_reached`, pair relations) are read from follow records, request journals and `activity_relations` (Q194 c); `extractor_calls` counts the page request only (Q205 a); a reversed pair is read through the storage inverse table (Q206 b); when the run produced exactly one activity for a fixture its activity values are compared with that activity whatever its name, with several activities by exact name only, and not by the single-activity fallback when the fixture names two or more distinct activities; the expected activity name is reported separately and not counted (Q202 c, Q207 b); pages no other fixture page links to count as searched and the searched page's host as the official site, so a source-type failure on a real fixture on a third-party host is read as caused by this default (Q196 a).
Progress (2026-11-18, integrator; RC-D-042): first paid run 2026-11-18 on main 1001194, $0.48, 60/60 fixtures: pass 21, partial 4, fail 4, unresolved 31 (21 per-page holds, 2 Stage 6 holds, 8 not located). Fixes Q-T1 a, Q-T2 b, Q-T3 a, a on reclass/o1117-t041-fixes 3b77dfb (build 15 green); re-run of the affected fixtures after landing. Q-T4 a open. Not passed.
Progress (2026-11-18, integrator; RC-D-043): re-run of the 21 affected fixtures on 50af700 ($0.24) stopped at v27-real-04 (crash on the unformatted date; 8 real fixtures not run); 5 Stage 6 holds (confirming page with no supported activity) and A021-02 (role part) found. Fixes R1 a, R4 a, R5 a on reclass/o1118-t041-fixes2 6aedb9a. Not passed.
Progress (2026-11-21, integrator; RC-D-045): the fixture results recorded so far (RC-D-042, RC-D-043) were produced under codebook r16. No r17 wording has been measured on new pages; the r17 development check (PREREG A32) re-codes already-read pages and is a check, not evidence. Not passed.
Progress (2026-11-21, integrator; RC-D-046): the calibration study that grew out of this run registers setting F and the page-verdict roll-up as candidates for its second confirmation run (C2), which follows the landing of the signed r17 code line: all 704 fresh units relabelled against signed r17; H-F (F against the signed bars), then H-R (the roll-up on top of F). H-F confirmed and robust: F comes to the PI in a delta; otherwise production starts at the signed bars. Status unchanged.
Progress (2026-11-25, integrator; RC-D-048, RC-D-049): C2 read out 2026-11-22 (PREREG A38): H-F and H-R confirmed, robust; adopted by RC-D-048 and RC-D-049 (the calibration study has no card of its own; RC-D-046 put its line here).
Note (2026-11-25, integrator; RC-D-047): superseded by T-044 under this card's chunking trigger (three paid cycles on record, all under codebook r16; total $0.95). Not passed: the done condition was not met and no failure of the r16 runs is ruled here. The lines above stay as the r16 record. The PI chose option (a) on 2026-11-22 (chat "a -- go ahead with the 13 values"): the fixtures were relabelled and extended for r17 and the run is repeated by T-044. The edges this card had to T-043, T-054, T-060 and T-075, and the soft edge from T-042, now belong to T-044; the "Enables" line below is the r16 record. The runner keeps its name (`scripts/t041_fixture_run.py`) and its rules (Q194 c, Q195 a, Q196 a, Q202 c, Q205 a, Q206 b, Q207 b).
Type: verify
Priority: critical-path
Spec refs: A-003, A-004, A-010, A-011, A-012, A-013, A-020, A-021, R-084 (A-022 moves to T-043, RC-D-040)
Decision refs: DEC-014

#### Objective
A real run (jev classifier; Claude Haiku 5.5 extractor and X35) of the T-040 fixtures `synthetic.json` and `real.json` through the v2.7 new-run entry point on the integration line, with pass/fail per A-ID, and the X35 agreement check on those fixtures (RC-D-038 139 a). Extractor calls are live (DP-030; RC-D-001 B; RC-D-038 143 a). The back-fill entry point, the transfer path (PF-018) and the at-most-5-institution real-id back-fill subset are run by T-043 (RC-D-040, Q184 a). The run is paid, so the agent prepares the exact command and a cost estimate, and Simone runs it (global red line 4, ruling 2026-10-28).

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| Support check | T-024 | merged | stop |
| New-run path | T-030 code on the integration line (`reclass/o1116-night` since 2026-11-16) | Cloud Build green | stop |
| Fixture set (`synthetic.json`, `real.json`) | T-040 | PI-approved for the new-run scope (Q191 a) | stop |
| jev and Anthropic keys (extractor, X35) | RS-031, environment | valid | stop |
| Fixture runner (`scripts/t041_fixture_run.py`; `pipeline` mode; Q194 c readers) | integration line (merged 17c34eb, b05a868, d286feb) | merged, independently reviewed, Cloud Build green | stop |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Fixture-run results and report | `H:/My Drive/Research/G3O/agent-workspace/2026-10-27-reclass-plan/fixture-run/`† + `T041-REPORT.md`† | T-043, T-054, T-060, T-075, PI | per-fixture expected vs got and per-A-ID status for the new-run entry point; X35 agreement and the spread of stated probabilities; cost estimate vs actual |

#### Execution resources
- Persona/role: engineer (lane eng-b)
- Tools/connectors: Python; command prepared for Simone to run as `! <command>`
- Skills/protocols: none beyond this plan
- Working directory/environment: the droplet g3o-run-01 on the deployed main, page stores copied under /home/g3o/t041-drive (PI 2026-11-17 "lets run on droplet", replaces P6 a); the PI runs the paid command

#### Dependencies
- Requires: T-024, T-030, T-040, T-065 (T-030 code on the integration line, Cloud Build green; RC-D-040)
- Enables: T-043, T-054, T-060, T-075 (P5 a keeps T-060 here; the smoke runs right after, Q183 a)
- Can run with: T-031 (W14)
- Researcher gates: PI approves the cost estimate and runs the paid fixture run via `! <command>`; PI rules on fixture failures; before this first paid v2.7 run the PI posts the notice committed on `simonepaciphd/g3o_validation#3` (T-061)

#### Ownership and collision control
- Read scope: the integration line, fixtures
- Write claim: the fixture-run folder
- Shared surfaces: none

#### Procedure boundary
- Included: preparing the command and cost estimate, then reporting on the run Simone launches
- Excluded: running any paid call itself; fixing failures (sent back to the owning cards)
- Fixed decisions: red line 4 (paid calls run by Simone); DEC-014 b (procurement delta follows this task)

#### Spec-change reporting
- Spec version: SPEC v001.4, the Stage 6 locked version once locked
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: systematic failures trace to contract wording
- Stop boundary: T-071
- Safe continuation: T-090, T-050
- Forbidden: editing `SPEC.md`, `RESOURCES.md`, `PLAN.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: every listed A-ID reported for the new-run entry point (pass / partial / fail, Q195 a)
- Self-check: X35 (`claude-haiku-5-5`) agreement on the fixtures recorded (RC-D-038 139 a): per fixture and overall, the share of X35 calls answering that the quote supports the code, the non-answers, and the spread of stated probabilities (min, median, max, count below 0.8), read from the request journals, with no extra calls (Q193 a; Q159 a); a comparison with the labels may be added later from stored results
- Independent review: PI reads the failures
- Acceptance tests: A-003, A-004, A-010, A-011, A-012, A-013, A-020, A-021
- Failure/rollback: n/a (no live state changed)

#### Decision points
none

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
All fixtures pass, or each failure is PI-ruled; report filed with the integrator.

#### Chunking trigger
More than one rerun cycle → new card.

### T-044 — Run the r17 fixture set on the v2.7 new-run path (paid, small)

Origin: RC-D-047; successor of T-041 (PI 2026-11-22, option (a) of the T-041 re-run options).
Status: blocked (gate: RC-D-048 to RC-D-051 approved (codebook r18 signed 2026-11-24); the one landing deployed; paid run)
Type: verify
Priority: critical-path
Spec refs: A-003, A-004, A-010, A-011, A-012, A-013, A-020, A-021, R-016, R-084
Decision refs: DEC-014; RC-D-047; RC-D-048, RC-D-049, RC-D-050 (the instrument)

#### Objective
A real run (jev classifier; Claude Haiku 5.5 extractor and X35) of the r17 fixture set through the v2.7 new-run entry point on the deployed instrument that the waves will use, with pass/fail per A-ID, and the X35 agreement check on those fixtures (RC-D-038 139 a). That instrument is the one of RC-D-048 (setting F), RC-D-049 (page-verdict roll-up) and RC-D-050 (passage-matcher defect fixes) under signed codebook r18; the run is made once, on it, and not on the r17 instrument deployed at `1f2451e` (PI 2026-11-22, 1 a). The set is `synthetic.json` (79: 45 `pipeline`, 34 `injected`) and `real.json` (28) as approved by the PI on 2026-11-22: 73 fixtures make paid calls; the 34 injected fixtures run at $0 in T-042 and the paid run does not wait for it. A failure is the instrument disagreeing with a label the PI ruled under r17. The run is paid, so the agent prepares the exact command and a cost estimate, and Simone runs it (red line 4). T-041 holds the r16 runs and is not re-read as evidence for r17.

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| Instrument | RC-D-048, RC-D-049, RC-D-050 | all three approved by the PI; codebook r18 signed by the PI; the build landed and deployed, so the run is made once, on the final instrument (1 a) | stop |
| r17 fixture set and label sheet | T-040; branch `reclass/o1122-fixtures-r17` at d050c55 (PI-approved 2026-11-22, chat "as rec, approved"), merged into the one landing | landed on `main` by the owner in the same landing as the instrument (F4); the landed `synthetic.json`, `real.json` and label sheet have the hashes recorded in `FIXTURE-CHANGES-FOR-PI.md` section 5, checked on the head that is landed and again on the deployed checkout; the fixture test's codebook pin is the signed r18 hash; any later change to an expected value is a new PI approval | stop |
| Tests on the landed head | GitHub required checks plus the two fixture test files; one full-suite run on cloud compute on the final head, the PI's own line with its cost stated first (2 a; F4) | green | stop |
| Deployed v2.7 | T-071 route; droplet `g3o-run-01` | droplet checkout equals landed `main` and is clean; `DEPLOYED.json` names that sha; the paid run reads the fixtures from this checkout (3 a) | stop |
| Runtime file | droplet; `approval_reference` text confirmed by the PI | the file of the final instrument; its sha256 and the bound instrument id are recorded before the run and equal those of the joint lock record | stop |
| Real-page stores | `/home/g3o/t041-drive` on the droplet | every real page's `text_sha256` re-checked (the real page texts are unchanged on d050c55) | stop |
| Support check | T-024 | on `main` | stop |
| jev and Anthropic keys (extractor, X35) | RS-031, environment | valid | stop |
| Fixture runner (`scripts/t041_fixture_run.py`; `pipeline` and `real` groups) | `main` | as landed; rules of T-041 unchanged | stop |
| Dry estimate | the runner without `--live`, on the deployed head with the final runtime file (free, no call) | filed with the integrator; shown to the PI with the paid line. Basis so far, on the fixture branch: seed-scale $0.4964, with the Stage 6 quote step and X35 unpriced | stop |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Fixture-run results and report | `agent-workspace/2026-10-27-reclass-plan/fixture-run/`, sub-folder `r17/`† (the runner's own file names) | T-043, T-054, T-060, T-075, PI | per-fixture expected vs got and per-A-ID status; the instrument id, main sha, runtime file sha256 and codebook sha256 of the run; X35 agreement and the spread of stated probabilities; cost estimate vs actual; the known limits below, stated in the report |
| List for the PI | in the report, section "Failures for the PI" | PI | every fixture that ends `fail` or `unresolved`, and every `partial` not caused only by a reader gap named in this card, one row each, with cause where known. A `partial` caused only by a named reader gap is listed apart as "passed, value untested" with the unread value (5 a) |

#### Execution resources
- Persona/role: engineer (lane eng-b)
- Tools/connectors: Python; command prepared for Simone to run as `! <command>`
- Skills/protocols: none beyond this plan
- Working directory/environment: the droplet g3o-run-01 on the deployed main, as T-041 (PI 2026-11-17 "lets run on droplet"); the PI runs the paid command

#### Dependencies
- Requires: T-024, T-030, T-040, T-065
- Soft: T-071 (complete; the run uses the deployed checkout)
- Enables: T-043, T-054, T-060, T-075 (the 20-institution smoke of T-075 comes after this card's report; Q183 a, Q209 a)
- Can run with: T-042
- Researcher gates: PI approves RC-D-048 to RC-D-051 (r18 signed 2026-11-24); PI runs the full-suite cloud line on the final head; owner lands and deploys; PI confirms the runtime file's `approval_reference`; PI approves the dry estimate and runs the paid fixture run via `! <command>` with `--max-usd 5` (unless the dry estimate on the final instrument says otherwise) and `--continue-on-error` (4 a); PI rules on fixture failures one by one (option (a))

#### Ownership and collision control
- Read scope: `main`, fixtures, the droplet where named
- Write claim: the fixture-run folder, sub-folder `r17/`†
- Shared surfaces: none

#### Procedure boundary
- Included, in this order (PI 2026-11-22: 1 a to 4 a; F4): (1) one landing carries setting F, the roll-up, the two passage-matcher fixes and the fixture branch; before it, re-check that no expected value of the set depends on a bar F moves, on the roll-up, on the matcher fixes or on a codebook rule text the r18 cleaning changes, and report any that does to the integrator; (2) one full-suite cloud run on the final head, as the PI's own line; (3) owner-run landing and deploy; the droplet's instrument id is compared with the lock record's; (4) dry estimate on the deployed head with the final runtime file (free, no call); (5) the paid line goes to the PI with the estimate, cap USD 5, `--continue-on-error`; the PI runs it; (6) report filed; (7) each failure goes to the PI
- Excluded: running any paid call itself; landing, pushing or deploying; changing a fixture or a label (each is a new PI approval); fixing failures (sent back to the owning cards); a second paid cycle without a new PI line
- Fixed decisions: red line 4; option (a) (PI 2026-11-22); rulings 5, 6 A to H, 7 and 8 (1 a to 4 a, 5 a, 6 a, 7 a) of `RULINGS-1122.md`; the T-041 runner rules (Q194 c, Q195 a, Q196 a, Q202 c, Q205 a, Q206 b, Q207 b)
- Cost: the cap is USD 5 and is soft (checked between fixtures). This card's spend is outside the $3,500 wave envelope (PI 2026-11-22: "nothing we do here counts, just the waves themselves"; that the fixture run is part of "here" is the integrator's reading). The dry figure is a seed-scale proxy, not an estimate for this instrument: the Stage 6 quote step and X35 are unpriced, and under setting F, the roll-up and the matcher fixes more passages resolve and more observations count as supported, so more pass-2, relation, pooling, quote-step and X35 requests are sent per fixture than under r17 (inferred from the code, not measured)
- Known limits, stated in the report: (i) the runner has no reader for `n_activities`, so v27-real-20 (expected 4), v27-real-01 and v27-real-31 cannot end `pass` on that value; the page-level counts on `core.activity_segment` and `event_order` have no reader either; by ruling 5 a these count as passed and the values are reported as untested, so the v27-real-20 count of 4 is not checked by this run; (ii) activity-scope values need the exact activity name when a run finds several activities; (iii) the new synthetic pages test the written rules, not recall on real pages (ruling 6 G); (iv) relabelled real pages were accepted on the PI's ruling, with no new jev score (ruling 6 F); (v) the 34 injected fixtures are not run here, so the A-IDs that rest on them (A-004, A-010, A-011 incl. `not_assessable`, A-021) are not complete until T-042 reports; (vi) the two quote-match limits (RC-D-021 R-6 a) and the F6 c line stay; (vii) the labels were ruled under r17 and the run is on the r18 instrument: a fixture whose outcome differs only because of setting F, the roll-up, a matcher fix or a rule text changed by the r18 cleaning is reported with that cause

#### Spec-change reporting
- Spec version: the current locked SPEC
- Report to: integrator
- Report when: systematic failures trace to codebook or contract wording; an expected value has no defined answer under the final instrument
- Stop boundary: the T-075 smoke
- Safe continuation: T-042, T-090
- Forbidden: editing `SPEC.md`, `RESOURCES.md`, `PLAN.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: the run's main sha, runtime file sha256, codebook sha256 and instrument id are recorded and equal those of the deployed instrument
- Self-check: every listed A-ID reported for the new-run entry point (pass / partial / fail, Q195 a), with the injected fixtures shown as not run
- Self-check: the A-012 cases are each reported by name (named chatbot or assistant; a specific AI strategy; a bare mention of AI; a tool called AI with no generative sign; rule-based chatbot; translation; each A01 basis including `no_generative_signal`)
- Self-check: X35 (`claude-haiku-5-5`) agreement recorded as in T-041 (Q193 a), with the count below the bar in force for each item (0.6 on the page verdict and `action_type`, 0.8 elsewhere, once RC-D-048 is in force)
- Self-check: actual spend against the dry estimate and the cap
- Independent review: PI reads the report before approving the T-075 smoke's paid command (Q209 a), and rules each failure
- Acceptance tests: A-003, A-004, A-010, A-011, A-012, A-013, A-020, A-021
- Failure/rollback: n/a (no live state changed)

#### Decision points
- DP-069: Whether a fixture failure the PI has ruled on (for example on an A-012 case) can still let the T-075 smoke go ahead, or holds it (`RULINGS-1122.md` section 8, last line: not ruled)
  - Default: the T-075 gate reads as written: report filed and read by the PI before the smoke's paid command is approved (Q209 a)
  - Recommendation: none given — a substantive choice of the PI (it decides whether wave 6 may run with a known boundary error)
- DP-070: Whether ruling 5 a, which speaks of `partial` only, also covers an `unresolved` fixture
  - Default: no: every `unresolved` goes to the PI as a failure (the integrator's reading of 5 a)
  - Recommendation: none given — a substantive choice of the PI (it sets what "passed" means for this run)

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
All fixtures pass, or each failure is PI-ruled; report filed with the integrator. A `partial` caused only by a reader gap named in this card counts as passed, with the unread value listed as untested (PI 2026-11-22, 5 a). Every other `partial`, and every `unresolved`, is a failure for this condition (for `unresolved`: the integrator's reading, DP-070).

#### Chunking trigger
More than one rerun cycle → new card.

### T-043 — Run the fixtures on the back-fill and transfer paths, plus the real-id back-fill subset (paid, small)

Origin: RC-D-040 (Q184 a), the parts of T-041 that need T-035.
Status: blocked (BLOCKED-INPUT: T-035)
Type: verify
Priority: required
Priority reason: feeds T-054's real-id step and T-074; not on the wave-6 path
Spec refs: A-003, A-004, A-010, A-011, A-012, A-013, A-020, A-021, A-022 (fixtures only), A-006 (input to T-054), R-077, R-084
Decision refs: DEC-001, DEC-014

#### Objective
A real run of the T-040 fixtures through the back-fill entry point (all A-IDs of the narrowed T-041 again, P2 a) and of `transfers.json` through the transfer path (PF-018), with pass/fail per A-ID and per entry point. Inside the same paid gate it also runs a small back-fill on at most 5 real institutions keyed to their real original observation ids, whose output feeds T-054's rehearsal of the correction-to-original links (A-006, DEC-001 a). Release acceptance of A-022 stays with T-034 / T-074. The agent prepares the exact command and a cost estimate, and Simone runs it (red line 4).

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| Support check | T-024 | merged | stop |
| Integrated pipeline (back-fill, transfer paths) | T-035 | green | stop |
| Fixture set incl. `transfers.json` | T-040 | PI-approved | stop |
| New-run fixture report (r17) and runner | T-044 | filed | stop |
| ≤5 real back-fill institutions with their original observation ids | chosen from the T-001 counts; stored pages on the droplet | listed in the report | stop the real-id subset; fixtures continue |
| jev and Anthropic keys (extractor, X35) | RS-031, environment | valid | stop |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Fixture-run results and report | the T-041 fixture-run folder, sub-folder `backfill/`† | T-054, T-072, T-074, PI | per-fixture expected vs got and per-A-ID status, per entry point; cost estimate vs actual |
| Real-id back-fill output (≤5 institutions) | fixture-run folder, `real-id-subset/`† | T-054 (real-id step) | rows keyed to real original observation ids, fresh release id, hidden flag set |

#### Execution resources
- Persona/role: engineer (lane eng-b)
- Tools/connectors: Python; the T-041 runner; command prepared for Simone to run as `! <command>`
- Skills/protocols: none beyond this plan
- Working directory/environment: a lane worktree on the integration line (never the shared checkout)

#### Dependencies
- Requires: T-024, T-035, T-040, T-044, T-065
- Enables: T-072, T-074 (the T-054 real-id step)
- Can run with: T-031
- Researcher gates: PI approves the cost estimate and runs the paid fixture run and the real-id subset via `! <command>`; SSH to read the subset's stored pages needs PI authorisation; PI rules on fixture failures

#### Ownership and collision control
- Read scope: the integration line, fixtures
- Write claim: the fixture-run folder (`backfill/`†, `real-id-subset/`†)
- Shared surfaces: none

#### Procedure boundary
- Included: preparing the command and cost estimate, then reporting on the run Simone launches
- Excluded: running any paid call itself; fixing failures (sent back to the owning cards)
- Fixed decisions: red line 4; T-041 runner rules (Q195 a, Q202 c, Q205 a, Q206 b, Q207 b)

#### Spec-change reporting
- Spec version: the current locked SPEC
- Report to: integrator
- Report when: systematic failures trace to contract wording
- Stop boundary: T-072
- Safe continuation: T-090
- Forbidden: editing `SPEC.md`, `RESOURCES.md`, `PLAN.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: every listed A-ID reported for the back-fill entry point, and the transfer fixtures for the transfer path
- Self-check: the real-id subset's rows carry their original observation ids, a fresh release id and the hidden flag
- Self-check: the report names the two known quote-match limits (RC-D-021 R-6 a) and keeps the F6 c line
- Independent review: PI reads the failures
- Acceptance tests: A-003, A-004, A-010, A-011, A-012, A-013, A-020, A-021 (back-fill entry point); A-022 (fixtures only)
- Failure/rollback: n/a (no live state changed)

#### Decision points
none

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
All in-scope fixtures pass, or each failure is PI-ruled; report filed with the integrator.

#### Chunking trigger
More than one rerun cycle → new card.

### T-042 — Run the injected fixtures through deterministic adapters (free)

Origin: RC-D-040 (Q192 a).
Status: pending
Type: build
Priority: required
Priority reason: free; the paid T-044 run does not wait for it
Spec refs: A-004, A-010, A-011, A-021
Decision refs: DEC-006

#### Objective
One adapter per payload shape of the 34 `injected` fixtures in `synthetic.json` ("page- or part-level answers are given and only deterministic code runs"), feeding part combining, the Stage 6 truth table and the follow leg, so these fixtures get a pass/fail at $0 under the T-041 runner's rules. Results are added to the T-044 report.

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| Fixture set | T-040 | the r17 set, approved 2026-11-22 and landed (RC-D-047); its 34 injected fixtures are unchanged from the Q191 a set | stop |
| Fixture runner | T-041 runner on the integration line | merged | stop |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Adapters and offline tests | beside `scripts/t041_fixture_run.py`† | T-044 report | one adapter per payload shape; no paid call |
| Injected-fixture results | the T-041 fixture-run folder, sub-folder `injected/`† | PI, T-044 report | per fixture expected vs got, per A-ID status |

#### Execution resources
- Persona/role: engineer (lane eng-b)
- Tools/connectors: Python
- Skills/protocols: none beyond this plan
- Working directory/environment: a lane worktree on the integration line (never the shared checkout)

#### Dependencies
- Requires: T-040
- Enables: none (results join the T-044 report)
- Can run with: T-044
- Researcher gates: push of the branch; tests on Cloud Build (ruling 51)

#### Ownership and collision control
- Read scope: the integration line, fixtures
- Write claim: the adapter module(s) and their tests†; the `injected/`† results folder
- Shared surfaces: the runner script, coordinated with its owner

#### Procedure boundary
- Included: adapters, offline tests, a $0 run of the 34 injected fixtures
- Excluded: any paid call; changes to fixtures or labels (approved under Q191 a); fixing failures (sent to the owning cards)
- Fixed decisions: T-041 runner rules (Q195 a, Q202 c, Q205 a, Q206 b, Q207 b)

#### Spec-change reporting
- Spec version: the current locked SPEC
- Report to: integrator
- Report when: a fixture has no defined expected value under the contract
- Stop boundary: that fixture
- Safe continuation: the remaining fixtures
- Forbidden: editing `SPEC.md`, `RESOURCES.md`, `PLAN.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: each of the 34 injected fixtures reported (pass / partial / fail / unresolved), with no paid call
- Independent review: fresh-context review; Cloud Build green
- Acceptance tests: A-004, A-010, A-011, A-021
- Failure/rollback: branch

#### Decision points
none

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
All 34 injected fixtures reported; results added to the T-044 report.

#### Chunking trigger
Split per payload shape.

### T-050 — Write the D-007 interface specification for Colin

RC-D-011 execution update (2026-11-02): Renewed local email conformance independently verified at 36d88bc7 (22 conformance/192 focused regressions). Full T-050B still requires authorized send and Colin A-019; fixtures do not establish runtime assembly. Historical S2a evidence and T-027 acceptance remain qualified.

Status: in-progress (A approved; renewed local email conformance verified; B delivery and acceptance pending)
Type: document
Priority: critical-path
Spec refs: D-007, R-043, R-050, R-051, R-052, R-055, R-056, R-073, A-019, C-005
Decision refs: DEC-001, DEC-004, DEC-005, DEC-015, DEC-016
Progress (2026-11-21, integrator; RC-D-044 Def3 D3-A, Q6b a): D-007 section 3 gains the pair field (`passage.linked_observation_id` in the exported `item_support_json`; the API does not serve it today) and the `date_target` key rule. Owed: a GitHub issue to the API maintainer before any 2.7 row is public.
Progress (2026-11-01, integrator; approved S1a/S2a/P1a/P2): T-050A complete and contract/map returned to T-012. T-050B retains implemented T-012/T-027 conformance, explicit PI send authorization and Colin A-019. Full T-050 is not complete.

#### Objective
An accepted interface specification giving Colin the exact fields, types, version display, most-recent rule, hidden-fields rule (Q-021 a), release flag, back-fill visibility (R-055, R-056), and the correction-layer interface, delivered as GitHub issues on g3o-api / g3o-website. RC-D-002 row 49: columns for every published item (R-057), with only confirmed activities in the public activity table (r2#51); codebook release label + setup pointer + `evidence_channel` in place of `contract_version` (r2#32); legacy-column fill (r2#46); `text_source` and the v2.5-rule label (R-059); support status; 9-value counts; e-mail domain + count and unmasked quotes (R-058); X41 display-only translation on the website; A06 / A07; full quote text in CSV / API (DEC-016 c, r2#17). Under Q6 the generated data dictionary owns the published definitions, and the API's evidence-status doc (g3o-api `docs/evidence-status-contract.md`) is restated for 9 values.

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| Contract v2.7 + validate v1.5 | T-010 | PI-signed | stop |
| Enum/schema constants + touchpoint inventory | T-012 | merged | stop |
| Shared jev answer record | T-027 | merged | stop |
| g3o-api schema, API contract doc | RS-020, RS-023 (`acdb030`) | as of 2026-10-28 | stop |
| `backfill_verdicts.py` safety pattern and `sql/007` refresh-trigger note | g3o-api `scripts/backfill_verdicts.py` (`acdb030`) | read | stop |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| D-007 interface spec | `C:/Users/spaci/repos/G3O/planning/handoffs/D-007-interface-spec.md`† | Colin, T-028, T-051, T-052, T-053 | Covers: correction tables linked to original observation ids + most-recent projection view (DEC-001 a); `contract_version` column on every row (DEC-005 a); jev columns (confidence, model id, request id) with the distribution jsonb not served by the API (DEC-004 a); history parameter/endpoint for older rows (DEC-015 a); full supporting text in API, website display cap (DEC-016 c); release flag hiding every v2.7 row until release (R-056); ownership of `v_wave_*` views, materialized aggregates, `sql/013..020` and refresh, including an explicit refresh + watermark check because `sql/007` does not fire on updates (PF-007); ordinary runs keep per-wave latest-run-wins under wave windows, correction rows wave-free (R-055); ingest guard refusing a back-fill that reuses an original run_id (PF-004); `scripts/export_bulk.py` + `scripts/test_export_bulk.py` updated for v2.7 fields (PF-023); CSV column list agreed with T-028; acceptance block for A-019; the RC-D-002 row 49 additions |
| GitHub issues | g3o-api and g3o-website issues linking the spec | Colin | One issue per downstream card (T-051, T-052, T-053) unless DP-060 is changed |

#### Execution resources
- Persona/role: integrator (researcher session acting for the PI, DEC-012 a)
- Tools/connectors: Read/Grep over the three repos; `gh` for issues (external-message gate)
- Skills/protocols: `planning-protocol.md`; no prose drafting beyond field specification
- Working directory/environment: `C:/Users/spaci/repos/G3O/planning/`

#### Dependencies
- Milestone A (approved): signed T-010/T-013 and accepted T-012 inventory; no built T-012/T-027 requirement. Its artifact is a T-012 prerequisite.
- Graph row and Requires below denote remaining milestone B only.
- Requires: T-010, T-012, T-027
- Enables: T-028, T-051
- Can run with: T-015, T-021
- Researcher gates: PI approves the spec before it is sent; posting the GitHub issues is an external message

#### Ownership and collision control
- Read scope: G3O, g3o-api, g3o-website at the base refs; SPEC v001.4
- Write claim: `C:/Users/spaci/repos/G3O/planning/handoffs/D-007-interface-spec.md`†
- Shared surfaces: CSV/API field list — agreed between T-030 owner (eng-b) and Colin; this card drafts it

#### Procedure boundary
- Included: interface specification and its delivery
- Excluded: API, migration and site code (T-051..T-053)
- Fixed decisions: DEC-001 a, DEC-004 a, DEC-005 a, DEC-015 a, DEC-016 c, R-056, item 24 b, item 25 i

#### Spec-change reporting
- Spec version: SPEC.md v001.4 → Stage 6 locked version
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: Colin rejects a field or shape; a required view/aggregate cannot honour R-055 or R-056
- Stop boundary: T-051
- Safe continuation: pipeline cards
- Forbidden: editing `SPEC.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: every published field in the T-028 column list appears in the spec
- Self-check: every item in the Outputs contract is present
- Independent review: Colin's acceptance (A-019)
- Failure/rollback: n/a (document)

#### Decision points
- DP-060: Deliver the spec to Colin as one GitHub issue per downstream card, or one umbrella issue per repo
  - Default: ruled by the PI (RC-D-014, 2026-11-04): one GitHub issue per downstream card (PI P7 a); sending still needs the PI's separate instruction. Original default: one issue per downstream card (T-051, T-052 on g3o-api; T-053 on g3o-website), each linking the spec
  - Recommendation: one issue per card — each card's acceptance and review stays separately traceable

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
Milestone A: exact PI-approved contract/map, 120-item coverage and independent draft review (met). Milestone B: implemented conformance and consumer acceptance (pending).

Spec file written, PI-approved, issues posted, and Colin's acceptance recorded (A-019).

#### Chunking trigger
none

### T-051 — g3o-api migration: correction layer, per-row version, jev fields, page verdict

Status: pending
Type: migrate
Priority: critical-path
Spec refs: R-015, R-026, R-036, R-050, R-051, R-055, R-056, R-073, C-005
Decision refs: DEC-001, DEC-004, DEC-005

#### Objective
Reviewed forward and down migrations implementing T-050: new correction tables linked to original observation ids plus a most-recent projection view (DEC-001 a), release flag, `contract_version` column, jev columns, 8-value page verdict — additive only. RC-D-002 row 49: the T-050 additions, incl. the codebook release label + setup pointer + `evidence_channel` columns and the 9-value page verdict.

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| D-007 interface spec | T-050 | accepted by Colin | stop |
| g3o-api schema and migrations `sql/000-020` | RS-020, g3o-api `acdb030` | as of base ref | stop |
| `scripts/backfill_verdicts.py` | g3o-api `acdb030` | read | stop |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Forward migration | `g3o-api/sql/028_reclass_v27.sql` (renumbered from 021, RC-D-038 147 a) | T-052, T-054, T-055, T-074 | No ALTER of original values; added columns nullable; correction tables + projection view; release flag; `contract_version`; jev columns |
| Down migration | `g3o-api/sql/down/028_reclass_v27.sql` | T-054, T-055, T-074 | Restores pre-028 schema without touching original rows |
| Correction loader | `g3o-api/scripts/load_corrections.py`† | T-054, T-074 | Built on the `backfill_verdicts.py` safety pattern: dry-run by default, `--apply` required, shared parse function with ingest, explicit refresh + watermark verification |

#### Execution resources
- Persona/role: agent engineer sessions (RC-D-038 147 a; was Colin, owner, with an engineer-session fallback, item 25 ii); local branches in g3o-api, tests on Cloud Build; Neon and live steps keep their named PI gates
- Tools/connectors: git on Colin's branch; disposable Neon branch for self-checks (PI-gated; Simone-run creation if billed)
- Skills/protocols: g3o-api migration idiom (`create … if not exists`, guarded constraints, per `sql/008` header)
- Working directory/environment: `C:/Users/spaci/repos/g3o-api` (Colin's branch)

#### Dependencies
- Requires: T-050
- Enables: T-052, T-054
- Can run with: T-023, T-025
- Researcher gates: PI authorises creation of and writes to the disposable branch used by this card's self-check; Neon branch creation, snapshots and writes each need a named PI gate; Neon branches and snapshots are free (Simone, 2026-10-28), so the agent runs these commands itself once the PI gate has passed; live apply is the T-055 gate; push on Colin's branch

#### Ownership and collision control
- Read scope: g3o-api repo
- Write claim: `sql/028*`, `sql/down/028*`, `scripts/load_corrections.py`†
- Shared surfaces: DB schema — sole owner Colin

#### Procedure boundary
- Included: DDL, down migration, correction loader
- Excluded: data load (T-074), ingest and endpoints (T-052)
- Fixed decisions: DEC-001 a (no in-place UPDATE of `g3o.sweeps`; no reclassification run rows), R-073, C-005

#### Spec-change reporting
- Spec version: SPEC.md v001.4 → Stage 6 locked version
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: R-073 no-overwrite conflicts with existing triggers or views; a projection cannot be built without touching `g3o.sweeps`
- Stop boundary: T-052
- Safe continuation: other cards
- Forbidden: editing `SPEC.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: apply and down on a disposable branch; schema diff shows only additive objects
- Self-check: loader dry-run prints planned writes and touches nothing
- Independent review: T-054 rehearsal
- Failure/rollback: down migration

#### Decision points
- DP-061: Implement the most-recent projection as a plain view or a materialized view
  - Default: ruled by the PI (RC-D-014, 2026-11-04): plain (live) view (PI P8 a). Original default: plain view
  - Recommendation: plain view first, materialize only if T-054 timings show API latency problems — avoids adding another refresh dependency (PF-007)

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
Forward + down migrations and loader reviewed on Colin's branch; disposable-branch apply/down clean.

#### Chunking trigger
Split the correction layer from the new columns if the migration exceeds one review.

### T-052 — g3o-api ingest and endpoints for v2.7

Status: pending
Type: build
Priority: critical-path
Spec refs: R-043, R-050, R-051, R-052, R-055, R-056, G-004
Decision refs: DEC-004, DEC-015, DEC-016

#### Objective
Ingest reads T-028 CSVs; the API serves v2.7 fields, version label, most-recent selection, older rows via the history parameter (DEC-015 a), full supporting text, back-fill rows outside wave gating, and hides all v2.7 rows until release (R-056); aggregates refresh and bulk export updated. RC-D-002 row 49: serves the T-050 additions (every published item, confirmed activities only, support status, 9-value counts, e-mail domain + count, unmasked full quotes, `text_source` and the v2.5-rule label).

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| Migration | T-051 | reviewed | stop |
| Golden v2.7 CSVs | T-028 | merged | stop |
| D-007 spec | T-050 | accepted | stop |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Ingest | `g3o-api/scripts/ingest.py` | T-054, T-055, T-074 | Reads v2.7 columns; refuses a back-fill load that reuses an original run_id (PF-004) |
| API worker | `g3o-api/worker/src/index.js`, `g3o-api/schema/schema_core.sql` | T-053, public | Most-recent row by default, history parameter, version label, release flag honoured, distribution jsonb not served |
| Aggregates | `v_wave_*` views, materialized aggregates (`sql/013..020`) and refresh path | T-074, site | Explicit refresh + watermark check after any correction load (PF-007); ordinary runs keep per-wave latest-run-wins (item 24 b) |
| Bulk export | `g3o-api/scripts/export_bulk.py`, `scripts/test_export_bulk.py` | #175 lane | v2.7 fields and `contract_version` exported (PF-023) |
| API contract doc | RS-023 | Colin, public | Updated for v2.7 |

#### Execution resources
- Persona/role: by output (147 a: agents build the migration, the hidden-load ingest and the worker change): Ingest and API worker: eng-c (agent engineer; local g3o-api branches, tests on Cloud Build); Aggregates, Bulk export, API contract doc: Colin; fallback engineer session under PI sign-off. The live DB write, Neon snapshot or branch and the production deploy keep their PI gates.
- Tools/connectors: git; `verify_api.py`; staging worker
- Skills/protocols: g3o-api conventions
- Working directory/environment: `C:/Users/spaci/repos/g3o-api` (Colin's branch)

#### Dependencies
- Requires: T-028, T-051
- Enables: T-053, T-054, T-055, T-074
- Can run with: T-030, T-090
- Researcher gates: deploy to staging only (production deploy is T-055); push on Colin's branch

#### Ownership and collision control
- Read scope: g3o-api, T-028 outputs
- Write claim: Colin's files listed in Outputs
- Shared surfaces: API contract — Colin

#### Procedure boundary
- Included: ingest, endpoints, aggregates refresh path, bulk export, staging deploy
- Excluded: index endpoints (N-003); website (T-053); production deploy (T-055)
- Fixed decisions: DEC-015 a, DEC-016 c, DEC-004 a (no distribution in API), R-056, item 24 b

#### Spec-change reporting
- Spec version: SPEC.md v001.4 → Stage 6 locked version
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: most-recent selection conflicts with wave logic; the release flag cannot hide ordinary-run v2.7 rows
- Stop boundary: T-053
- Safe continuation: other cards
- Forbidden: editing `SPEC.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: `verify_api.py` against staging
- Self-check: unreleased v2.7 rows absent from every public endpoint and aggregate
- Self-check: `test_export_bulk.py` passes with v2.7 fields
- Independent review: T-054
- Failure/rollback: worker revert

#### Decision points
- DP-062: Expose older rows as a query parameter on existing endpoints or as a separate history endpoint
  - Default: ruled by the PI (RC-D-014, 2026-11-04): query parameter on existing endpoints (PI P9 a). Original default: query parameter on existing institution endpoints
  - Recommendation: query parameter — one contract surface, fewer endpoints to document and test

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
Staging API passes `verify_api.py` and the hidden-row and export checks.

#### Chunking trigger
Split ingest from worker changes.

### T-053 — Website changes for v2.7

Status: pending
Type: build
Priority: required
Spec refs: R-043, R-051, R-052, R-053 residual (Q-021 a), R-054, R-056, N-003
Decision refs: DEC-015, DEC-016

#### Objective
The staging site shows each institution's most recent row with its version label, new fields and supporting text (with the website display cap and access to the full text), hides new fields where the most recent row is v2.5, and shows no index UI. RC-D-002 row 49: shows the T-050 additions, incl. confirmed activities only, e-mail domain + count, the v2.5-rule label and the X41 display-only translation.

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| Staging API | T-052 | staged | stub responses |
| Website | RS-022, g3o-website `282ca6a` | re-check at start | stop |
| Website display cap value | PI, after T-003 | set | placeholder, blocks done |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Site changes | `src/pages/Institution.jsx`, `src/data/vocabulary.js`, `src/copy.js`, tests | T-095, public | Most-recent row + version label; supporting text capped with marker and "show full"; v2.5-latest rows hide new fields; copy strings PI-approved |

#### Execution resources
- Persona/role: Colin; fallback engineer session under PI sign-off
- Tools/connectors: git; site test runner
- Skills/protocols: g3o-website conventions
- Working directory/environment: `C:/Users/spaci/repos/g3o-website` (Colin's branch)

#### Dependencies
- Requires: T-052
- Enables: T-095
- Can run with: T-029
- Researcher gates: PI approves public copy and the display cap value; deploy gate

#### Ownership and collision control
- Read scope: g3o-website, staging API
- Write claim: Colin's files listed in Outputs
- Shared surfaces: none

#### Procedure boundary
- Included: UI
- Excluded: indices (N-003); API (T-052)
- Fixed decisions: DEC-016 c, Q-021 a

#### Spec-change reporting
- Spec version: SPEC.md v001.4 → Stage 6 locked version
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: hiding fields conflicts with the existing layout
- Stop boundary: none
- Safe continuation: all
- Forbidden: editing `SPEC.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: site tests
- Independent review: T-095 (A-007)
- Failure/rollback: GitHub Pages revert

#### Decision points
none

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
Staging site reviewed with PI-approved copy and cap value.

#### Chunking trigger
none

### T-054 — Rehearse migration, load and rollback on a disposable DB branch

Status: blocked (gate: Neon branch creation + writes)
Type: verify
Priority: critical-path
Spec refs: A-006, R-055, R-056, R-073, C-005
Decision refs: DEC-001

#### Objective
On a disposable Neon branch cut from live `br-wave1-cutover` (PF-004), apply T-051, ingest T-044 output (new-run fixtures under r17) and, in a real-id step once T-043 lands and before T-074, its real-id back-fill subset (≤5 institutions keyed to real original observation ids, so correction-to-original links are exercised: A-006, DEC-001 a; Q211 b), show no original value changed (A-006), verify hidden-until-release, the history parameter (R-051), correction rows visible regardless of wave windows (R-055) and refresh/watermark behaviour, roll back by release id and down migration, and record timings.

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| Migration + loader | T-051 | reviewed | stop |
| Ingest + endpoints | T-052 | reviewed | stop |
| Fixture-run outputs | T-044 | done | stop |
| Real-id back-fill subset (≤5 institutions, real original observation ids) | T-043 | done | stop the real-id step; the rest of the rehearsal continues (Q211 b) |
| Neon access | memory g3o-access-surfaces | PI-authorised | stop |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Rehearsal report | `H:/My Drive/Research/G3O/agent-workspace/2026-10-27-reclass-plan/rehearsal/T054-REPORT.md`† | T-055, T-074 | Diff empty on original columns and rows; correction rows linked to real original ids; rollback by release id clean; down restores; refresh moved the watermark; unreleased rows not public; history parameter returns older rows; correction rows visible outside wave windows; timings |

#### Execution resources
- Persona/role: eng-b with Colin
- Tools/connectors: Neon branch tooling (SQL-only role creation per memory), psql/psycopg, `verify_api.py`
- Skills/protocols: none beyond this card
- Working directory/environment: disposable Neon branch only; any G3O code from `C:/Users/spaci/worktrees/G3O-eng-b/`†

#### Dependencies
- Requires: T-044, T-051, T-052
- Enables: T-055, T-074
- Can run with: T-060
- Researcher gates: PI authorises creation of and writes to the disposable branch; Neon branch creation, snapshots and writes each need a named PI gate; Neon branches and snapshots are free (Simone, 2026-10-28), so the agent runs these commands itself once the PI gate has passed

#### Ownership and collision control
- Read scope: live branch (branch source only)
- Write claim: the disposable Neon branch; rehearsal folder†
- Shared surfaces: none

#### Procedure boundary
- Included: rehearsal
- Excluded: live branch writes (T-074)
- Fixed decisions: DEC-001 a, R-056

#### Spec-change reporting
- Spec version: SPEC.md v001.4 → Stage 6 locked version
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: rollback is not clean; any original value changes
- Stop boundary: T-055
- Safe continuation: docs
- Forbidden: editing `SPEC.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: row-count and hash diff of original columns and rows before/after (A-006)
- Self-check: refresh watermark moved after load
- Self-check: unreleased rows absent from public endpoints
- Self-check: correction rows link to real original observation ids (real-id step, after T-043; gates T-074, not T-055; Q211 b)
- Self-check: history parameter returns older rows (R-051)
- Self-check: correction rows visible regardless of wave windows (R-055)
- Independent review: integrator
- Failure/rollback: drop the disposable branch

#### Decision points
none

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
Clean apply, load, rollback and down on live-copy data, with report.

#### Chunking trigger
none

### T-055 — Take the v2.7 schema and ingest live before deploy

Status: blocked (gate: live DB write + production deploy)
Progress (2026-11-17, integrator; RC-D-038 138 a, Q153 a, 147 a, Q171 a, Q172 a): T-055 may land after the T-071 deploy; v2.7 results produced before it stay in run directories and archives and are ingested only after it lands. The g3o-api side is built by agent engineer sessions on local branch `reclass/o1116-api` (cd63e39), migration `028_reclass_v27.sql`. Held 2.7 runs are skipped in both `sync_attempts` paths until release (Q171 a; 59cf274); an institution swept by a held 2.7 run keeps its earlier v2.5 row on the site (Q172 a, D-007 §6).
Progress (2026-11-17, integrator; RC-D-041 Q198 b): `sync_attempts --apply` refuses (non-zero exit, no write) when a stored attempt row belongs to a held 2.7 run; its test expects the refusal. Built in g3o-api; the PI launched its build on 2026-11-17 ("4 run now").
Type: migrate
Priority: critical-path
Spec refs: R-055, R-056, R-073, A-006, C-005
Decision refs: DEC-001

#### Objective
After T-054 passes, migration 028 (renumbered from 021, which g3o-api used for `021_country_sort_key.sql`; RC-D-038 147 a) is applied to live `br-wave1-cutover` (after a pre-apply snapshot) and T-052's ingest and worker are deployed to production, verified so that v2.5 ordinary runs still ingest and publish as before and a synthetic v2.7 row loads hidden (R-056), with refresh/watermark behaviour checked. This makes item 21 b real: ordinary v2.7 runs after the T-071 deploy load hidden until release.

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| Rehearsal report | T-054 | clean | stop |
| Migration + down migration | T-051 | reviewed | stop |
| Ingest + worker | T-052 | staging green | stop |
| Neon access | memory g3o-access-surfaces | PI-authorised | stop |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Pre-apply snapshot | Neon branch of live taken just before apply† | rollback | Restorable |
| Live schema | migration 028 applied on `br-wave1-cutover` | T-074, ordinary runs, ingest of wave 6/7 results (Q153 a) | Additive only; originals untouched (A-006) |
| Production ingest/worker | g3o-api production deploy | T-071, T-074 | v2.5 rows ingest and publish unchanged; v2.7 rows hidden until release |
| Go-live record | `H:/My Drive/Research/G3O/agent-workspace/2026-10-27-reclass-plan/golive/T055-GOLIVE.md`† | T-071, integrator | Snapshot name; apply log; v2.5 ingest check; synthetic v2.7 hidden-row check; watermark before/after |

#### Execution resources
- Persona/role: agent engineer sessions build the g3o-api side (RC-D-038 147 a; was Colin, owner, with an engineer-session fallback, item 25 ii); the live DB write, the Neon snapshot or branch and the production deploy keep their named PI gates; Colin's acceptance before API/site (A-019) is unchanged
- Tools/connectors: Neon (snapshot), psql/psycopg, g3o-api deploy, `verify_api.py`
- Skills/protocols: memory g3o-access-surfaces, g3o-wave-window-gates-visibility
- Working directory/environment: `C:/Users/spaci/repos/g3o-api` (Colin's branch); live Neon branch `br-wave1-cutover`

#### Dependencies
- Requires: T-052, T-054
- Enables: T-074; the DB ingest of wave 6/7 results (Q153 a)
- Can run with: none
- Researcher gates: PI authorises the live DB write (snapshot + apply) and the production deploy; Neon branch creation, snapshots and writes each need a named PI gate; Neon branches and snapshots are free (Simone, 2026-10-28), so the agent runs these commands itself once the PI gate has passed

#### Ownership and collision control
- Read scope: g3o-api, live DB
- Write claim: live DB schema (migration 028); production worker; golive folder†
- Shared surfaces: DB schema and API — sole owner Colin

#### Procedure boundary
- Included: snapshot, live apply of 028, production deploy of ingest/worker, go-live checks
- Excluded: back-fill load (T-074); release (T-095); pipeline deploy (T-071)
- Fixed decisions: DEC-001 a, R-056, item 21 b

#### Spec-change reporting
- Spec version: SPEC.md v001.4 → Stage 6 locked version
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: v2.5 ingest or publication changes after apply; a synthetic v2.7 row is publicly visible; any original value changes
- Stop boundary: T-071
- Safe continuation: docs
- Forbidden: editing `SPEC.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: hash diff of original columns and rows before/after apply (A-006)
- Self-check: a v2.5 ordinary-run CSV ingests and publishes exactly as before the deploy
- Self-check: a `--synthetic` v2.7 run loads on live and is absent from every public endpoint and aggregate (R-056); the non-synthetic proof comes from the T-054 rehearsal branch (Q173 a)
- Self-check: explicit refresh moves the watermark
- Independent review: integrator
- Failure/rollback: down migration + restore from the pre-apply snapshot; revert the worker

#### Decision points
none

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
028 live, production ingest/worker deployed, all go-live checks recorded, PI informed.

#### Chunking trigger
Split the live apply from the production deploy if either needs a separate maintenance window.

### T-060 — Send the D-008 delta to the procurement integrator

Status: pending
Progress (2026-11-25, integrator; RC-D-048, RC-D-049): the D-008 delta pins r18 (supersedes "pins codebook r17"); items on procurement's list whose hash moves from r17 to r18: re-run on `16bc4be`: 22 of the 27 items on procurement's list move; 4 of them change slot text (`core.procurement_status`, `core.source_publication_date`, `core.support_status`, `core.supporting_text`), the others lose history keys only (layer 1); `proc.contract_period`, `proc.contract_terms`, `proc.contract_value`, `proc.notice_stage`, `proc.procedure_type` do not move. Hashes in the lock record's `item_hashes_moved` (RULINGS-1124 s31, flag 10). On the v2 candidate none moved (`notices-and-s1c/PROVENANCE.md`, on `cd183f0`); the roll-up applies to web pages only.
Progress (2026-11-21, integrator; RC-D-045 C-007): the D-008 delta pins codebook r17 (supersedes "pins codebook r16" in the line below) and lists the three items on procurement's list that changed in wording only (`core.source_url`, `core.source_title`, `core.source_access_date`: the title rule; R-085); no value list on procurement's list changes. Draft notice: `agent-workspace/2026-11-21-integrator/landing-prep/PROPOSED-procurement-notice-r17.md`; sent only on the PI's approval.
Progress (2026-11-17, integrator; RC-D-038 138 a, Q210 b; RC-D-040 P5 a): not blocking for T-071; runs post-hoc after the narrowed T-041, and the procurement acceptance is recorded before T-095 (SPEC section RC-D-038, R-085 bullet). The delta pins codebook r16 (RC-D-041, C-007 step).
Type: integrate
Priority: critical-path
Spec refs: D-008, R-085, R-087, C-007, A-018
Decision refs: DEC-013, DEC-014

#### Objective
After the fixture run passes (T-044 since RC-D-047; T-041 before) and before deployment (DEC-014 b), the procurement integrator accepts a delta listing the old→new enum mapping (4-value `genai_evidence` → 8-value page verdict; 9 values under R-015 v001.6), version pins (extract v2.7, validate v1.5; per C3 a, a pinned codebook release) and the §4.3 amendment status (R-087) (PF-022). RC-D-002 row 51: the delta content is SPEC D-008 v001.6 (schedule row 27). A heads-up draft (not sent) is prepared once the codebook is settled (Q1, Q4: procurement's stale documents). Procurement's plan change and migration are ruled by the PI in that plan (r2#12); acceptance stays before deploy (DEC-014 b).

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| Contract v2.7 | T-010 | PI-signed | stop |
| Enum surfaces | T-012 | merged | stop |
| Fixture pass | T-044 | passed | stop |
| Procurement plan | RS-029, `C:/Users/spaci/repos/g3o-wt-procurement/procurement/planning/` | read-only | stop |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Delta | `C:/Users/spaci/repos/G3O/planning/handoffs/D-008-procurement-delta.md`† | procurement integrator | Old→new mapping; pins; §4.3 status; timing |
| Delivery | email via Simone (procurement DEC-010) + comment on G3O #134 | procurement integrator | Acceptance recorded for A-018 |

#### Execution resources
- Persona/role: integrator
- Tools/connectors: `gh` (external-message gate); email sent by Simone
- Skills/protocols: none beyond this card
- Working directory/environment: `C:/Users/spaci/repos/G3O/planning/`

#### Dependencies
- Requires: T-010, T-012, T-044
- Enables: T-095 (Q210 b; post-hoc for T-071, RC-D-038 138 a)
- Can run with: T-054
- Researcher gates: PI approves delta text; posting and email are external

#### Ownership and collision control
- Read scope: procurement plan (read-only), G3O contract files
- Write claim: `planning/handoffs/D-008-procurement-delta.md`†
- Shared surfaces: none (never edits procurement files)

#### Procedure boundary
- Included: delta and delivery
- Excluded: procurement code
- Fixed decisions: DEC-013 a, DEC-014 b, R-087

#### Spec-change reporting
- Spec version: SPEC.md v001.4 → Stage 6 locked version
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: procurement asks to keep 4 values or rejects the §4.3 wording
- Stop boundary: T-071
- Safe continuation: all else
- Forbidden: editing `SPEC.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: delta lists every enum surface from T-012's inventory
- Independent review: procurement integrator's acceptance (A-018)
- Failure/rollback: n/a

#### Decision points
none

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
Acceptance recorded on G3O #134 and in the delta file.

#### Chunking trigger
none

### T-061 — Notify the G3O validation plan of the contract change

Status: complete
Progress (2026-11-17, integrator; RC-D-041): done condition met. Receipt acknowledged by Ludovico Marini on `simonepaciphd/g3o_validation#3`, 2026-11-05 ("Receipt acknowledged; compatibility with the locked validation inputs remains under assessment."); his two questions (translation of historical records; contract finalisation) answered by Simone the same day. The validation plan's locked-input assessment is still open on its side. The two follow-up notices committed on that issue stay owed as PI-posted gates: when the generated contract is installed (T-022, as above), and before the first v2.7 run (T-041 researcher gate, RC-D-040).
Progress (2026-11-05, integrator; RC-D-021): reply to Ludovico Marini's questions posted by Simone as a comment on `simonepaciphd/g3o_validation#3`. It commits two PI-sent notices on that issue: when the generated contract is installed (T-022) and before the first v2.7 run.
Note (2026-10-30, integrator): draft ready in `planning/handoffs/` (not sent); the recipient and channel choice (DP-063) is carried to the successor launch card `coord/launch/2026-10-31/5-g3o-reclass-cost-packet.txt`. Sending is gated on the PI.
Note (2026-10-31, integrator): DP-063 ruled by the PI in chat: recipient Ludovico Marini (validation integrator, minimal system); "agents should work through git issues/PRs, humans email", so the notice goes as a GitHub issue on `simonepaciphd/g3o_validation` plus Simone's email, in place of the mailbox file; ask = acknowledgement plus whether a locked input breaks (2 b). Draft updated to the re-signed hash `f0b1348c…`. Still not sent; sending gated on the PI. ~~The outputs column's "one mailbox file" is to be corrected in the next delta.~~ Done by RC-D-006.
Note (2026-10-31, integrator): notice sent by Simone 2026-10-31 as issue simonepaciphd/g3o_validation#3 (assigned to Ludovico Marini; body = the notice text of `planning/handoffs/validation-notice.md`, PR #141) and by Simone's email to Ludovico (Simone, chat: "email sent to ludovico"). Status stays in-progress until his reply (acknowledgement plus locked-input statement, 2 b).
Progress (2026-10-30, integrator): draft at `planning/handoffs/validation-notice.md` (not sent); waiting for PI approval of the text and the recipient/channel choice.
Type: integrate
Priority: required
Spec refs: N-002, C-007, D-001
Decision refs: DEC-013

#### Objective
The G3O validation plan's integrator (`C:/Users/spaci/repos/g3o_validation/planning/`, BL-001) receives a notice that this plan changes the output contract, naming the codebook release label (RC-D-002 N31, C3 a; extract v2.7 / validate v1.5 are recorded in the setup record), with timing against deployment, so its contract-pinned comparison inputs (its SRC-12) can be assessed by that plan (PF-020).

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| Contract v2.7 labels and scope | T-010 | PI-signed | stop |
| Validation plan governance | RS-033, `C:/Users/spaci/repos/g3o_validation/planning/` (SPEC builder-v004.3, PLAN plan-v001, Baseline-Lock-2026-10-27.json) | read-only | report, send notice anyway |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Notice | `C:/Users/spaci/repos/G3O/planning/handoffs/validation-notice.md`† | validation plan integrator | Labels, timing, statement that this plan does not edit the validation plan |
| Message | coord mailbox message to the validation plan's integrator | validation plan integrator | Links the notice |

#### Execution resources
- Persona/role: integrator
- Tools/connectors: Read; coord mailbox write
- Skills/protocols: `coord/SPEC.md` mailbox schema
- Working directory/environment: `C:/Users/spaci/repos/G3O/planning/`

#### Dependencies
- Requires: T-010
- Enables: T-071
- Can run with: T-002, T-012, T-014, T-016, T-040, T-063 (W2)
- Researcher gates: PI approves the notice text

#### Ownership and collision control
- Read scope: validation plan files (read-only)
- Write claim: `planning/handoffs/validation-notice.md`†; GitHub issue `simonepaciphd/g3o_validation#3` plus Simone's e-mail (DP-063; RC-D-006)
- Shared surfaces: none (never edits the validation plan's files)

#### Procedure boundary
- Included: notice and message
- Excluded: any change to the validation plan (its integrator decides)
- Fixed decisions: N-002 (validation is a separate plan), DEC-013 a

#### Spec-change reporting
- Spec version: SPEC.md v001.4 → Stage 6 locked version
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: the validation plan states that the contract change breaks a locked input
- Stop boundary: T-071
- Safe continuation: all other cards
- Forbidden: editing `SPEC.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: notice names both version labels and the deployment timing
- Independent review: PI approves text
- Failure/rollback: n/a

#### Decision points
- DP-063: Send the notice by coord mailbox to the validation plan's integrator or by email via Simone
  - Default: coord mailbox message plus the notice file
  - Recommendation: coord mailbox — both plans run on this machine and the validation plan's integrator reads its mailbox

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
PI-approved notice delivered; receipt or reply recorded.

#### Chunking trigger
none

### T-062 — Send the D-009 delta to the AI-text-detection lane (RC-D-002 C, N29)

Status: pending
Progress (2026-11-25, integrator; RC-D-048, RC-D-049): items on the AI-text list whose hash moves from r17 to r18: re-run on `16bc4be`: 22 of the 27 items on the AI-text list move; 3 of them change slot text (`core.source_publication_date`, `core.support_status`, `core.supporting_text`), the others lose history keys only (layer 1); `text.ai_text_score`, `text.detector_provenance`, `text.document_classification`, `text.genai_era_cutoff`, `text.sampling_design` do not move. Hashes in the lock record's `item_hashes_moved` (RULINGS-1124 s31, flag 10). On the v2 candidate none moved (`notices-and-s1c/PROVENANCE.md`, on `cd183f0`).
Progress (2026-11-21, integrator; RC-D-045 D6 a): `text.published_text_ai_use/rules/1` changes by one phrase in r17 ("the main GenAI verdict" becomes "the main AI verdict"), and the three title-rule items are on the AI-text list; the text-detection plan's integrator is notified by GitHub issue plus the PI's e-mail, after signature.
Type: integrate
Priority: required
Spec refs: D-009, C-007
Decision refs: none (RC-D-002 C, C6 b, Q1, Q5)

#### Objective
Sibling of T-060 for the AI-text-detection lane. After v2.7 deploys (C6 b), the AI-text-detection owner receives a delta, drafted per SPEC D-009 (schedule row 36), that moves the AI-text pipeline from its vendored `g3o/common/contract.py` to a pinned codebook release. It targets the cue SPEC (LOCKED v1.3) and the PI pilot spec (Q5). It is drafted, not sent, until the PI approves (Q1).

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| Codebook release | T-010, T-013 | signed, deployed | stop |
| Deployed v2.7 | T-071 | deployed | stop |
| AI-text repo, cue SPEC, PS v1 | RS-038 | read-only | stop |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Delta | `C:/Users/spaci/repos/G3O/planning/handoffs/D-009-ai-text-delta.md`† | AI-text-detection owner | every D-009 item; release pin; timing |
| Delivery | channel chosen by the PI | AI-text-detection owner | acceptance recorded |

#### Execution resources
- Persona/role: integrator
- Tools/connectors: Read; external message gated on the PI
- Skills/protocols: none beyond this card
- Working directory/environment: `C:/Users/spaci/repos/G3O/planning/`

#### Dependencies
- Requires: T-071
- Enables: none
- Can run with: T-075 (W18)
- Researcher gates: PI approves delta text; sending is external

#### Ownership and collision control
- Read scope: AI-text repo (read-only), the codebook
- Write claim: `planning/handoffs/D-009-ai-text-delta.md`†
- Shared surfaces: none (never edits AI-text files)

#### Procedure boundary
- Included: delta and delivery
- Excluded: AI-text code and plan files
- Fixed decisions: C6 b (after v2.7 deploys); Q1 (drafted, not sent); Q5 (targets)

#### Spec-change reporting
- Spec version: SPEC v001.6 (RC-D-002)
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: the AI-text plan has no integrator or locked plan to receive the delta (RC-D-002 C, open)
- Stop boundary: this card
- Safe continuation: all else
- Forbidden: editing `SPEC.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: the delta covers every D-009 item
- Independent review: PI approves text
- Failure/rollback: n/a

#### Decision points
none

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
PI-approved delta delivered; acceptance recorded in the delta file.

#### Chunking trigger
none

### T-063 — Send the calendar-conversion heads-up to the multilingual subproject (RC-D-002 L, N23)

Status: superseded
Note (2026-11-05, integrator): superseded by RC-D-020 (PI chat "3 b"): the heads-up is not sent; T-064 built the conversion rule in-plan and the subproject is frozen. The draft stays as history.
Note (2026-10-30, integrator): draft ready in `planning/handoffs/` (not sent); the recipient and channel choice (DP-063) is carried to the successor launch card `coord/launch/2026-10-31/5-g3o-reclass-cost-packet.txt`. Sending is gated on the PI.
Note (2026-10-31, integrator): PI ruling in chat: Simone reviews the subproject and contacts Litong herself by email ("agents should work through git issues/PRs, humans email"); scoping questions listed (5 a); request kept to the three year items (7 a); target date left to Simone. Draft updated to the re-signed hash `f0b1348c…`. Held with Simone; not sent.
Progress (2026-10-30, integrator): draft at `planning/handoffs/D-010-multilingual-heads-up.md` (not sent); waiting for PI approval of the text and the recipient/channel choice.
Type: integrate
Priority: required
Spec refs: D-010
Decision refs: none (RC-D-002 L, procedural; Q1)

#### Objective
The multilingual subproject (`subprojects/multilingual-pipeline/`, RS-040) receives a heads-up asking for the calendar and fiscal-year conversion rule the year method needs (r2#50), and noting that language coverage is its shared item and the language-barrier flag is dropped (r2#39, P16a). Drafted, not sent, until the PI approves (Q1).

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| Year method and language items | codebook, T-010 | settled | stop |
| Multilingual subproject files | RS-040 | read-only | report |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Heads-up | `C:/Users/spaci/repos/G3O/planning/handoffs/D-010-multilingual-heads-up.md`† | multilingual subproject | the rule requested, the items it serves, timing against T-011 |
| Delivery | channel chosen by the PI | multilingual subproject | reply recorded |

#### Execution resources
- Persona/role: integrator
- Tools/connectors: Read; external message gated on the PI
- Skills/protocols: the subproject's `CLAUDE.md` / `AGENTS.md` (read-only)
- Working directory/environment: `C:/Users/spaci/repos/G3O/planning/`

#### Dependencies
- Requires: T-010
- Enables: none (the rule it asks for is an input to T-011)
- Can run with: T-002, T-012, T-014, T-016, T-040, T-061 (W2)
- Researcher gates: PI approves the text; sending is external

#### Ownership and collision control
- Read scope: subproject files (read-only)
- Write claim: `planning/handoffs/D-010-multilingual-heads-up.md`†
- Shared surfaces: none (never edits the subproject's files)

#### Procedure boundary
- Included: heads-up and delivery
- Excluded: writing the conversion rule (the subproject owns it)
- Fixed decisions: RC-D-002 L (deliverable plus handoff); Q1

#### Spec-change reporting
- Spec version: SPEC v001.6 (RC-D-002)
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: the subproject cannot supply the rule before T-011
- Stop boundary: the year-candidate questions in T-011
- Safe continuation: all else
- Forbidden: editing `SPEC.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: the heads-up names every item that needs the rule
- Independent review: PI approves text
- Failure/rollback: n/a

#### Decision points
none

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
PI-approved heads-up delivered; reply recorded.

#### Chunking trigger
none

### T-064 — Build the calendar and fiscal-year conversion for year candidates (RC-D-015 Q3 b, RC-D-016)

Status: complete
Progress (2026-11-08, integrator; RC-D-022): F-1 b: "FY 2014-15 to 2019-20" and "2014-15 to 2019-20" give 2014, 2015, 2019, 2020; a chain "2010-2012-2014" gives every year. Code fix on `orch1108/a-wording`. Status stays complete (follow-up, as the b3 follow-up).
Progress (2026-11-05, integrator; RC-D-021): R-2 a ("2010-15" gives no range); R-3 b (the 1900-2099 bound applies to each range end on its own); R-4 a ("FY 2014/15-2019/20" gives 2014, 2015, 2019, 2020). Fixes, with C-1, C-3, C-4 and W-05-P3, on branch `orch1107/f-years`.
Progress (2026-11-05, integrator): done condition met — tests pass (PRs #167, #173, #177), coverage note `spikes/SPIKE-T064.md` written from the full local run (integrator review appended), rulings implemented. Marked complete by the integrator. Follow-up: two-digit end years follow the signed r13 pivot (r13-Q2 a) on `orch1106/b3-t064`. PI 2026-11-05 "b3-1 a b3-2 b": a two-digit end year that comes out before its start is kept ("FY 2024-06" gives 2024 and 2006); the pivot sentence reads CE two-digit years only, so a two-digit Buddhist Era end year keeps its start year's BE century ("B.E. 2566/67" gives 2023, 2024). No codebook change. Independent review T-031 still due.
Progress (2026-11-05, integrator; RC-D-019): C2 b (one-year labels and single era years in 1900-2099) and rule ids on sources merged via PR #173 (fbd3189); B1 c two-digit pivot (from (current year mod 100) + 25 through 99 read 19xx, reference year recorded) on `orch1106/b2-t064`. Coverage scan ran locally (PI "1a"; peak 326 MB): rerun on the C2 b code feeds `SPIKE-T064.md`.
Progress (2026-11-05, integrator): `g3o/extract/years.py` and `tests/test_years_v27.py` merged in PR #167 (cda6df1); RC-D-018 D1-D9 implemented. Open: the coverage note `SPIKE-T064.md` (run over RS-008/RS-009 page text); it needs more memory than the laptop has, so it runs on a GCP VM (PI 2026-11-05).
Type: build
Priority: critical-path
Spec refs: C16 year method (r2#50); D-010 (owner superseded by RC-D-016)
Decision refs: RC-D-015 Q3 b, RC-D-016, RC-D-017 (9a-e); reverses the RC-D-012 deferral

#### Objective
A deterministic module that turns year expressions written in another calendar, or as a fiscal year, into candidate Gregorian years for the year items, so the signed candidate-then-classifier method has the right candidates on non-Gregorian and fiscal-year pages. Scope as ruled (RC-D-017, widened by RC-D-018): fiscal-year labels in any language (table A markers count like "FY"), the Japanese era written with the era name, the Buddhist Era with its marker (CE = BE − 543) and the ROC calendar (民國), and years in any Unicode decimal digits; a label naming two calendar years yields both, a one-year label yields that year ("3 a"); a year range yields both written end years with the window lifted to 1900–2099 for range ends, unless a numbering word comes just before it; English "to", "through", "until" join a range; keyed on the written form alone, never the country; all three year items, including `year_announced`. Not converted: era abbreviations (R6, H30), Hijri, Solar Hijri. The literal four-digit 2015–2030 rule for standalone years, the no-publication-year-fallback rule and the earliest-year rule across chunks are unchanged.

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| Year items and signed rules | codebook r11 (r12 once signed) | signed | stop |
| PI rulings DP-064a-e | RC-D-017 | ruled 2026-11-04 | — |
| Real pages with fiscal-year labels | RS-008, RS-009 (read-only); T-040 fixture pool | — | report gap; synthetic tests only |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Conversion module | `g3o/extract/years.py`† (new), on branch `reclass/t064-calendar`† | T-024 (deterministic year extraction), T-011 (dynamic year choice sets) | pure function: text → list of (Gregorian year, source span, source form, rule id); deterministic; no network; every candidate keeps its verbatim source text |
| Tests | `tests/test_years_v27.py`† | CI | one positive and one negative case per fiscal-year form; range and tie behaviour |
| Coverage note | `.../spikes/SPIKE-T064.md`† | PI, T-041 report | fiscal-year forms handled; counts found on RS-008/RS-009 pages; years in calendars still out of scope (counted, not converted) |

#### Execution resources
- Persona/role: engineer (lane eng-c)
- Tools/connectors: Python, pytest (no paid calls)
- Working directory/environment: lane worktree from `origin/main` (never the shared checkout)

#### Dependencies
- Requires: T-010 (signed year rules; r12 carries the amended year-rule text)
- Enables: T-024, T-011 (year choice sets)
- Can run with: T-003, T-022, T-025
- Researcher gates: push gate

#### Ownership and collision control
- Read scope: codebook, RS-008/RS-009, T-040 fixtures
- Write claim: `g3o/extract/years.py`, `tests/test_years_v27.py`, `SPIKE-T064*`
- Shared surfaces: T-024 calls the module read-only

#### Procedure boundary
- Included: detection of fiscal-year labels, the listed calendars, Unicode digits and year ranges, and conversion into candidate years
- Excluded: choosing among candidates (the jev classifier, T-023); the multilingual subproject (frozen, PI 2026-11-04); any change to the literal-year rule
- Fixed decisions: no publication-year fallback; earliest chosen year across chunks

#### Spec-change reporting
- Report to: integrator. Report when: a fiscal-year form cannot be mapped to calendar years from the written form alone
- Forbidden: editing `SPEC.md`, `RESOURCES.md`, `PLAN.md`, `CHANGELOG.md`

#### Verification and review
- Self-check: tests above; a run over RS-008/RS-009 page text listing every converted candidate with its source span
- Independent review: T-031
- Acceptance tests: none added (DP-064e: no fixtures); the F6 c "calendar years untested" line in the T-041 report stays

#### Decision points (ruled, RC-D-017, chat 2026-11-04)
- DP-064a: forms in scope. Ruled "9aiii": fiscal-year labels only; **reversed** by RC-D-018 "9 b", "2b" and "4-10 all as rec" (see Objective)
- DP-064b: two-year fiscal years. Ruled "biii": both calendar years are candidates when the label names two years; a one-year label (e.g. "FY2025") gives that year only ("3 a")
- DP-064c: rule key. Ruled "ciii": the written form alone
- DP-064d: items. Ruled "dii": all three year items
- DP-064e: fixtures. Ruled "eii": none; F6 c stands

#### Return report
Changed files; verification results; failures; blockers; unresolved decisions; proposed status. Sent to the integrator, who alone marks `complete`.

#### Done condition
Tests pass; coverage note written; PI rulings implemented as ruled.

### T-065 — Route binary documents fetched as HTML to a document extractor (F4 follow-up)

Status: complete
Progress (2026-11-08, integrator; status sync): complete. Done condition met: `test_scrape_binary_route` 25 and `test_f4_readability` 7 pass on `main` `3f077de`; DP-065a and DP-065b ruled (RC-D-018); merged PR #170. T-031 review open.
Progress (2026-11-05, integrator; RC-D-019): built and merged PR #170 (2ca5ec4); binary markers kept as the F4 spike set (A a). Write claim includes `g3o/scrape/readability.py` (procedural, accepted). Open: T-031 review.
Progress (2026-11-05, integrator): card placed from the RC-D-018 appendix (approved 2026-11-05); build started on a lane branch from `origin/main` 9f6dd74.
Type: build
Priority: required
Spec refs: R-015 (F4 c), R-035
Decision refs: RC-D-015 F4 c; RC-D-017 "5 b", "6 a"; RC-D-018 "1 c" and the droplet bytes finding

#### Objective
Stop storing PDF and DOCX files as garbled "HTML" text. Today the scraper routes a response to the PDF extractor only when the URL ends in `.pdf` or the Content-Type header contains `pdf` (`g3o/scrape/fetcher.py` `scrape_url`, deterministic path); the unlocker path checks the URL suffix only. There is no content sniffing and no DOCX extractor. On the stored corpus about 287 unique texts are raw PDF/DOCX bytes decoded as text (`agent-workspace/2026-11-05-v27-orch/lane-a/SPIKE-F4-readability.md`), and the fetched bytes are not kept anywhere (droplet check, RC-D-018), so these pages can only become `not_assessable`. The fix makes future fetches extract their text.

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| Scraper | `g3o/scrape/fetcher.py`, `g3o/scrape/pdf.py`, `g3o/scrape/render.py` on `origin/main` | current | stop |
| F4 readability evidence | `lane-a/SPIKE-F4-readability.md`, `.csv` | 2026-11-04 | report |
| R-015 readability rule | SPEC v001.19 + RC-D-018 | letter cut < 10% plus binary markers | stop |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Content sniffing | `g3o/scrape/fetcher.py`† on branch `reclass/t065-binary-route`† | Stage 4 scrape, T-041 | magic-byte check (`%PDF-`, ZIP/OOXML `PK\x03\x04` + `word/`) before HTML parsing, on both the deterministic and unlocker paths; a sniffed PDF goes to `pdf_mod.extract_text` with `content_type = "pdf"` |
| DOCX extraction | new `g3o/scrape/docx.py`† or DP-065a alternative | as above | text from `word/document.xml`; no network |
| Readability check | the R-015 `not_assessable` check (binary markers or letters < 10%) | Stage 5, T-041 report | applied after extraction; failure reason recorded |
| Tests | `tests/test_scrape_binary_route.py`† | CI | a PDF served as `text/html` without a `.pdf` suffix; a DOCX likewise; a real HTML page unaffected; cache record shape unchanged (`RenderedPage`, `extra="forbid"`) |

#### Execution resources
- Persona/role: engineer (lane eng-a)
- Tools/connectors: Python, pytest (no paid calls, no fetching in tests: fixtures are synthetic bytes)
- Working directory/environment: lane worktree from `origin/main`

#### Dependencies
- Requires: T-014 (complete)
- Enables: T-041, T-043, T-044 (fewer `not_assessable` pages on new fetches)
- Can run with: T-022, T-024, T-064
- Researcher gates: DP-065a/b; push gate

#### Ownership and collision control
- Write claim: `g3o/scrape/fetcher.py` (routing block only), `g3o/scrape/docx.py`†, `g3o/scrape/readability.py`†, the tests
- Shared surfaces: `fetcher.py` is the scraper; T-014 is complete, no other open card writes it

#### Procedure boundary
- Included: sniffing, routing, DOCX text, readability check placement
- Excluded: re-fetching pages already stored (new fetch scope, DP-065b); any change to the page-cache record shape
- Fixed decisions: R-015 as ruled (letters < 10% plus binary markers; no stored-bytes re-extraction exists)

#### Decision points (ruled, RC-D-018 item 9 "as rec", chat 2026-11-05)
- DP-065a: DOCX support — build a minimal standard-library extractor (`zipfile` + XML) or add a pinned dependency (e.g. `python-docx`). Ruled: a standard-library extractor (`zipfile` + XML), no new dependency
- DP-065b: the ~287 already-stored binary-as-text pages — leave them `not_assessable`, or authorize a re-fetch of those URLs through the fixed path (a separate run with its own gate). Ruled: they stay `not_assessable`; a re-fetch needs its own later gate

#### Verification and review
- Self-check: the tests above; run the F4 readability scan's binary flags on the fixture outputs
- Independent review: T-031
- Failure/rollback: branch

#### Return report
Changed files; verification results; failures; blockers; unresolved decisions; proposed status. Sent to the integrator, who alone marks `complete`.

#### Done condition
Tests pass; DP-065a and DP-065b ruled.

### T-066 — Cap Web Unlocker response bodies (streamed, 32 MB)

Status: complete (841830c cap and 4cc2deb B4 b billable bytes in `reclass/o1112-combined` @ 70e009b, merge dd3995c, green on Cloud Build 4c9ec385, on origin; on main with T-071; RC-D-041)
RC-D-025 (approved 2026-11-10; text `planning/deltas/RC-D-025.md`): new card.
Type: build
Priority: critical-path
Spec refs: R-074, D-002; RC-D-025 A5, B4
Decision refs: RC-D-025

#### Objective
Unlocker responses are read streamed and refused above `fetcher.MAX_RESPONSE_BYTES` (32 MB), as direct fetches are, before T-071. Candidate cause of the wave-5 out-of-memory crash (`r20261023T134656Z-be8a`, 2026-10-24); unproven. Over-cap billable bytes = the advertised Content-Length when present, else bytes read (B4 b).

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| Unlocker client | `g3o/scrape/unlocker.py` | main | stop |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Capped unlocker | `g3o/scrape/unlocker.py` (`_read_capped`, `RESPONSE_TOO_LARGE_ERROR`) | T-071, T-075, T-076 | stream=True; stop on first chunk over cap; response closed; under-cap gate unchanged |
| Tests | `tests/test_unlocker.py`, mock hunk of `tests/test_spend_all_apis.py` | CI | under/at/over cap, Content-Length refusal, brd error precedence, close |

#### Execution resources
- Persona/role: eng-a
- Tools/connectors: local only
- Skills/protocols: task-engineering-protocol
- Working directory/environment: `C:/Users/spaci/worktrees/G3O-b1110-unlocker`

#### Dependencies
- Requires: none
- Enables: T-071
- Can run with: none
- Researcher gates: push of the branch

#### Ownership and collision control
- Read scope: repo `main`; droplet where named
- Write claim: `g3o/scrape/unlocker.py`, `tests/test_unlocker.py`, the mock hunk of `tests/test_spend_all_apis.py`
- Shared surfaces: `main` — merge by integrator under PI approval

#### Procedure boundary
- Included: streamed cap, over-cap result, billable bytes per B4 b, tests
- Excluded: other fetch paths; memory profiling (T-075 smoke)
- Fixed decisions: RC-D-025 rulings (A3, A4, A5, B1 a, B4 b)

#### Spec-change reporting
- Spec version: SPEC.md v001.27
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: the cap needs a value other than the direct-fetch constant; billing semantics conflict with the spend monitor
- Stop boundary: this card's outputs
- Safe continuation: none
- Forbidden: editing `SPEC.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: scrape/unlocker/fetcher tests pass (`-m "not network"`)
- Self-check: ruff clean
- Self-check: over-cap billable bytes follow B4 b
- Independent review: integrator
- Failure/rollback: stop the run or revert the branch; archive by the preserving route

#### Decision points
none

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
Tests pass on the branch; B4 b applied; merged before T-071.

#### Chunking trigger
none

### T-071 — Deploy v2.7 pipeline to the droplet

Status: complete
RC-D-025: also requires T-066 (unlocker cap); enables T-075 (wave 6), which runs before T-070.
Progress (2026-11-17, integrator; RC-D-038 138 a, Q153 a, Q182 a): T-031 (code review) and T-060 (D-008) are not blocking for T-071; they run post-hoc (T-031 before T-072, T-060 before T-095; Q210 b). T-055 is not an input: T-071 can deploy before T-055 and waves 6/7 run unloaded; T-055 gates only the ingest of wave 6/7 results and T-074. Before the merge the PI changes main's required checks to `test (3.12)`, `coverage`, `wheel-install` (`strict` unchanged).
Progress (2026-11-18, integrator; RC-D-042): main 1001194 (PR #198; g3o-api PR #66 0566e43) deployed to g3o-run-01 2026-11-18T00:24Z; post-deploy RESULT: ALL PASS. Record: agent-workspace/2026-10-27-reclass-plan/deploy/DEPLOY.md.
Progress (2026-11-21, integrator; RC-D-045): a later deploy of the combined head (recall-fix candidate 3c441e6 plus the r17 code line) moves the package hash, the instrument id and every journal key; landing and deploy are owner-run and are not granted by the lock. Status unchanged.
Progress (2026-11-25, integrator; RC-D-047 to RC-D-051): a further deploy of the landing head of RC-D-047 to RC-D-051; owner-run, not granted by the lock.
Type: operate
Priority: critical-path
Spec refs: D-002, R-070 (freeze = deploy date)
Decision refs: DEC-020, DEC-021

#### Objective
the integration line (`reclass/o1116-night` since 2026-11-16, built on `reclass/o1112-combined` @ 70e009b; it replaces `reclass/v2.7` as the integration branch; head sha recorded at the merge) merged to `main` (PR + approving review) and the droplet checkout at the merge sha, with keys/optional features and free disk verified, deployed only after wave 5 (`r20261023T134656Z-be8a`) is published on the site (PF-008).

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| Code review | T-031 | criticals closed | post-hoc (RC-D-038 138 a); not an input |
| Procurement acceptance | T-060 | accepted | post-hoc (RC-D-038 138 a); not an input |
| Validation notice | T-061 | delivered | stop |
| Wave-5 publication | site / API | published | wait |
| Unlocker cap | T-066 | merged | stop |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Droplet checkout | `/home/g3o/...` checkout at merge sha | T-070, T-072 | sha recorded |
| Deploy record | `H:/My Drive/Research/G3O/agent-workspace/2026-10-27-reclass-plan/deploy/DEPLOY.md`† | integrator | sha, config/key check, free disk (PF-017) |

#### Execution resources
- Persona/role: eng-a
- Tools/connectors: SSH (`id_ed25519_g3o`, PI authorisation); `gh`
- Skills/protocols: memory g3o-prod-checkout-drifts-silently; g3o-merge-requires-approving-review
- Working directory/environment: droplet; merge prepared from `C:/Users/spaci/worktrees/G3O-eng-a/`†, never the shared checkout

#### Dependencies
- Requires: T-061, T-066 (T-031 and T-060 post-hoc, RC-D-038 138 a; T-055 not an input, Q153 a; T-041 runs before the T-075 smoke, RC-D-040 Q183 a)
- Enables: T-062, T-070, T-075
- Can run with: none
- Researcher gates: PI approves merge and deploy; SSH authorisation; external gate — wave 5 published; before the merge the PI sets main's required checks to `test (3.12)`, `coverage`, `wheel-install` (Q182 a)

#### Ownership and collision control
- Read scope: the integration line (`reclass/o1116-night`), droplet
- Write claim: droplet checkout; deploy folder†
- Shared surfaces: `main` — merge by integrator under PI approval

#### Procedure boundary
- Included: merge, deploy, config and disk checks
- Excluded: runs (T-072, T-073)
- Fixed decisions: DEC-020, DEC-021

#### Spec-change reporting
- Spec version: SPEC.md v001.4 → Stage 6 locked version
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: deploy needs config not in SPEC; free disk below the T-001 estimate of the back-fill footprint
- Stop boundary: T-070
- Safe continuation: none
- Forbidden: editing `SPEC.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: `git rev-parse HEAD` on the droplet equals the merge sha
- Self-check: required keys and optional features present (unlocker etc.)
- Self-check: free disk vs projected footprint
- Self-check: the droplet runs Python >= 3.12 (RC-D-034 ON-2 b was ruled on that condition); `uv.lock` regenerated for the `lingua-language-detector==2.2.0` pin and ruff `target-version` raised at landing (RC-D-034, 25; PI-run where network is needed)
- Independent review: integrator
- Failure/rollback: check out the previous sha

#### Decision points
none

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
Sha verified on the droplet; config and disk checks recorded.

#### Chunking trigger
none

### T-075 — Run first-sweep wave 6 under v2.7

Status: verified
Progress (2026-12-14, integrator; RULINGS-1214 s85): wave 6b verified. Remainder smoke `r20261211T002743Z-f4f3` (20; `run_completed` 2026-12-11T01:01:11Z) and remainder main `r20261211T152652Z-663d` (17,004; launched 2026-12-11 15:27Z, `run_completed` 2026-12-12T20:47:50Z; instrument `37dd32ee…f96a`, code `27795eb`, no_batch, workers per-page 4 / input 3) both ended; `verify-wave6b-rem.sh` read 2026-12-14: TERMINAL OK; each of the 92,000 frame institutions finished in exactly one run (`3e10` 74,956, remainder main 17,004, remainder smoke 20, `b35a` 20); remainder main 0 `jev_request_failed` (NUL-text included), 0 `transient_api_hold`, Stage 6 15,582 in and out, 375 per-page holds (359 `row_value_refused`, 13 `oversize_page`, 2 `activity_rounds`, 1 `extract_response_failed`), `final_status` NO_EVIDENCE_FOUND 15,656, PROCESSING_FAILED 1,288, EVIDENCE_FOUND 60 (operational counts, not a prevalence estimate); memory peak 3,979 MB, swap peak 761 MB. Spend recorded against the envelope (cost reports and priced v2.7 parts): `3e10` Stage 6 $8.87; remainder smoke $1.62; remainder main $63.79 (Stages 1–4 $7.89, per-page $55.30, Stage 6 $0.60); recorded total $2,598.34 (waves 6 and 6b: $732.39), remaining $901.66 on the recorded basis; not on the reports: unlocker estimate $242–349 for waves 6 and 6b (remainder main 13,382 fetches, $51–59; no invoice figure, s79), which with the recomputed base leaves about $481–625. No DB ingest (138 a). Still owed under this card's done condition: the archive by the preserving route; the PI ruled the card closed as verified (s85). Detail: `agent-workspace/2026-11-21-integrator/SPEND-wave6b-1214.md`.
Progress (2026-12-11, integrator; RULINGS-1209 s57–s75, RULINGS-1210 s76–s78, RC-D-053): run `r20261128T233244Z-3e10` failed three times (12-01 400 prompt too long; 12-05 529; 12-08 connection error) and was closed out on `36f2c79` before RC-D-053 was deployed: 16,992 hand-over holds, resume 3 ended `run_completed` 2026-12-10T22:02:31Z (per-page live requests 0; Stage 6 18,061 in, 18,044 out, 17 held and accepted as held, s76; `final_status` NO_EVIDENCE_FOUND 70,613, PROCESSING_FAILED 20,801, EVIDENCE_FOUND 566, operational counts, not a prevalence estimate; spend Stages 1–4 $47.03, per-page $186.87, Stage 6 $8.87), its 974 other holds staying there; PR #207 merged 2026-12-09 (`27795eb`) and deployed 2026-12-11T00:09:43Z, after the close-out verified; the remainder (17,024 institutions), not yet started, runs on the RC-D-053 instrument `37dd32ee…f96a` (runtime file `v27-runtime-wave6b-rem.json` 9804cb6c…ca63, confirmed s78) after a paid 20-institution smoke, so wave 6b spans two instruments (`c9c10d1c…2b1d` and the new one; boundary in `classification.tsv` `finished_in`); Stages 1–4 re-paid for the remainder; of the 32 hand-held at resume1 (record correction: 25 recorded as held at the stop, 7 not reached, selection rule unrecorded) only those where the 900,000-character limit fires are held `oversize_page`, the rest are coded; in the remainder a NUL-text `jev_request_failed` is recorded, not a stop (s77); the remainder must start by 2026-12-27.
RC-D-025 (approved 2026-11-10; text `planning/deltas/RC-D-025.md`): new card.
Progress (2026-11-28, integrator; RULINGS-1128 s46–s53): wave-6 run `r20261125T222611Z-cd97` crashed 2026-11-28 (chrome overflow), was resumed with 76 institutions held, and was stopped at 22:01:59Z; wave 6 is re-run as wave 6b on instrument `c9c10d1c58ca2b31847a362caee8861e9090b9fbbfa6590b93a7427bde262b1d` (RC-D-052, landed at `36f2c79`) over all 36,087 wave-6 institutions with pages (s53 F-b).
Progress (2026-11-28, integrator; RC-D-052): the 76 institutions held 2026-11-28 (RULINGS-1128 s47) stay held on the wave-6 instrument; releasing them needs a run on the RC-D-052 instrument (not part of this delta).
Progress (2026-11-25, integrator; RC-D-048, RC-D-049, RC-D-050, RC-D-051): a wave-6 run binds codebook r18 (`64a8a2d808a3eb6c4583d7c65d1a9068e557785fdb17ed11e7ffd99e4ebe7dc5`) and the instrument of the v001.34 lock record (instrument id `1657cfad3d6416fde3b7da5d78bb479c04ad0f33538bb3098f464ae0505952b7`); this supersedes "codebook r17 and the v001.32 instrument pins" in the line below. The runtime file is the one whose `approval_reference` the PI confirmed for that lock (sha256 `8e49b2f7452e9ef079fec4d504754d4bbb4d9babc0a855525559185fde7ffe3f`); the operator states that sha256 at prep, and prep must not accept the r17 or r16 file. The wave scripts are re-pinned to the merge sha [AFTER-LANDING: merge commit]. The smoke projection comes from a smoke on this instrument: more passages resolve and more observations count as supported, so more requests per institution are expected than any earlier figure shows (review L2; reasoned, not measured); the cleaned codebook also changes request texts (the two extractor system prompts (item-hash lines out; P6, P7) and 12 activity classifier requests, reused by Stage 6 pooling (P1 to P5); X35, Stage 6 quote, page and institution texts unchanged). A run started under r17 cannot resume under this instrument (L3). The wave-6 and wave-7 smokes count against the $3,500 envelope (integrator's note of 2026-11-22, section 11 (ii), confirmed by the PI's "all confirmed", section 12); the fixture runs, the calibration study, C2, the re-draw recording, the main paid check (c2clean) and the overnight check c2o1124 do not (the re-draw and c2clean named by RULINGS-1124 s32 A5; c2o1124 the integrator's reading under the same rule) (PI, section 9 item 4, "nothing we do here counts, just the waves themselves"; the list is the integrator's reading).
Progress (2026-11-25, integrator; RC-D-051): from v001.34 URL triage keeps pages likely to hold evidence of any AI at the institution, not generative AI only; discovery, the official-site prompt and the eligibility screen are unchanged (still worded for generative AI). This supersedes "URL triage" in the RC-D-045 line below. More pages per institution are expected to pass triage (size not measured; estimate in `deltas/RC-D-051.md`), so the smoke projection on this instrument is the first cost figure for it.
Progress (2026-11-25, integrator; RC-D-047): the fixture evidence the PI reads before the smoke is the T-044 report (the r17 fixture set on the deployed instrument), not T-041's (r16). T-044 runs after the landing of RC-D-048 to RC-D-051 is deployed, so the smoke and the fixture run share one instrument.` RC-D-048 to RC-D-051 add lines at the same place (`LOCK-AND-NOTICES.md` section 3). Order, top to bottom: the line of `LOCK-AND-NOTICES.md
Progress (2026-11-21, integrator; RC-D-045 S1 c): a wave-6 run binds codebook r17 and the v001.32 instrument pins. Discovery, URL triage, the official-site prompt and the eligibility screen still search for generative AI (decided after C2), so results describe AI adoption among pages found by a generative-AI search.
Progress (2026-11-17, integrator; RC-D-041 Q199.1 a, Q199.2 a): batch results stay in memory, and the batch journal size is measured on the first `mix` batch of the wave-6 main run (Q212 a; the smoke runs live under 143 a); X35 stays unpriced in the seed-only projection and is taken from the smoke telemetry projection.
Type: operate
Priority: critical-path
Spec refs: R-055, R-056, R-070; RC-D-001 C; RC-D-025 A3, A4, B1; RC-D-048, RC-D-049, RC-D-050, RC-D-051
Decision refs: RC-D-025

#### Objective
Wave 6 of the first sweep runs as an ordinary v2.7 run right after T-071 and before T-070/T-072 (RC-D-025 A3, option 1). Cost gate per B1 a: project per-92k-wave cost from this card's own 20-institution smoke and check it against the remaining $3,500 final-push envelope (recorded spend on the recompute basis, with the cost report's Unlocker undercount corrected; Q176 b), after the wave-5 resume spend is recorded; stop when the envelope is reached (A4). If the projection exceeds the remaining envelope, wave 6 runs in full and wave 7 is shrunk or deferred (RC-D-038 144 a). The runtime CAP stays $750 and bounds Stages 1-4 only; the v2.7 stages are bounded by the PI's cost-gate approval on the smoke projection, and the operator re-reads the journals at completion (`verify-wave27.sh`) (Q179 a). The 20-institution smoke runs live (`no_batch`); the main run uses `mix` if Cloud Build is green (143 a). Results stay in run directories and archives; no DB ingest until T-055 lands (138 a, Q153 a).

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| Deployed v2.7 | T-071 | sha verified on the droplet | stop |
| T-044 fixture run (r17 set, new-run path, X35 agreement; RC-D-047) | T-044 | run done on the instrument the smoke will use and report filed; the PI reads it before approving the smoke's paid command (Q183 a, Q209 a) | stop before the smoke |
| Instrument | joint lock record of RC-D-047 to RC-D-051 | the droplet's bound instrument id equals the record's | stop |
| Runtime file | droplet; text confirmed by the PI | sha256 equals the record's; copied under the name the wave scripts read | stop |
| Never-run pool | sweeps + attempts + every run manifest + prior frames (memory previously-sampled-needs-manifests) | complete union | stop |
| Wave-5 resume spend | Simone (owed) | recorded | stop before the cost gate |
| Wave window | T-097 | open for the start date | wait |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Wave-6 frame | master build `mb-2026-10-30` (Q180 a), copied to the droplet if needed and registered in `g3o.frames` with `register_frame.py` (dry run, then `--apply` as a separate PI-approved DB write; memory new-master-build-needs-frame) | run | frame id recorded |
| Smoke + projection | run dir; projection note in the deploy folder† | PI cost gate | 20 institutions, e2e GREEN, per-92k projection (Serper, TypeSafe, Anthropic Batch, unlocker, wall time, peak memory) |
| Main run + verify | run dir; `verify-wave.sh` output | T-076; the site only after the T-055 ingest (138 a) | zero `jev_request_failed`, spend recomputed, memory peak vs 6.5 GB swap stop |
| Archive | preserving route | T-096 | archived |

#### Execution resources
- Persona/role: eng-a
- Tools/connectors: SSH (`id_ed25519_g3o`, PI authorisation)
- Skills/protocols: memories g3o-prod-checkout-drifts-silently, g3o-wave-window-gates-visibility, previously-sampled-needs-manifests, serper-count-live-queries-not-persisted
- Working directory/environment: droplet; scripts `agent-workspace/2026-10-17-final-push/{prep,submit,verify,resume}-wave.sh` re-pinned to the T-071 merge sha; projection seeds read from a Drive-side JSON via `G3O_DRIVE_ROOT`, the public repo holds the model only (Q177 a)

#### Dependencies
- Requires: T-044, T-071 (T-044 runs first, the 20-institution smoke right after; 138 a, Q183 a; RC-D-047)
- Enables: T-076
- Can run with: none
- Researcher gates: PI approves the cost estimate and runs the paid command via `! <command>` (red line 4); SSH authorisation; Serper balance check; T-097 wave-window check

#### Ownership and collision control
- Read scope: repo `main`; droplet where named
- Write claim: wave-6 frame, run dir and archive; re-pinned wave scripts†
- Shared surfaces: `main` — merge by integrator under PI approval

#### Procedure boundary
- Included: frame rebuild, script re-pin, smoke, cost gate, main run, verify, archive
- Excluded: back-fill (T-070..T-074); wave 7 (T-076)
- Fixed decisions: RC-D-025 rulings (A3, A4, A5, B1 a, B4 b)

#### Spec-change reporting
- Spec version: SPEC.md v001.27
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: projection exceeds the remaining envelope; memory peak near the swap stop; e2e not GREEN
- Stop boundary: this card's outputs
- Safe continuation: none
- Forbidden: editing `SPEC.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: scripts pinned to the T-071 merge sha
- Self-check: smoke e2e GREEN and projection recorded before the main run
- Self-check: verify-wave.sh clean; memory peak recorded
- Independent review: integrator
- Failure/rollback: stop the run or revert the branch; archive by the preserving route

#### Decision points
none

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
Wave 6 verified, spend recorded against the envelope, archived.

#### Chunking trigger
none

### T-076 — Run first-sweep wave 7 under v2.7

Status: verified
Progress (2027-01-01, integrator; PI chat "yes write it all"): verified with spend recorded; the archive under the done condition is still owed (as for T-075). The main `r20261215T120413Z-2a3d` stopped 2026-12-17 on a rotated API key, was resumed 2026-12-22 by the PI (second resume, cap 750) and reached `run_completed` 2026-12-27T10:03:07Z. `verify-wave7.sh` read 2027-01-01: TERMINAL OK; frame and manifest equal (92,002); instrument `37dd32ee…f96a`, code `27795eb`; 0 transient holds; no DB ingest (138 a). Operational counts, not a prevalence estimate: 86,694 NO_EVIDENCE_FOUND, 684 EVIDENCE_FOUND, 4,624 PROCESSING_FAILED. Per-page holds on 1,241 institutions, 1,199 of them `row_value_refused` (mostly the source title); 25 `oversize_page`; 19 `jev_request_failed`, all the NUL-text refusal (recorded, not a stop, s91). The outcome of institutions with an oversize or NUL-text page is still unruled. Recorded spend $642.88 (Stages 1-4 $421.26, per-page $211.51, Stage 6 $10.11), unlocker about $68-111 on top; $3,241.37 spent in all, $1,008.63 of $4,250 left on the recorded basis (`agent-workspace/2026-11-21-integrator/SPEND-wave7-0101.md`).
Progress (2026-12-15, integrator; RULINGS-1214 s94 to s108): disk room was made by archiving and pruning four past runs on the droplet (stopped wave 6 `cd97`, uploaded and checked by read-back the same day; `36e3`, `c0e5`, `0ccf`, already in the bucket, checked by read-back), after a back-fill page pack was built and verified against its sources (`/home/g3o/backfill-pack`, 34 runs, 49,694 institution folders, 1,116,962 files; 10 gaps acknowledged by name: four transfer owners with no stored pages and five institutions of the tarred run `33ae`); each prune ran behind its guard and keeps `manifest.json`, `events.jsonl`, reports, `final/` and `_orchestrator/`. Free disk 47 GB at launch. PI rulings of the day: v2.7 wave runs are outside the back-fill set (s99); the pack is deleted after the back-fill run (s100); the shared page cache is never pruned and `final/` CSVs stay beside the manifest (s96); free disk 30 GB is a warning and 5 GB the stop (s104). Cost gate (s94): N 92,002, cap $750 (Stages 1-4), `no_batch`, projection $1,085, remaining $1,231 on the unlocker-inclusive basis. Main `r20261215T120413Z-2a3d` submitted 2026-12-15T12:04Z (`run_launched` 12:06:47Z), code `27795eb`, runtime file 9804cb6c…ca63, workers per-page 4 / input 3, Serper balance before 951,416; the gate file and the submit were typed by the integrator on the PI's instruction "you run them" (s108), as were the `cd97` upload and the four prunes (s102, s103, s107). Recorded spend before the main: $2,598.49 (the smoke's $0.15 included). A watcher on the droplet pushes a phone alert on failure, a dead process, completion or low disk (s109). Wave 5 `be8a` is not archived yet. No DB ingest (138 a). At the end: `verify-wave7.sh`, spend recorded.
Progress (2026-12-14, integrator; RC-D-054; RULINGS-1214 s88 to s92): the envelope is $4,250; wave 7 runs in full on the RC-D-053 instrument `37dd32ee…f96a` with the runtime file `v27-runtime-wave6b-rem.json` (9804cb6c…ca63); a NUL-text `jev_request_failed` is recorded, not a stop. Prepared 2026-12-14 (free; `prep-wave7.sh 7 remainder`): main 92,002 (frame sha b83f388a…e339), smoke 20, seed 202610177, pool 92,022, Stages 1–4 preflight $612.65. Smoke `r20261214T171003Z-61c8` (the PI's line) `run_completed` 2026-12-14T17:14:42Z: 0 `jev_request_failed`, 0 transient holds, 0 `oversize_page`, 1 per-page hold, recorded spend $0.15 (recomputed $0.22–0.24). The main waits on the cost gate and on disk room on the droplet (36 GB free against the 30 GB stop).
Progress (2026-12-14, integrator; RULINGS-1214 s86, s88): T-075 is verified with its spend recorded, so the input block is lifted; the PI ruled that wave 7 runs in full and approved spend above the $3,500 envelope (no figure stated yet: the delta that changes R-070 and the cost gate's remaining figure wait for it). Preparation is free work; the smoke, the main run and any DB write stay the PI's own gated lines.
Progress (2026-12-11, integrator; RC-D-053): wave 7 runs on the RC-D-053 instrument `37dd32ee…f96a`, after the wave 6b remainder run is verified.
RC-D-025 (approved 2026-11-10; text `planning/deltas/RC-D-025.md`): new card.
Progress (2026-11-28, integrator; RC-D-052): lands with fc1dea0 and the speed fixes before wave 7; wave 7 runs on the new instrument `c9c10d1c58ca2b31847a362caee8861e9090b9fbbfa6590b93a7427bde262b1d`.
Progress (2026-11-25, integrator; RC-D-048 to RC-D-051): wave 7 binds the instrument in force at its start and records its id; unless a later delta changes it, that is the instrument of wave 6.
Type: operate
Priority: critical-path
Spec refs: R-055, R-056, R-070; RC-D-001 C; RC-D-025 A3, A4, B1
Decision refs: RC-D-025

#### Objective
Wave 7 runs after wave 6, before T-070/T-072. Cost gate: the T-072 per-92k figure if T-072 has run, otherwise T-075 actuals, against the remaining envelope ($4,250 from RC-D-054; $3,500 before); stop when reached (A4, B1 a). If the T-075 projection exceeds the remaining envelope, wave 7 is shrunk or deferred (RC-D-038 144 a). Results stay in run directories and archives; no DB ingest until T-055 lands (138 a, Q153 a).

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| Wave 6 | T-075 | verified, spend recorded | stop |
| Remaining envelope after wave 6 | T-075 spend recorded | covers the wave as run (in full, or shrunk under 144 a) | stop |
| Never-run pool | as T-075, plus the wave-6 manifest | complete union | stop |
| Wave window | T-097 | open for the start date | wait |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Wave-7 frame, run, verify, archive | as T-075 | site, T-070 | as T-075 |

#### Execution resources
- Persona/role: eng-a
- Tools/connectors: SSH (`id_ed25519_g3o`, PI authorisation)
- Skills/protocols: as T-075
- Working directory/environment: droplet; re-pinned wave scripts

#### Dependencies
- Requires: T-075
- Enables: T-070
- Can run with: none
- Researcher gates: PI approves the cost estimate and runs the paid command via `! <command>` (red line 4); SSH authorisation; Serper balance check; T-097 wave-window check

#### Ownership and collision control
- Read scope: repo `main`; droplet where named
- Write claim: wave-7 frame, run dir and archive†
- Shared surfaces: `main` — merge by integrator under PI approval

#### Procedure boundary
- Included: as T-075 for wave 7
- Excluded: back-fill (T-070..T-074)
- Fixed decisions: RC-D-025 rulings (A3, A4, A5, B1 a, B4 b)

#### Spec-change reporting
- Spec version: SPEC.md v001.27
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: remaining envelope below the projection; as T-075
- Stop boundary: this card's outputs
- Safe continuation: none
- Forbidden: editing `SPEC.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: as T-075
- Independent review: integrator
- Failure/rollback: stop the run or revert the branch; archive by the preserving route

#### Decision points
none

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
Wave 7 verified, spend recorded against the envelope, archived.

#### Chunking trigger
none

### T-070 — Freeze and draw the back-fill set

Status: blocked (BLOCKED-INPUT: wave 5 published; v2.7 deployed; waves 6/7 run, RC-D-025 A3)
Type: operate
Priority: critical-path
Spec refs: R-070, R-071, R-076, R-077, N-001
Decision refs: DEC-019

#### Objective
A PI-confirmed fixed back-fill list: every institution published as documented or unclear at the freeze (API `meta.coverage.as_of`), plus the 45 verified owners of the 114 WS10 transfers, including owners currently published `none` (item 23 ii).

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| Public API | RS-030 | live, after wave 5 + deploy | wait |
| WS10 transfer list | RS-026 `activity-review-prepared.csv` | authoritative (RQ-003) | stop |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Back-fill set | `H:/My Drive/Research/G3O/agent-workspace/2026-10-27-reclass-plan/freeze/backfill-set.json`† | T-072, T-073, T-074, T-080 | Count = documented + unclear at `as_of`, plus transfer owners flagged; other `none` excluded |
| Freeze record | `.../freeze/FREEZE.md`† | integrator, PI | `as_of`, `total`, snapshot file (DEC-019) |

#### Execution resources
- Persona/role: eng-a
- Tools/connectors: free API GETs (authorised G8 c); Python
- Skills/protocols: none beyond this card
- Working directory/environment: agent-workspace freeze folder†; any code from `C:/Users/spaci/worktrees/G3O-eng-a/`†, never the shared checkout

#### Dependencies
- Requires: T-071, T-076
- Enables: T-072
- Can run with: none
- Researcher gates: PI confirms the freeze date

#### Ownership and collision control
- Read scope: public API; RS-026
- Write claim: freeze folder†
- Shared surfaces: none

#### Procedure boundary
- Included: snapshot and list
- Excluded: runs
- Fixed decisions: R-070, R-071, item 23 ii

#### Spec-change reporting
- Spec version: SPEC.md v001.4 → Stage 6 locked version
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: totals differ from 9,705 + 27,648 beyond wave-5 additions
- Stop boundary: none
- Safe continuation: none needed
- Forbidden: editing `SPEC.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: totals vs API meta
- Self-check: all 45 owners present, `none` owners flagged
- Independent review: integrator recount
- Failure/rollback: re-snapshot

#### Decision points
none

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
PI-confirmed list and freeze record written.

#### Chunking trigger
none

### T-072 — Back-fill smoke run (small sample)

Status: blocked (gate: paid run)
RC-D-025 A4/P3: the full-set projection also reports a per-92k-ordinary-wave figure (Serper, TypeSafe, Anthropic Batch, unlocker, wall time, peak memory); it gates T-076 if available. Memory peak checked against the 6.5 GB swap stop.
RC-D-005: size the back-fill on every stored page (R-076 as amended) and the amended R-074 (re-scrape under 200 characters of stored text): about 40.2k re-scrapes, before followed links (T-001 counts).
Type: verify
Priority: critical-path
Spec refs: R-032, R-035, R-036, R-074, R-075, R-076, R-077, C-002
Decision refs: DEC-002, DEC-003

#### Objective
About 50 institutions covering documented, unclear, no-text, raw-PDF, link chains and at least 5 WS10 transfers run end to end to correction-layer files (no live DB), with cap-reached counts and a full-set cost/runtime projection (PF-027).

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| Back-fill list | T-070 | frozen | stop |
| Stored-text counts, disk | T-001 | done | stop |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Smoke run | `/home/g3o/runs/<backfill-smoke-id>/` | T-073 | Every institution has an end state |
| Smoke report | `H:/My Drive/Research/G3O/agent-workspace/2026-10-27-reclass-plan/smoke/SMOKE.md`† | PI, T-073 | End states; failure-state share; cap-reached counts; per-field downgrade counts; full-set cost and runtime projection |

#### Execution resources
- Persona/role: eng-a
- Tools/connectors: SSH; back-fill entry point (T-029)
- Skills/protocols: memory nohup-inside-ssh-needs-stdin-redirect, droplet-clock-is-utc-behind-local
- Working directory/environment: droplet

#### Dependencies
- Requires: T-001, T-031, T-043, T-070 (T-031 and T-043 after T-035, Q210 b; the integrated back-fill line is deployed under the T-071 gates before the smoke)
- Enables: T-073
- Can run with: none
- Researcher gates: paid run — the agent prepares the exact command and cost estimate and Simone runs it via `! <command>` (red line 4, 2026-10-28); SSH authorisation; PI reviews the smoke report

#### Ownership and collision control
- Read scope: droplet runs
- Write claim: smoke run dir; smoke folder†
- Shared surfaces: none (never touches the live DB)

#### Procedure boundary
- Included: smoke run and report
- Excluded: live DB load (T-074)
- Fixed decisions: DEC-002 a, DEC-003 b

#### Spec-change reporting
- Spec version: SPEC.md v001.4 → Stage 6 locked version
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: failure-state share above 10%; cap reached for many institutions; projection makes the full run infeasible
- Stop boundary: T-073
- Safe continuation: reporting
- Forbidden: editing `SPEC.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: end-state count = input count
- Independent review: integrator samples 10 institutions
- Failure/rollback: discard the run

#### Decision points
none

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
PI accepts the smoke report and projection.

#### Chunking trigger
none

### T-073 — Full back-fill run

Status: blocked (gate: paid run)
Type: operate
Priority: critical-path
Spec refs: G-003, R-035, R-072, R-074, R-076
Decision refs: DEC-002

#### Objective
The frozen set run through the back-fill entry point, every institution ending in a v2.7 result or a named failure state, with progress and cost reported per batch.

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| Smoke acceptance + projection | T-072 | accepted | stop |
| Back-fill list | T-070 | frozen | stop |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Back-fill run | `/home/g3o/runs/<backfill-id>/` + run log | T-074 | Progress and cost per batch; batches mixed by country |

#### Execution resources
- Persona/role: eng-a
- Tools/connectors: SSH; `nohup … < /dev/null`
- Skills/protocols: memory g3o-resume-pitfalls (failures cluster by country)
- Working directory/environment: droplet

#### Dependencies
- Requires: T-072
- Enables: T-074
- Can run with: none
- Researcher gates: paid run — the agent prepares the exact command and a cost estimate from the T-072 projection, and Simone runs it via `! <command>` (red line 4); SSH authorisation

#### Ownership and collision control
- Read scope: droplet
- Write claim: back-fill run dir
- Shared surfaces: none

#### Procedure boundary
- Included: run and monitoring
- Excluded: DB load
- Fixed decisions: DEC-002 a

#### Spec-change reporting
- Spec version: SPEC.md v001.4 → Stage 6 locked version
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: failures cluster by country; cost exceeds the projection materially
- Stop boundary: the run
- Safe continuation: monitoring
- Forbidden: editing `SPEC.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: per-batch counts against the list
- Independent review: integrator
- Failure/rollback: run is additive; discard

#### Decision points
none

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
All institutions end-stated.

#### Chunking trigger
Split by group (documented / unclear) if the run exceeds one week.

### T-074 — Load the correction layer and reconcile

Status: blocked (gate: live DB write)
Type: migrate
Priority: critical-path
Spec refs: R-036, R-056, R-073, R-075, R-077, A-005, A-006, A-014, A-015, A-022, C-005
Decision refs: DEC-001

#### Objective
After a pre-load snapshot of the live branch (PF-004), with migration 021 already live from T-055, the back-fill output loaded as correction-layer rows under a fresh release id, hidden until release (R-056), with explicit refresh + watermark check (PF-007) and a reconciliation table.

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| Back-fill output | T-073 | complete | stop |
| Rehearsal | T-054 | clean | stop |
| Ingest + endpoints | T-052 | reviewed | stop |
| Live schema + production ingest | T-055 | go-live checks recorded | stop |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Snapshot | Neon branch of live taken before load (name per DP-064) | rollback | Restorable |
| Live correction rows | live DB, release id | T-080, T-095 | Hidden until release; originals untouched |
| Reconciliation | `H:/My Drive/Research/G3O/agent-workspace/2026-10-27-reclass-plan/reconciliation/RECON.md` + csv† | T-080, T-082, T-095 | A-005 count identity; A-006 diff empty; A-015 no-text list; A-022 transfers under verified owners; denominator unchanged |

#### Execution resources
- Persona/role: eng-a with Colin
- Tools/connectors: correction loader (T-051); Neon; psql/psycopg
- Skills/protocols: memory g3o-access-surfaces, g3o-wave-window-gates-visibility
- Working directory/environment: live Neon branch `br-wave1-cutover`

#### Dependencies
- Requires: T-043, T-052, T-054, T-055, T-073 (the T-054 real-id step runs on T-043 output before this card, Q211 b)
- Enables: T-080, T-082, T-095
- Can run with: none
- Researcher gates: PI approves live writes (snapshot + load); Neon branch creation, snapshots and writes each need a named PI gate; Neon branches and snapshots are free (Simone, 2026-10-28), so the agent runs these commands itself once the PI gate has passed

#### Ownership and collision control
- Read scope: back-fill output, live DB
- Write claim: live DB under the release id; reconciliation folder†
- Shared surfaces: DB schema — Colin

#### Procedure boundary
- Included: snapshot, load, refresh, reconciliation (021 already applied by T-055)
- Excluded: release (T-095)
- Fixed decisions: DEC-001 a, R-056

#### Spec-change reporting
- Spec version: SPEC.md v001.4 → Stage 6 locked version
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: any original value would change; refresh does not move the watermark
- Stop boundary: the load
- Safe continuation: none
- Forbidden: editing `SPEC.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: hash diff of original columns and rows (A-006)
- Self-check: counts reconcile (A-005); 114-transfer check (A-022)
- Self-check: watermark moved; unreleased rows not public
- Independent review: integrator
- Failure/rollback: delete by release id; restore from snapshot

#### Decision points
- DP-064: Take the pre-load snapshot as a Neon branch of live or as a pg_dump
  - Default: ruled by the PI (RC-D-014, 2026-11-04): Neon branch of live, named for the date (PI P10 a). Original default: Neon branch of live named `pre-reclass-<date>` just before load
  - Recommendation: Neon branch — instant and restorable; Neon PITR was not verified by the review

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
RECON signed by PI.

#### Chunking trigger
Split the 114 transfers from the back-fill load.

### T-080 — Draw the 400-institution quality sample

Status: pending
Type: verify
Priority: critical-path
Spec refs: R-082, R-086
Decision refs: DEC-011

#### Objective
A stratified sample of 400 (group documented/unclear × verdict changed/unchanged, 100 per stratum), a transfer-owner stratum on top, and the Sonnet 100 drawn as 25 per stratum, with fixed seeds recorded (DEC-011 a, item 27).

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| Reconciliation | T-074 | done | stop |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Samples | `H:/My Drive/Research/G3O/agent-workspace/2026-10-27-reclass-plan/quality/sample-400.json`, `sample-transfers.json`, `sample-sonnet-100.json`† | T-081, T-082 | Seeds, strata counts, stratum population sizes (for weights) |

#### Execution resources
- Persona/role: eng-b
- Tools/connectors: Python
- Skills/protocols: none beyond this card
- Working directory/environment: quality folder†; any code from `C:/Users/spaci/worktrees/G3O-eng-b/`†, never the shared checkout

#### Dependencies
- Requires: T-074
- Enables: T-081
- Can run with: none
- Researcher gates: none

#### Ownership and collision control
- Read scope: reconciliation outputs
- Write claim: quality sample files†
- Shared surfaces: none

#### Procedure boundary
- Included: draw
- Excluded: reading (T-081)
- Fixed decisions: DEC-011 a, item 27, R-086

#### Spec-change reporting
- Spec version: SPEC.md v001.4 → Stage 6 locked version
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: a stratum has fewer than 100 institutions
- Stop boundary: none
- Safe continuation: all
- Forbidden: editing `SPEC.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: counts per stratum; Sonnet subset is 25 per stratum
- Independent review: integrator
- Failure/rollback: redraw with a new seed (logged)

#### Decision points
none

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
Sample files written with seeds and population sizes.

#### Chunking trigger
none

### T-081 — Agent-read swarm (Haiku 400 + transfer stratum, Sonnet 100)

Status: blocked (gate: swarm run)
Type: verify
Priority: critical-path
Spec refs: R-082, R-083, R-086, N-002, C-006
Decision refs: DEC-017, DEC-022

#### Objective
Blind agent reads: each subagent reads its 25 institutions' pages (not the pipeline codes) and records the institution verdict and every page verdict (DEC-017 b); Haiku reads the 400 plus the transfer stratum (about 18 subagents), Sonnet reads the 100 (4 subagents), with full traceability (PF-013).

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| Samples | T-080 | drawn | stop |
| Page texts | T-073 artifacts on the droplet | pulled under SSH gate | stop |
| Read rubric | DEC-017 b, R-086 | PI-approved prompt | stop |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Reads | `H:/My Drive/Research/G3O/agent-workspace/2026-10-27-reclass-plan/quality/reads/{haiku,sonnet}-NN.jsonl`† | T-082 | Per-record model id; institution verdict + page verdicts |
| Trace bundle | `.../quality/reads/manifest.json`, `prompt.sha256`, transcripts† | T-082, T-096 | Input manifests, prompt hash, identical inputs across models, transcripts kept |

#### Execution resources
- Persona/role: quality (coordinator session)
- Tools/connectors: Agent tool with Haiku and Sonnet (model ids recorded at launch, DEC-022); SSH pull of pages
- Skills/protocols: `workflow-authoring` only if Simone opts into a Workflow
- Working directory/environment: quality folder†

#### Dependencies
- Requires: T-080
- Enables: T-082
- Can run with: none
- Researcher gates: PI approves the read prompt and authorises the swarm launch (see DP-065); SSH authorisation for the page pull

#### Ownership and collision control
- Read scope: samples, page texts
- Write claim: `quality/reads/`†
- Shared surfaces: none

#### Procedure boundary
- Included: reads and trace bundle
- Excluded: agreement analysis (T-082)
- Fixed decisions: DEC-017 b (blind), R-086, DEC-022

#### Spec-change reporting
- Spec version: SPEC.md v001.4 → Stage 6 locked version
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: the rubric cannot be applied to a verdict type
- Stop boundary: affected reads
- Safe continuation: other reads
- Forbidden: editing `SPEC.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: record counts = sample sizes for each model
- Self-check: prompt hash and input manifest identical across Haiku and Sonnet
- Self-check: no pipeline codes present in any subagent input
- Independent review: T-083
- Failure/rollback: rerun the affected subagent

#### Decision points
- DP-065: Does the Claude subagent swarm count as "costs money" under red line 4
  - Default: treat it as paid — Simone authorises the launch before any subagent starts
  - Recommendation: treat as paid — the red line covers paid services, and whether this account's subagent usage is billed separately was not checked
- DP-066: Run the reads as Agent-tool subagents or as a Workflow
  - Default: Agent-tool subagents, at most 4 concurrent
  - Recommendation: Agent-tool subagents — a Workflow needs Simone's explicit opt-in

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
All read records and the trace bundle present.

#### Chunking trigger
Fewer than 5 free slots → serialise batches.

### T-082 — Compile the quality packet

Status: pending
Type: verify
Priority: critical-path
Spec refs: R-080, R-081, R-082, R-083, R-086, A-002, A-013, A-016, N-007
Decision refs: DEC-017

#### Objective
A quality packet with agreement tables (agent vs v2.7 on institution and page verdicts; Sonnet vs Haiku), overall figures weighted to the back-fill set (the transfer-owner stratum reported separately and excluded from the weighted figures), threshold/downgrade counts per field, quote traces, jev-record field checks, and the disagreement list that sets the PI audit load (PF-012); agreement never framed as accuracy (R-083).

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| Reads + trace bundle | T-081 | complete | stop |
| Reconciliation | T-074 | done | stop |
| Downgrade counts | T-024 outputs in the run | present | report |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Quality packet | `H:/My Drive/Research/G3O/agent-workspace/2026-10-27-reclass-plan/quality/QUALITY-PACKET.md`† | T-083 | Weighted overall figures; Sonnet–Haiku difference; disagreement list + count; 25 random audit picks with seed |

#### Execution resources
- Persona/role: integrator (researcher session)
- Tools/connectors: Python
- Skills/protocols: `measuring-protocol` (if available), R-083 rule
- Working directory/environment: quality folder†

#### Dependencies
- Requires: T-074, T-081
- Enables: T-083
- Can run with: none
- Researcher gates: none

#### Ownership and collision control
- Read scope: quality reads, reconciliation
- Write claim: `quality/QUALITY-PACKET.md`†
- Shared surfaces: none

#### Procedure boundary
- Included: tables, counts, list
- Excluded: audit rulings (T-083)
- Fixed decisions: R-083, R-086, DEC-017 b

#### Spec-change reporting
- Spec version: SPEC.md v001.4 → Stage 6 locked version
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: disagreement patterns point to contract defects
- Stop boundary: none
- Safe continuation: all
- Forbidden: editing `SPEC.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: every number recomputed from raw reads
- Self-check: weights sum to the back-fill set; transfer-owner stratum excluded from weighted figures and reported on its own
- Independent review: PI
- Failure/rollback: n/a

#### Decision points
none

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
Packet complete with disagreement list and audit picks.

#### Chunking trigger
none

### T-083 — PI audit

Status: pending
Type: verify
Priority: critical-path
Spec refs: R-082, R-086, A-008
Decision refs: none

#### Objective
Simone audits every disagreement plus 25 at random and signs A-008.

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| Quality packet | T-082 | complete | stop |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Signed audit | `H:/My Drive/Research/G3O/agent-workspace/2026-10-27-reclass-plan/quality/PI-AUDIT.md`† | T-095 | Ruling per audited case; signature |

#### Execution resources
- Persona/role: researcher (Simone)
- Tools/connectors: none
- Skills/protocols: none
- Working directory/environment: quality folder†

#### Dependencies
- Requires: T-082
- Enables: T-095
- Can run with: none
- Researcher gates: this card is the gate

#### Ownership and collision control
- Read scope: quality packet
- Write claim: `quality/PI-AUDIT.md`†
- Shared surfaces: none

#### Procedure boundary
- Included: audit and sign-off
- Excluded: fixes (become deltas)
- Fixed decisions: R-086 (disagreement does not block release)

#### Spec-change reporting
- Spec version: SPEC.md v001.4 → Stage 6 locked version
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: a PI ruling changes a coding rule (becomes a delta)
- Stop boundary: none
- Safe continuation: all
- Forbidden: editing `SPEC.md` or `CHANGELOG.md` directly

#### Verification and review
- Signature recorded

#### Decision points
none

#### Return report
PI audit record.

#### Done condition
Audit signed.

#### Chunking trigger
none

### T-090 — Documentation: data dictionary, contract changelog, methods note

Status: pending
Type: document
Priority: required
Spec refs: D-006, R-090, A-017, N-007, G-004
Decision refs: DEC-013

#### Objective
Documentation of every new field, value, version (extract v2.7, validate v1.5), downgrade and link rule, plus the #175 README update (PF-023), with public prose approved by the PI. RC-D-002 row 52: the data dictionary is generated from the codebook (T-013 generator) and owns the published definitions (Q6); the docs list follows SPEC R-090 v001.6 (row 28); the methods note covers R-059 and the r2#55 activity-unit change; the version label is the codebook release (C3 a).

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| Contract v2.7 | T-010 | signed | stop |
| Enums/schema | T-012 | merged | stop |
| Writer column list | T-028 | merged | stop |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Docs | `docs/data_dictionary.md`, `docs/contract-changelog.md`†, `docs/methods-v27.md`† on branch `reclass/t090-docs`† | public, Kaser, RAs, T-095 | Every field in T-028 documented |
| #175 README text | README for the bulk-access handoff (g3o-website#175)†; repo confirmed by T-050 | #175 lane | v2.7 fields and versions described; if the README lives in g3o-website or g3o-api, Colin's lane makes the edit from this card's PI-approved text; `export_bulk.py` itself owned by T-052 |

#### Execution resources
- Persona/role: integrator (structure and field coverage); prose drafted by the `writer` persona; PI approves
- Tools/connectors: git; field-coverage script
- Skills/protocols: writer persona for prose
- Working directory/environment: `C:/Users/spaci/worktrees/G3O-integrator/`† (branch `reclass/t090-docs`†), never the shared checkout

#### Dependencies
- Requires: T-010, T-012, T-028
- Enables: T-095
- Can run with: T-030, T-052
- Researcher gates: PI approves public prose; push

#### Ownership and collision control
- Read scope: contract, writer, D-007 spec
- Write claim: the docs files in the G3O repo listed in Outputs (and the #175 README text only, not its file in another repo); also `docs/replication.md`, `docs/architecture.md`, `CONTRIBUTING.md`, `data/README.md`, `g3o/extract/README.md`, `g3o/validate/README.md`, `g3o/persist/README.md`, and the `g3o/extract/__init__.py` and `g3o/validate/__init__.py` docstrings (RC-D-008)
- Shared surfaces: #175 README file — Colin if outside the G3O repo

#### Procedure boundary
- Included: docs
- Excluded: code; `export_bulk.py` (T-052)
- Fixed decisions: DEC-013 a

#### Spec-change reporting
- Spec version: SPEC.md v001.4 → Stage 6 locked version
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: a field has no documented meaning in the contract
- Stop boundary: none
- Safe continuation: all
- Forbidden: editing `SPEC.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: field-coverage script against T-028 columns
- Independent review: PI (A-017)
- Failure/rollback: branch

#### Decision points
none

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
PI-approved docs merged.

#### Chunking trigger
Split the methods note from the data dictionary.

### T-095 — Release decision and publication

Status: blocked (gate: publication)
Type: operate
Priority: critical-path
Spec refs: D-003, D-004, A-007, A-009, R-054, R-056, N-003, N-006
Decision refs: none

#### Objective
After the PI audit, the PI decides the release; the release flag is flipped so correction-layer and v2.7 rows become public; API and site deployed; A-007 and A-009 checked.

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| Signed audit | T-083 | signed | stop |
| Docs | T-090 | merged | stop |
| Staged site | T-053 | staged | stop |
| Loaded correction layer | T-074 | reconciled | stop |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Release record | `H:/My Drive/Research/G3O/agent-workspace/2026-10-27-reclass-plan/release/RELEASE.md`† | public, T-096 | Release flag state; screenshots and API responses (A-007, A-009) |

#### Execution resources
- Persona/role: colin with integrator
- Tools/connectors: API deploy, Pages deploy, release-flag switch
- Skills/protocols: none beyond this card
- Working directory/environment: g3o-api, g3o-website, live DB

#### Dependencies
- Requires: T-053, T-060, T-074, T-083, T-090
- Enables: T-096
- Can run with: none
- Researcher gates: PI release sign-off; deploy; live DB write (release flag)

#### Ownership and collision control
- Read scope: all release inputs
- Write claim: release flag; deploys; release folder†
- Shared surfaces: DB and API — Colin

#### Procedure boundary
- Included: release and evidence
- Excluded: indices (N-003); Kaser extract (N-006)
- Fixed decisions: R-056, R-086 (release with reported disagreement)

#### Spec-change reporting
- Spec version: SPEC.md v001.4 → Stage 6 locked version
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: released state differs from the staged state
- Stop boundary: publication
- Safe continuation: none
- Forbidden: editing `SPEC.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: API responses for 20 sampled institutions show v2.7 fields, quotes and version labels
- Self-check: no CX-01 index published (A-009)
- Self-check: website shows supporting text up to the display cap, with the truncation marker and access to the full text (R-043)
- Self-check: the history parameter returns older rows (R-051)
- Self-check: correction rows visible regardless of wave windows (R-055)
- Independent review: PI
- Failure/rollback: flip the release flag back (hide by release id) and revert the site

#### Decision points
none

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
Released, with evidence filed.

#### Chunking trigger
none

### T-096 — Final traceability review and reproduction rerun

Status: pending
Type: verify
Priority: required
Spec refs: D-001, D-002, D-003, D-004, D-005, D-006, D-007, D-008, G-001, G-002, G-003, G-004, G-005
Decision refs: none

#### Objective
A rerun of the documented pipeline on 20 sampled institutions from the release record, judged against an explicit agreement criterion (PF-027), and a trace of each published code to page, quote, jev request and version, feeding Stage 8.

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| Release record | T-095 | released | stop |
| Agreement criterion | DP-067 | PI-approved | stop |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| Trace review | `C:/Users/spaci/repos/G3O/planning/reviews/TRACE.md`† | integrator (Stage 8) | 20/20 traced or deltas raised; rerun agreement against the criterion |

#### Execution resources
- Persona/role: reviewer (fresh context)
- Tools/connectors: SSH; pipeline rerun
- Skills/protocols: `planning-spec-reconciliation-protocol.md`
- Working directory/environment: droplet + planning reviews folder†

#### Dependencies
- Requires: T-095
- Enables: none
- Can run with: none
- Researcher gates: paid rerun (sync calls, RC-D-001 E1) — the agent prepares the command and cost estimate and Simone runs it via `! <command>` (red line 4); SSH authorisation; PI approves the agreement criterion

#### Ownership and collision control
- Read scope: release record, run artifacts
- Write claim: `planning/reviews/TRACE.md`†
- Shared surfaces: none

#### Procedure boundary
- Included: rerun and trace; rerun output stays in a droplet scratch run dir and loads to no DB
- Excluded: fixes (become deltas); any DB load
- Fixed decisions: none reopened

#### Spec-change reporting
- Spec version: SPEC.md v001.4 → Stage 6 locked version
- Report to: integrator (coord mailbox `g3o-reclass-integrator`)
- Report when: a published code cannot be traced; rerun disagreement exceeds the criterion
- Stop boundary: none
- Safe continuation: all
- Forbidden: editing `SPEC.md` or `CHANGELOG.md` directly

#### Verification and review
- Self-check: trace table complete for 20 institutions
- Independent review: PI
- Failure/rollback: n/a

#### Decision points
- DP-067: Agreement criterion for the reproduction rerun
  - Default: criterion proposed in the card's first chunk and approved by the PI before the rerun
  - Recommendation: identical institution verdict on all 20, page-verdict agreement reported descriptively — jev answers are probabilistic, so exact page-level identity may be too strict

#### Return report
Changed files; verification results (each check above, with evidence); failures; blockers; unresolved decisions; proposed status (`verified` or `blocked`). Sent to the plan integrator, who alone marks `complete`.

#### Done condition
TRACE.md filed and handed to Stage 8.

#### Chunking trigger
none

### T-097 — Standing integration: deltas, CHANGELOG, claims

RC-D-025 P4/P5: check the wave window for T-075/T-076 start dates; blocker row: wave-5 resume spend owed by Simone before the T-075 cost gate.
RC-D-014 (2026-11-04; rulings by Simone, approved): S7 a ("yes") + follow-up ("4 open"): a new wave window will be opened for runs after 2027-01-01; dates are not set. They are decided at the 2026-12-01 check (P11 a, DP-068), recorded as a startup pin.

Status: pending
Type: integrate
Priority: required
Spec refs: all
Decision refs: DEC-012

#### Objective
The integrator receives card reports, prepares deltas for the PI, keeps CHANGELOG, marks tasks `complete`, and checks that a wave window is open beyond w001's expiry (2027-01-01) before then (item 24 b).

#### Inputs
| Input | Location/producer | Required state/version | Missing-input behavior |
|---|---|---|---|
| Card reports | all lanes, coord mailbox `g3o-reclass-integrator` | as received | n/a |
| Live wave windows | g3o-api `wave_windows` | read | report UNKNOWN |

#### Outputs
| Output | Exact path/interface/artifact | Consumer(s) | Contract / required properties |
|---|---|---|---|
| CHANGELOG | `C:/Users/spaci/repos/G3O/planning/CHANGELOG.md`† | PI, all lanes | One entry per delta with PI approval ref |
| Governance updates | SPEC/RESOURCES/PLAN after PI approval | all lanes | Version propagated |
| Wave-window reminder | message to Simone | PI | Sent before w001 expiry |

#### Execution resources
- Persona/role: integrator (DEC-012 a)
- Tools/connectors: coord mailbox; Read/Edit on governance files
- Skills/protocols: `planning-spec-reconciliation-protocol.md`
- Working directory/environment: `C:/Users/spaci/repos/G3O/planning/`

#### Dependencies
- Requires: none
- Enables: none
- Can run with: all tasks
- Researcher gates: PI approves every delta

#### Ownership and collision control
- Read scope: all plan outputs
- Write claim: SPEC.md, RESOURCES.md, PLAN.md, CHANGELOG.md (sole writer after lock)
- Shared surfaces: plan governance — this card

#### Procedure boundary
- Included: deltas, CHANGELOG, completion marks, wave-window check
- Excluded: substantive rulings (PI)
- Fixed decisions: DEC-012 a

#### Spec-change reporting
- Spec version: SPEC.md v001.4 → Stage 6 locked version
- Report to: PI (receiver card)
- Report when: n/a (receiver)
- Stop boundary: n/a
- Safe continuation: n/a
- Forbidden: applying a delta without PI approval

#### Verification and review
- Self-check: one CHANGELOG entry per delta with a PI approval reference
- Self-check: wave-window check recorded before the reminder date
- Independent review: PI

#### Decision points
- DP-068: When to check and remind about the wave window beyond w001 (expires 2027-01-01)
  - Default: ruled by the PI (RC-D-014, 2026-11-04): check the live window and remind Simone on 2026-12-01 (PI P11 a; startup pin, not a scheduler). Original default: check on 2026-12-01 and remind Simone then
  - Recommendation: 2026-12-01 — a month's margin before new runs would silently disappear from the site

#### Return report
Report to the PI.

#### Done condition
Stage 8 closed.

#### Chunking trigger
none

## Launch manifest

Wave 1 only. RC-D-001 (E): the W1 lanes run one at a time, in the order T-010 → T-002 → T-020 → T-001; the next lane starts when the previous lane returns its report. RC-D-002 (D): T-002 still follows T-010, and it now also waits for T-013 so that it measures the generated extractor prompt; T-013 is a new W1 card that the 2026-10-29 authorization does not cover. later waves get their lanes from the task-engineering queue as predecessors verify. No lane launches before the Stage 6 baseline lock and Simone's separate execution authorization (C-003). Engineer lanes work in git worktrees outside Drive (`C:/Users/spaci/worktrees/G3O-<lane>/`†, branched from `origin/main` `375f1ff`). Coord: native admission at start, claims via the native writer, mailbox `g3o-reclass-integrator` for questions and spec deltas, semantic close at exit (`coord/SPEC.md`, "Native coordination and startup read policy").

| Lane | Task/chunk | Persona | CWD | Inputs | Claim | Output | Researcher gates | Review | Release |
|---|---|---|---|---|---|---|---|---|---|
| integrator | T-010 | researcher | `H:/My Drive/Research/G3O`; contract edits in `C:/Users/spaci/worktrees/G3O-integrator/`† | SPEC v001.4, RS-010, RS-011, RS-004, RS-005, RS-024, RS-026; procurement §4.3 text | contract + prompt files on `reclass/t010-contract`† | Output Contract v2.7 + validate v1.5 drafts with hash | PI signs contract hash; push | T-031 | after PI hash sign-off |
| integrator | T-097 | researcher | `H:/My Drive/Research/G3O` | delta reports | `planning/CHANGELOG.md`†, delta log | CHANGELOG entries | PI approves every delta | PI | standing |
| eng-a | T-020 | engineer | `C:/Users/spaci/worktrees/G3O-eng-a/`† | RS-004 `byte_chunks`, RS-014 split | `g3o/common/page_chunks.py`† + tests | token-based chunker | push | T-031 | tests pass |
| eng-b | T-001 | engineer | `C:/Users/spaci/worktrees/G3O-eng-b/`† | RS-004 scripts, RS-025 lists, RS-007 runs | `agent-workspace/2026-10-27-reclass-plan/spikes/` (`SPIKE-T001*`) + droplet `~/reclass-spike-*/` | stored-text counts, disk check | PI authorises read-only SSH | integrator | counts file + note |
| eng-b | T-013 | engineer | `C:/Users/spaci/worktrees/G3O-eng-b/`† | RS-010, RS-013, RS-039; T-010 item template | `g3o/codebook/`†, `codebook/schema.json`†, tests, CI step | codebook schema, loader, generators, CI drift check | authorized 2026-10-30 (A a); PI approves the item template (approved 2026-10-30, RC-D-003); push | T-031 | tests + CI pass |
| eng-c | T-002 | engineer | `C:/Users/spaci/worktrees/G3O-eng-c/`† | RS-004, RS-024, RS-008, RS-009, RS-031; signed codebook (T-010) and generated prompts (T-013) (RC-D-002 D) | spikes folder (`SPIKE-T002*`) | cost / latency / fan-out / token-estimator report | PI approves paid-spike budget; Simone runs the paid command (`! <command>`) | integrator | report + raw logs |

## Task-engineering queue

One packet per ready task, built by `task-engineering-protocol.md` from the card in `## Task cards` at launch time; each packet carries the card's inputs, outputs, write claim, researcher gates, checks, acceptance IDs, spec version (Stage 6 locked), delta triggers and stop/continue rule verbatim. Ready after the lock: T-010, T-020, T-097 (no gate beyond push / PI hash); ready pending gate: T-001 (SSH), T-002 (paid; Simone runs; after T-010 and T-013, RC-D-002 D); T-013 (needs Simone's authorization, RC-D-002). Every other card enters the queue when its Requires are `verified` and its gates have passed.

## Spec-change control

- Current locked spec/version: `C:/Users/spaci/repos/G3O/planning/SPEC.md` v001.4 (locks at Stage 6 together with RESOURCES.md v001 and this PLAN.md).
- Delta log: `C:/Users/spaci/repos/G3O/planning/CHANGELOG.md`†; the integrator (DEC-012 a) is the sole writer; Simone approves every delta.
- Delta recipient: integrator lane, coord mailbox `g3o-reclass-integrator`.
- Lane reporting contract: each card's `#### Spec-change reporting` names its trigger, stop boundary and safe continuation; lanes never edit SPEC / RESOURCES / PLAN / CHANGELOG.
- Post-execution reconciliation: `planning-spec-reconciliation-protocol.md` → `CHANGELOG.md` + `Spec-Reconciliation.md` (Stage 8; T-096 feeds it).

## Risks, approvals, rollback

| Risk | Trigger | Likelihood/impact | Prevention | Detection | Containment/rollback | Owner/task |
|---|---|---|---|---|---|---|
| jev two-pass cost / latency too high at ~37k institutions, now with all pages of unclear institutions (item 20 a) | T-002 numbers, T-001 page counts | M / H | spikes before build; token chunker; URL cap | T-002, T-072 projection | PI scope delta before T-073 | T-002, T-072, integrator |
| ~8 sequential Batch rounds per run make the back-fill slow | T-002 round latency | M / M | T-002 Batch subset projects runtime | T-002, T-072 | PI delta (full runs are Batch, RC-D-001 B) | T-025 |
| Many negatives fall below 0.8 → mass move to `unclear` (Q-019 a) | T-041, T-072 counts | M / H | per-field counts early | T-072 smoke | PI may revisit threshold via delta before T-073 | T-024, T-072 |
| Fuzzy matcher fails on CJK / Thai | T-003 error table | M / M | per-script calibration | T-003 | per-script threshold delta | T-003 |
| nano text steers jev (C-001) | spans leak paraphrase | L / H | spans only (DEC-010 a) | T-031 | fix T-022 | T-022, T-031 |
| Original observations overwritten | back-fill reuses a run_id; migration bug | L / critical | fresh release id + ingest guard; additive schema; rehearsal on live copy; pre-load snapshot | A-006 diff in T-054 / T-074 | restore snapshot; delete by release id; down migration | T-051, T-052, T-054, T-074 |
| v2.7 rows public before audit, or ordinary runs fail at ingest after deploy | release flag or schema not live at deploy | L / H | waves 6/7 run unloaded until T-055 (RC-D-038 138 a, Q153 a); T-055 takes 028 and the ingest live before any v2.7 ingest | T-054, T-055, T-095 | hide by flag; roll back by down migration + snapshot | T-051, T-052, T-055 |
| Corrected rows never reach the site | `sql/007` trigger ignores updates | M / H | explicit refresh + watermark check | T-054, T-074 | rerun refresh | T-052, T-074 |
| gpt-5-nano shutdown 2026-12-11 breaks any v2.5 run whose Stage 5 has not finished | date | H / H | wave 5 finished; waves 6 and 7 wait for v2.7 (RC-D-001 C) | calendar | no v2.5 runs after 2026-12-11 | integrator |
| New ordinary runs vanish after w001 expiry 2027-01-01 | no open window | M / H | T-097 standing check; waves 6 and 7 start after deploy (RC-D-001 C) | T-097 | PI opens next window | T-097, PI |
| Droplet checkout drifts / missing keys switch features off | deploy | M / H | config check in T-071 | DEPLOY record | redeploy | T-071 |
| Droplet disk fills | T-073 | U / M | T-001 / T-071 disk check | T-001, T-071 | prune scratch, PI decides | T-071 |
| Failures cluster by country | T-073 | M / M | batch by country mix | per-batch log | targeted rerun | T-073 |
| Procurement breaks on the new enum or §4.3 text not agreed | release before acceptance | M / M | T-060 post-hoc (RC-D-038 138 a), accepted before T-095 (Q210 b); procurement pins a release (C-007); §4.3 placeholder in T-010 | A-018 | hold the release | T-010, T-060 |
| Validation plan inputs drift silently | contract change | M / M | T-061 notice | T-061 | validation-plan delta (theirs) | T-061 |
| Wave 5 delays the freeze | wave-5 run stalls | M / M | track run | T-071 external gate | PI decides cut-off via delta | integrator |
| Agent read mistaken for accuracy | packet wording | M / M | R-083 rule in packet | T-083 | rewrite packet | T-082 |
| Audit load larger than expected | many disagreements | U / M | blind verdict + page-verdict unit only | T-082 count | PI decides audit order (release not blocked, R-086) | T-082, T-083 |
| Stored text missing for many pages | T-001 | U / M | spike | T-001 | live re-scrape load (R-074) grows | T-001 |
| A stratum of the 400 has fewer than 100 institutions (R-086 v001.4: 100 per stratum) | T-074 counts | U / M | none possible before the back-fill | T-080 stratum counts | T-080 reports and stops the draw; integrator raises a delta (e.g. take the whole stratum, re-weight) for PI ruling | T-080, integrator |

Gate list (researcher gates; none passes by lock alone):

| Gate | Cards |
|---|---|
| PI coding-rule wording / contract hash | T-010 (incl. the item template and the item-by-item CX signature, CX-01.3†), T-013 (item template, r2#59), T-011 (non-verbatim questions), T-022 / T-032 (nano prompts) |
| PI labels / thresholds / caps | T-003 (match threshold, website cap), T-025 (URL cap value after T-002), T-040, T-041, T-043 and T-044 failures |
| Paid calls (Simone runs `! <command>`) | T-002, T-016, T-041, T-043, T-044, T-072, T-073, T-096; T-081 per its DP |
| SSH / droplet | T-001, T-071, T-072, T-073, T-081 (page pull), T-096 |
| DB writes (Neon branches / snapshots free; PI gate still required) | T-051 (disposable self-check), T-054 (disposable branch), T-055 (live schema), T-074 (live load) |
| Push / merge / deploy | every build card push; T-030 / T-035 integration branch; T-071; T-052 staging; T-055 production ingest; T-053 / T-095 deploy |
| External messages | T-050 (GitHub issues to Colin), T-060 (procurement email via Simone + #134; heads-up draft first), T-061 (validation-plan notice), T-062 (D-009, after deploy), ~~T-063 (D-010 heads-up)~~ superseded, RC-D-020 |
| External wait | T-071 (wave 5 published); ~~T-011 year-candidate questions (calendar rule via T-063)~~ closed: rule built by T-064 (RC-D-020); T-010 §4.3 wait closed by RC-D-002 row 38 |
| Public wording | T-053 copy, T-090 prose |
| Release | T-083, T-095 |

## Blocked/deferred items

- T-001 blocked on PI authorisation of read-only droplet SSH.
- T-002 blocked on PI approval of the paid-spike budget; Simone runs it.
- T-010 §4.3 block closed by RC-D-002 row 38 (r2#14): §4.3 is the removal of purchase language. Was: T-010 completion blocked on the procurement integrator's §4.3 text (R-087); drafting may start with a placeholder.
- T-002 waits for T-010 and T-013 (RC-D-002 D). T-016 is paid; Simone runs it.
- T-071 blocked on wave 5 publication (external) plus its edges.
- DEC-003 d closed by RC-D-001 (B).
- T-025 URL cap value, T-003 threshold and website cap: PI values set after the spikes; the cards carry them as gates / DPs.
- T-080: no fallback rule if a stratum is under 100 (R-086 v001.4); a delta is raised at draw time.
- Deferred: none. R11 prevalence restatement stays a non-goal (N-007).

## Readiness-audit results

| Check | Result |
|---|---|
| All critical / high findings resolved | PASS — 0 critical; 11 high resolved (dispositions above) |
| Every substantive user decision answered or its tasks blocked | PASS — DEC-001..DEC-018, SD-g, items 20-27 ruled; spike-dependent values are gates on named cards |
| Every must-have spec ID has a producer and verifier | PASS — traceability table, incl. new R-056, R-087 |
| DAG acyclic, inputs resolve | see `## Task graph` (checked by script and `plan_viewer.py --check`) |
| Concurrent write claims disjoint | PASS — one writer per path per wave; `contract.py`/`schema.py` T-012 only; `stage_extract.py` T-022 only; Stage 6 files T-026 only; `orchestrator.py`, `cli.py`, pins T-030 / eng-b only; g3o-api / website Colin only; governance files integrator only |
| Shared surfaces have one integrator | PASS — `reclass/v2.7` eng-b; g3o-api / website Colin; plan governance integrator |
| Review and integration capacity reserved | PASS — reviewer lane (T-031, T-096); integrator lane standing (T-097); peak concurrent agent lanes per wave ≤ 4 of the 5-slot Claude budget |
| Tools / skills / personas exist or prerequisites explicit | PASS — engineer, researcher, writer personas; `task-engineering-protocol.md`; `plan_viewer.py` |
| Approval, cost, sensitivity and rollback gates assigned | PASS — gate list; paid steps Simone-run (red line 4) |
| Packets preserve fixed decisions | PASS — each card's `Procedure boundary` lists its fixed decisions |
| Researcher gates carried into card, task graph and launch manifest | PASS for W1; later waves at task engineering |
| Every lane can report a spec delta; sole delta-log writer named | PASS — integrator (DEC-012 a) |
| `Spec-Reconciliation.md` required at closure | PASS — Stage 8, fed by T-096 |
| Execution authorization matches the request | PASS — PLAN_ONLY; no execution authorized |

Second review: a fresh-context read-only subagent checked this plan against SPEC v001.4, the rulings and the review findings on 2026-10-28 (1 critical, 2 high, 8 medium, 7 low); all accepted and applied (ledger rows RV2-*).

Overall: READY-WITH-BLOCKS (W1 blocks: SSH and paid-spike gates; external waits on §4.3 text and wave 5).

## User authorization to execute

2026-10-29 (Simone, chat "5 all but we go sequentially, first contract"; recorded in RC-D-001 E): W1 lanes T-010, T-002, T-020, T-001 are authorized, one at a time in that order, each under its own card gates. Nothing else is authorized. RC-D-002 (D) keeps that order and adds that T-002 waits for T-013; T-013 and the other new cards (T-014, T-015, T-016, T-062, T-063) are not authorized. 2026-10-30 (Simone, chat "Aa, B a, Ca, Da -- accept all", on orchestrator card `coord/launch/2026-10-31/4-g3o-reclass-orchestrator.txt` questions A-D and P1-P3): A a, T-013 is authorized; B a, T-020 runs in parallel with T-013, departing from the RC-D-001 E sequential rule, recorded by this quoted chat ruling (sub-option a1, no delta); C a, T-001 is authorized with read-only droplet SSH (`id_ed25519_g3o` only) for this session; D a, T-061 and T-063 are authorized as drafts only (PI approves the text; sending stays gated); P1 the T-010 checklist is regenerated against the signed hash; P2 `reclass/v2.7` created from `origin/main` `2b43661`; P3 one PR per card into `reclass/v2.7`, merged only on Simone's word. T-014, T-015, T-016, T-040 and T-062 remain not authorized; T-002 still waits for T-013. Original text: None. Mode PLAN_ONLY. Execution needs (1) the Stage 6 baseline lock of SPEC v001.4 + RESOURCES v001 + this PLAN, and (2) Simone's separate authorization per lane; the lock alone grants no implementation, push, spend, SSH, DB write, deployment or external message.


Joint re-lock applied 2026-11-07: Simone Paci explicitly replied "lock" to SPEC v001.26, RESOURCES and PLAN together. RC-D-024 rulings are locked; earlier candidate/re-lock-pending annotations above are historical. Implementation/runtime and publication gates remain unchanged.
