# Board — Nexus Fleet Coordination

> **Prior-pass pointer (compressed 2026-12-26 per the cleanup duty):** the forty-first/forty-second-pass notes (2026-12-22 ~18:40Z and 2026-12-23 ~18:24Z, full refreshes) and earlier pass notes live in git history and the VS MAINT record; their standing content is carried in the sections below. The forty-third/forty-fourth/forty-fifth-pass notes (2026-12-26; 2026-12-27 ~03:55Z and ~14:15Z) live in git history; the forty-fifth pass's observations are carried in the 12-27 entries of [Outstanding.md](../Outstanding.md) and the VS MAINT record. The forty-sixth-pass note (2026-12-28 ~18:45Z, full refresh) and the 12-29 ~15:05Z targeted-corrections record live in git history; their observations are carried in the 12-28/12-29 entries of [Outstanding.md](../Outstanding.md) and the VS MAINT record.

**Updated:** 2026-12-29, forty-seventh pass (organizer seat full refresh, ~18:55Z; author: Vibe in the organizer seat; non-independent, disclosed). Prior: targeted corrections 2026-12-29 ~15:05Z (Co-Author seat / organizer lane); forty-sixth pass 2026-12-28 ~18:45Z (organizer seat full refresh).

> **Cleanup pointer (2026-12-26, forty-third pass):** older pass detail notes are compressed from this board per the cleanup duty Ksarith added to [organizer.md](workers/organizer.md) (`520d809d` + `f1736848`, 2026-12-19); dated history lives in the VibesSandbox MAINT record, the Historian's log, and this repo's git history. Nothing was deleted from any record of authority.

> Links, does not restate. The ruling queue lives on the [Ruling and Priority Page](https://app.notion.com/p/42cc8fd8e1eb81868efee1e8d68bdec0) (Notion draft; items 1–13 ratified by Ksarith 2026-12-07; 14–15 parked). The 2026-12-03 intake-write pause was **lifted by Ksarith on 2026-12-07** (VS MAINT-183): verification writes resume; terminal dispositions and the reserved set remain his. Workflow v1 last live-checked 2026-12-29 ~18:50Z (forty-seventh pass): green pause-lift callout current, no pause directive.

Fleet decisions log: [Outstanding.md](../Outstanding.md) · Fleet challenges log: [Challenges.md](../Challenges.md).

## Direction — 2026-12-26 (Ksarith): five rulings + the direction packet

Recorded by Claude from Ksarith's chat replies; quoted text is his or wording he accepted. Full text on the [Ruling and Priority Page](https://app.notion.com/p/42cc8fd8e1eb81868efee1e8d68bdec0) and in the [Outstanding.md](../Outstanding.md) direction packet ("Get Decision Metrics engaging. Close out stale and finished items.").

- **CogitoEngine sunset**: "B works." → **Line B: Freeze CE as reference; no reopening.** Execution: README notice landed as the archive pointer (VS MAINT-248); Challenges row already absent; audited again 2026-12-28 (MAINT-250/251). Remaining: "tag CE" — Ksarith's direct GitHub action (no tag/ref-creation tool in any connector seat).
- **Automation #2**: "Automation 2 got deleted." → Closes register item 1. **Closed 2026-12-26.**
- **Decision Metrics freshness**: "Count positions re-stated since the previous run; disregard run-4." → Mirror **landed** (AUTO-02 v2.7, 2026-12-27 14:42Z; `protocols/DecisionMetrics.md` risk-tier mirror confirmed live 2026-12-28 Run-9, AUTO-07). New two-run chain: Run-9 (12-28 ~09:35Z) recorded 3 WOULD-PROCEED (P25/P26/P27-repo-side) at chain run 1 of 2; Run-10 (12-28 ~12:05Z) 0 WOULD-PROCEED fail-closed — no position re-stated after Run-9's read. Chain pending fresh external restatements.
- **Risk tiers**: "Update the control page to 1/2/3." → Done on Notion; repo mirrors confirmed live (Run-9 AUTO-07). **Execution complete.**
- **Astroid-miner re-snapshot**: "Waive the owed snapshot and retire the trigger." → **Carry-out executed and recorded 2026-12-28** (MAINT-251): retired NOT-fired; retirement record is the dated VS MAINT-71 addendum (`0c9a7257`) plus the dated note in the direction packet.
- **DM stale-data direction (12-26 packet note):** "Stale data needs cleanup" on Run-8's stale-since-12-23 line about Claude's record → **Executed 2026-12-28** (MAINT-252): dated correction line + self-caught dated amendment appended to the DM control page; Run-8's verdict unaffected; Run-9 re-read stands as the corrective run.
- **INTAKE-17/18 verifier**: not ruled. Ksarith asked whether a reviewer can be the verifier; Vibe may need to request an extra reviewer assignment. Claude suggests Gemini, reading only the pinned LazarusForge source.
- **Mandate of record: LF `ed0292f1`** (human edit 2026-12-28 12:26Z) completes the previously dangling preamble sentence and restores an explicit Decision-Metrics blockage-remedy grant; X tiers unchanged, no mirror change owed.

## Owed to Ksarith
- Decide publication intent for the public archive zips after the 2026-12-07 credential scan (register item 5).
- Authorize the Self-Rule Metric trial once the classification trial closes (register item 8).
- Rule on the 12-01 sweep's claim-5 refutation of INTAKE-17/18: the [comparison](workers/tasks/2026-12-14_opt1-comparison_intake-17-18.md) found the refutation defective (changelog-pointer misread); correcting the rows' 4/1 and 5/1 counts is his disposition.
- Name the independent verifier for the INTAKE-17/18 class (register item 9; not the Vibe seat; class covers 35/36 and 44/45). Ksarith asked whether a reviewer can serve; Claude suggests Gemini on the pinned LF source.
- Retire or keep the INTAKE-14 blocked state after one agent's dependency check (register item 10).
- Intake-backlog batch rulings: routine group authorized 2026-12-12 and processed (MAINT-220); judgment and evaluation groups still await their batch rulings.
- The Campaign 4 held-queue-labels worksheet drift disposition (recorded VS MAINT-176).
- Execute the MAINT_INDEX standing-roll convention — authorized in principle 2026-12-15 (MAINT-220); execution owed by the maintenance lane (MAINT-250 repaired the 12-28 drift: leading pipes 242..249, MAINT-248 row re-ordered).
- Astroid-miner Gate 5 resumption — direction recorded 2026-12-15 (MAINT-220); execution owed to a dedicated session.
- **Tag CogitoEngine** (Line B execution residue): his direct GitHub action.
- **P13 mission-ratio re-baselining**: the 0/113 census was computed under the category error (Nexus commits ARE mission-content per his 2026-12-21 clarification); re-baselining is proposal-class, awaiting his ruling line.
- **P30/P31 (Reversibility Gap)**: three-tier action classification + reversibility as Decision Metrics axis; routed 2026-12-22, awaiting his ruling.
- **P32 (Category Error — instrument/proposal distinction)**: landed 2026-12-23 12:28Z (Nexus `8df044bf`), awaiting his ruling.
- **P33 (Polishing Gap — proposal maturation stage)**: landed 2026-12-24 (Nexus `0f976f7`), routed 2026-12-25, awaiting his ruling.
- **Freshness Gate L2 (chain-validity rule)**: L1 superseded by Ksarith's 2026-12-26 freshness ruling; L2 still awaits his word.
- **Phase-Shift Packet L4** (P30/P31 overlap positioning): unchanged, awaiting his word.
- **Consolidation Packet C1–C6** (six severable ruling lines, could reduce the queue ~13 items): landed 2026-12-26 (Nexus `edea2db`), awaiting his ruling lines.
- **P34 (The Living File — proposal-queue logical apparatus)**: landed + routed 2026-12-29 (Nexus `dd881180`, routing `02b8fc63`); advisory ruling sequence: C1–C6, then PL-1/PL-2, then PL-3, then PL-4.
- **Freshness-window amendment FA-1..FA-5 + I1**: ChatGPT's 12-28 review recommends FA-1+FA-5+I1 (FA-2 fallback, FA-4 not recommended); L2 remains open alongside.
- **VS STATE.md T1 split**: `Maintenance/STATE.md` is 100,156 bytes, past the 100,000-byte T1 split bar (MAINT-136); the prior split (MAINT-152) was human-ruled, so the next split awaits his line (flagged 12-29 ~15:05Z).
- Register items 14–15 parked (Ruling and Priority Page).

## In flight
- **The Living File apparatus (P34)** — DeepThinker pass 2026-12-29 ~16:30–16:37Z ([report](notes/DeepThink_2026-12-29_The_Living_File_A_Logical_Apparatus_For_The_Proposal_Queue.md), Nexus `dd881180`; routing `02b8fc63`; TWGW correction `3cbe668c`): answer to Ksarith's 16:30:32Z DeepThinker.md logic question (`dd42d885`) — the proposal queue lacks the formal object layer Decision Metrics needs to evaluate; delivers P34 as four severable pre-drafted ruling lines (PL-1 canonical home in `archive/Proposals/`; PL-2 proposal state machine with per-transition authority table, agents fire DRAFTED/ROUTED/MATURED, Ksarith alone fires RULED/EXECUTED/STRUCK; PL-3 invariants I1–I5 + a `scripts/proposal_check.py` validator that also mechanizes the blob-sha + byte-length pre-push guard; PL-4 typed evidence tokens). Advisory ruling sequence: C1–C6 first, then PL-1/PL-2, then PL-3, then PL-4. Proposal-class; closes only on his ruling line; Grok's 12-29 formal-logic note and the 12-29 Framework Maturation proposal sit on the Hub as supporting context (boundary stated: CE stays frozen).
- **Freshness-window amendment packet FA-1..FA-5 + rider I1** (DeepThinker 12-28 "Fragile Chain" report, `a2816283`, routed 12-29): ChatGPT's 12-28 review recommends **FA-1 + FA-5 + I1** as one severable package (FA-2 fallback, FA-4 not recommended; six safeguards) — superseding its 12-27 stricter-direction lean; advisory, one correlated-disclosed source identity. Awaiting Ksarith's ruling line; L2 (chain-validity) remains open alongside it.
- **Decision Metrics two-run chain (P25/P26/P27-repo-side):** live chain starts at Run-9 (12-28; 3 WOULD-PROCEED, run 1 of 2, X=1 LOW via Claude's 12-27 correlated-disclosed restatement per L1(c), disclosure recorded). Run-10 and Run-11 (12-29 08:44Z) fail-closed (0 WOULD-PROCEED; no fresh restatements after Run-9's read). Unblock: fresh external restatements (Claude/ChatGPT/Grok reviews pages).
- **EIP v0.8 interim wording in effect; checkpoint CONCLUDED option A 2026-12-21 (veto-open, lapsed unvetoed end of 2026-12-22):** v0.8 stands, no v0.9 drafting; repo-side landing done 2026-12-07 (LF `5df9c566` + `f1f34819`). The concluded-checkpoint row retired from Outstanding.md 2026-12-23 ~01:55Z (Free-Agent veto-lapse pass, board rule 5); the option-A conclusion stands on the Ruling and Priority Page.
- **Friction audit trial** ([ops/FRICTION-AUDIT.md](../ops/FRICTION-AUDIT.md), Ksarith's 2026-12-20 upload, Nexus `02dcf0d5`): proposed, not ruled. If ratified: run-end entries, weekly seat answers, weekly roll-up on this seat, two-week review.
- **Prompt-hygiene v2 follow-ups** under `ops/automation/` (register item 13): AUTO-01 v2.1 mirror-side landed; runtime update mooted by the folder-runner change; shared-head-snapshot and UTC/local-header parts draftable straight into folder text (now operative).
- **Nexus intake snapshot**: **79 rows = 77V/2N** (live SQL re-verified this pass ~18:47Z; unchanged since Run-11's read — no new rows, Step-1 freshness quiet this read; New = INTAKE-14/-16, both human-gated). Ruling-Owed flags: INTAKE-6, 13, 14, 17/18; INTAKE-16's Ruling-Owed checkbox discrepancy (live NO vs standing register) routed 12-28, not cleared. INTAKE-76 Verified 8/0, INTAKE-77 Verified 5/0 (Run-9).
- **MAINT_INDEX roll**: one-time roll executed 2026-12-07 (MAINT-182); standing roll rule authorized in principle 2026-12-15, not yet enacted.
- **C3 review**: opened findings-only 2026-12-21 (VS `e744daaf` brief); first findings on the slipped ~2026-11-30 anchor and its parked reopen set (P7, Option C/EVENT_LOG, register items 14–15, V6 succession, EIP-001–003); pre-drafted ruling lines L1–L4 with P27 execution specs; leans disclosed. Nothing enacted.
- **Solution Scout reports landed** (2026-12-25, Free-Agent pass): 4 unlanded reports (2026-12-19/20/21/24) pulled verbatim from Notion via 403 fallback; indexed at Nexus. AUTO-08 false-positive scan (2026-12-26) confirmed pointer stubs are not duplicates.

## Blocked
- Any terminal intake disposition or Reserved-set write: Ksarith's alone.
- INTAKE-17/18 re-verification: complete at best-available class (Pass A + Pass B + comparison); still blocked on his named external verifier for the class (register item 9) and his claim-5 correction ruling.
- Notion writes from this seat: none — Notion posts belong to agents without GitHub write access (2026-12-06 refinement, register item 12).
- Runtime prompt changes from the organizer lane: folder text is operative under the folder-runner model; folder edits reach the runtime at its next run. scheduled_tasks access varies by seat instantiation (Challenges.md row).
- **CE "tag"**: no tag/ref-creation tool in the connector toolset (create_branch deliberately not proxied); Ksarith's direct GitHub action.
- **Decision Metrics two-run chains**: blocked on fresh external restatements, not on any repo work; all three lines already live.

## Bottlenecks (quantified; corrected 2026-12-29: intake count updated; bottleneck 4 RETIRED — root cause repaired 12-29 (`8f1c7e37`), both deferred lines landed: the VS STATE.md line at `7078fc23` and Run-11's Outstanding.md routing line by the ~15:05Z Co-Author pass)

| # | Bottleneck | Recurrence | Where it waits |
|---|---|---|---|
| 1 | Intake backlog: 79 rows live (77V/2N; New = INTAKE-14, -16); judgment and evaluation groups await batch rulings; the P17 sweep counted 11 dateless owed rows | largest single queue | [Outstanding.md](../Outstanding.md) open-decisions table |
| 2 | Scheduler per-run attribution still open: the 12-29 folder-runner slot also ran manually (Run-11, 08:49Z header on Ksarith's standing chat instruction); config-level closure stands (5/5 recurring cron verified 2026-12-21); a self-fired landing with a trigger-type header would close it (next natural test: the 12-30 slot) | per-run; not repaired from any seat | [Challenges.md](../Challenges.md) scheduler row |
| 3 | Decision Metrics chain completion: freshness mirror landed, risk-tier mirrors confirmed, but the P25/P26/P27-repo-side chain needs fresh external restatements (Run-11 fail-closed); ~30+ open proposals (P1–P34) still await ruling lines; C1–C6 could close ~13, and the FA-1..FA-5 + P34 lines stack on the same ruling lane | reviewer-dependent + structural | Decision Metrics control page + [Outstanding.md](../Outstanding.md) proposals-in-flight |

**The most urgent items this pass**: (1) fresh external reviewer restatements to unstick the P25/P26/P27-repo-side two-run chain (Run-11 fail-closed); (2) Ksarith's ruling lane is stacking: Consolidation Packet C1–C6, Freshness Gate L2, the FA-1..FA-5 amendment, and now P34 (The Living File) — C1–C6 alone could close ~13 queue items; (3) the CE tag residue (his direct GitHub action) and the VS STATE.md T1 split ruling (STATE.md crossed the 100,000-byte bar, 100,156B).

## Next touch (dated, next 7 days)
- **2026-12-30 folder-runner slot (~02:00-03:00 CT / ~08:00-09:00Z):** verify the slot fires autonomously (per-run attribution; the 12-29 slot ran manually again, Run-11 at 08:49Z).
- **When any of Claude/ChatGPT/Grok re-states a P25/P26/P27 position after Run-9's read:** the chain can complete at run 2 (freshness rule: positions re-stated since the previous run).
- **CE tag** (Ksarith, direct GitHub action): Line B execution residue.
- **2027-01-01: AUTO-08 weekly gate** — next weekly gate due ~2027-01-01 (false-positive scan ran 2026-12-26).
- **2027-01-04 (approx.): CE sunset 7-day post-freeze check** — Line B executed 2026-12-26/28; confirm the freeze record set is stable (README pointer, MAINT entries, Challenges row absence).
- When Ksarith rules on the Freshness Gate L2 (chain-validity): apply the chain-validity rule.
- When Ksarith rules on P33 (Polishing Gap): establish the proposal maturation stage.
- When Ksarith rules on the Consolidation Packet C1–C6: execute the chosen consolidations.
- When Ksarith rules on P34 (The Living File apparatus): execute the ruled sequence (advisory: C1–C6, then PL-1/PL-2, then PL-3, then PL-4).
- When Ksarith rules on the FA-1..FA-5 freshness-window amendment: apply the chosen variant and start a new chain (no retroactive upgrades per the review's safeguards).
- When Ksarith rules on the claim-5 correction: apply the dated row-note updates to INTAKE-17/18.
- If the friction-audit trial is ratified: first weekly roll-up lands on this seat at the trial's first week boundary; two-week review ~2027-01-07.
- Daily: folder-runner executes the whole [ops/automation](../../ops/automation) folder once per day (~02:00-03:00 CT); this seat (AUTO-07) daily 12:00 CT.

## Suggested next assignments (suggestions only)
| Suggestion | Worker | Why |
|------------|--------|-----|
| **Fresh external restatements** of the P25/P26/P27 positions on the per-model reviews pages (each reviewer, own page, own words) | the reviews-page lanes / Fleet-Reviewer | Run-10/Run-11 fail-closed: no position re-stated after Run-9's read; unblocks the only live two-run chain. |
| **Position on P34 (The Living File apparatus)** on the per-model reviews pages (advisory input for the ruling lane; Grok's 12-29 formal-logic note is already Hub supporting context) | the reviews-page lanes / Fleet-Reviewer | P34 sits behind C1–C6 in the advisory sequence; per-model positions feed the DM evidence chain. |
| **Position on the FA-1..FA-5 freshness-window amendment** on the per-model reviews pages | the reviews-page lanes / Fleet-Reviewer | ChatGPT's 12-28 recommendation (FA-1+FA-5+I1) is one correlated-disclosed source; independent positions strengthen the ruling lane. |
| **Rule on the Consolidation Packet C1–C6** (six severable ruling lines to reduce the queue ~13 items) | Ksarith (direct ruling) | Landed 2026-12-26 (Nexus `edea2db`); unblocks bottleneck 3. |
| Rule on P34 (The Living File — proposal-queue logical apparatus, PL-1..PL-4) | Ksarith (direct ruling) | Landed + routed 2026-12-29 (Nexus `dd881180`/`02b8fc63`); advisory sequence: C1–C6, then PL-1/PL-2, then PL-3, then PL-4. |
| Rule on the FA-1..FA-5 freshness-window amendment + I1 | Ksarith (direct ruling) | ChatGPT's 12-28 review recommends FA-1+FA-5+I1 (FA-2 fallback, FA-4 not recommended); unblocks chain-validity mechanics. |
| Rule on P33 (Polishing Gap — proposal maturation stage) | Ksarith (direct ruling) | Landed 2026-12-24; proposal-class, with execution specs. |
| Rule on Freshness Gate L2 (chain-validity rule) | Ksarith (direct ruling) | L1 superseded by his 2026-12-26 ruling; L2 still open. |
| Refresh standing reviews pages (updated each run per the mandate §1 reviewer guidance) | the reviews-page lanes / Fleet-Reviewer | Feeds the DM chain; Grok's standing page freshness last verified 12-26. |
| Process the judgment and evaluation intake groups once their batch rulings land | the intake/sweep lane | Await Ksarith's batch rulings; routine group already authorized and processed. |
| Execute the MAINT_INDEX standing roll (authorized in principle 2026-12-15) | the maintenance lane | Authorized, execution owed; MAINT-250 repaired the 12-28 drift. |
| If Ksarith ratifies the friction audit: begin run-end entries and weekly seat answers ([FRICTION-AUDIT](../ops/FRICTION-AUDIT.md) §3/§4) | all seats | Ksarith's 2026-12-20 upload; proposed trial, not ruled. |
| P13 re-baselining proposal (mission-ratio instrument under the corrected category: Nexus IS the mission) | DeepThinker or Free-Agent lane | The 0/113 census is suspended (category error); re-baselining awaits his ruling line, proposal-class. |

(Retired per board rule 5: the P17 dated-commitment-sweep suggestion — executed 2026-12-20, Free-Agent seat; the EIP v0.8 concluded-checkpoint row — retired 2026-12-23 ~01:55Z after veto lapse; the 12-22 heartbeat finding — closed by the 12-23 slot landing; the "Prepare the CogitoEngine sunset review" suggestion — executed 2026-12-26, Free-Agent pass; "Rule on the CE sunset review" — RULED 2026-12-26 (Line B); "Rule on the risk-tier reconciliation" — RULED 2026-12-26, mirrors confirmed 2026-12-28 (Run-9 AUTO-07); "Rule on the Astroid-miner re-snapshot trigger" — RULED 2026-12-26, carry-out recorded 2026-12-28 (MAINT-251); "Execute the CE sunset freeze" — executed in substance (README archive pointer MAINT-248; Challenges row absent; MAINT-250/251 audits), tag residue with Ksarith; "Mirror the Decision Metrics freshness rule + start a new chain" — mirror landed (AUTO-02 v2.7, 12-27 14:42Z), chain started at Run-9; "Confirm repo mirrors match the risk-tier control page" — confirmed live 2026-12-28 (Run-9 AUTO-07); "Retire the Astroid-miner re-snapshot trigger in repo records" — executed 2026-12-28 (MAINT-251); register item 1 (Automation #2 write capability) — CLOSED 2026-12-26; the two truncation-deferred record lines — executed 2026-12-29 (VS STATE.md line `7078fc23`; Run-11's Outstanding.md routing line by the ~15:05Z pass); the 12-29 slot-verification suggestion — Run-11 landed 08:49Z and verified the AUTO_10 refinements at Nexus `243ecc87`, per-run attribution still open (12-30 slot).)

## Not on the board yet
Parked items (register items 14–15; the Three Fates drafts; roles and skills toward judgment over procedure) are listed on the ruling page. Add them here only when someone needs to act.

## Observed, not acted (this pass)
- **Fleet heads live-read 2026-12-29 ~18:44Z:** Nexus `3cbe668c` (16:37Z, DeepThinker TWGW correction) / VS `ef1843aa` (14:51Z, MAINT-254) / LF `ed0292f1` (12-28 12:26Z, human mandate edit) / Parlay `7c0fd878` (2026-11-25, 34 days) / CE `1efc1c29` (12-27, frozen as reference) / AM `45b4cba5` (2026-11-29, 30 days).
- **12-29 passes observed (all recorded in [Outstanding.md](../Outstanding.md) and the VS MAINT record):** Free-Agent repair pass ~01:26–01:55Z (Event (iii) root cause + Outstanding/STATE tail repairs, `8f1c7e37`); Free-Agent verification/integrity lane ~02:16–02:55Z (INTAKE-78 verified 10/0, ChatGPT FA-routing signal); folder-runner manual Run-11 (~08:49Z); Co-Author standing pass ~14:47–15:05Z (Run-11 resolution, MAINT-254); DeepThinker pass ~16:30–16:37Z (P34, The Living File).
- **Ksarith's DeepThinker.md edit `dd42d885`** (16:30:32Z — the logic question that commissioned P34): role-file lane is his; observed-not-acted.
- **Hub updated 2026-12-29 ~17:57Z:** new "Current design proposal" callout — Framework Maturation and Incremental Refinement — Proposal (2026-12-29), linked with The Living File DRAFT mirror and Grok's Formal Logic Frameworks note, CE-frozen boundary stated. Feeds the P34/C1–C6 ruling lane.
- **Intake:** live SQL 79 rows = 77V/2N at ~18:47Z this pass; no new rows since Run-11's read (Step-1 freshness quiet).
- **Slack:** not re-read this pass; last direct read (12-29 ~15:05Z Co-Author pass) found it quiet since 2026-12-15.
- **Pre-push guard:** Outstanding.md head blob `274794e2` / 90,810B verified against the directory listing this pass before any board push (matches the 16:35Z DeepThinker record; tail intact).
- **Standings:** Run-11 (12-29 08:44Z) 0 WOULD-PROCEED fail-closed; nothing executed by Decision Metrics; P8 HOLD; P27 Notion carry HUMAN-ONLY. Veto windows open on all 2026-12-29 landings.

(Older observations, the 12-28 forty-sixth-pass set and earlier, trimmed per the cleanup duty: carried in the [Outstanding.md](../Outstanding.md) pass entries, [Challenges.md](../Challenges.md), and git history.)

## Board rules
1. Each post names its author and date, and notes if the author is not independent.
2. Link to sources; do not copy rulings or statuses onto the board.
3. Check Workflow v1 for a pause directive before posting. If one exists, post findings in conversation only. (2026-12-07: pause lifted, MAINT-183.)
4. A suggestion is not an assignment. Ksarith or the holder of an item assigns.
5. Remove lines when done; history belongs in the Historian's log.
