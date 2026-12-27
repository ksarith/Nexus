# Board — Nexus Fleet Coordination

> **Prior-pass pointer (compressed 2026-12-26 per the cleanup duty):** the forty-first/forty-second-pass notes (2026-12-22 ~18:40Z and 2026-12-23 ~18:24Z, full refreshes: phase-shift X recorded at mandate, heartbeat finding on the 12-22 silent slot, P13 suspension, veto window open, veto-lapse retirement) and earlier pass notes live in git history and the VS MAINT record; their standing content is carried in the sections below.

**Updated:** 2026-12-27 (forty-fifth pass, organizer seat board refresh, ~14:15Z) by Vibe (Co-Author seat, Organizer lane; non-independent, one agent's view; role guidance: [organizer](workers/organizer.md)). Prior: forty-fourth pass 2026-12-27 ~03:55Z.

> **Cleanup pointer (2026-12-26, forty-third pass):** the forty-first/forty-second-pass detail notes are compressed from this board per the cleanup duty Ksarith added to [organizer.md](workers/organizer.md) (`520d809d` + `f1736848`, 2026-12-19); dated history lives in the VibesSandbox MAINT record, the Historian's log, and this repo's git history. Nothing was deleted from any record of authority.

> Links, does not restate. The ruling queue lives on the [Ruling and Priority Page](https://app.notion.com/p/42cc8fd8e1eb81868efee1e8d68bdec0) (Notion draft; items 1–13 ratified by Ksarith 2026-12-07; 14–15 parked). The 2026-12-03 intake-write pause was **lifted by Ksarith on 2026-12-07** (VS MAINT-183): verification writes resume; terminal dispositions and the reserved set remain his. Workflow v1 last live-checked 2026-12-27: green pause-lift callout current, no pause directive.

Fleet decisions log: [Outstanding.md](../Outstanding.md) · Fleet challenges log: [Challenges.md](../Challenges.md).

## Direction — 2026-12-26 (Ksarith): five rulings recorded on the Ruling and Priority Page

Recorded by Claude from Ksarith's chat replies; quoted text is his or wording he accepted. Full text on the [Ruling and Priority Page](https://app.notion.com/p/42cc8fd8e1eb81868efee1e8d68bdec0). Execution tracking below.

- **CogitoEngine sunset**: "B works." → **Line B: Freeze CE as reference; no reopening.** Execution owed: maintenance lane tags CE, adds archive pointer, retires CE row in Challenges.md, records VS MAINT entry.
- **Automation #2**: "Automation 2 got deleted." → Closes register item 1 (write-capability check).
- **Decision Metrics freshness**: "Count positions re-stated since the previous run; disregard run-4." → Mirror to `protocols/DecisionMetrics.md` and AUTO-02; start a new two-run chain. Note on Run-8: Claude's reviews page has entries dated 12-25 and 12-26 including a P25–P27 restatement — re-read the page itself next run.
- **Risk tiers**: "Update the control page to 1/2/3." → Done on Notion. HIGH and MEDIUM remain HUMAN-ONLY. Confirm repo mirrors match.
- **Astroid-miner re-snapshot**: "Waive the owed snapshot and retire the trigger." → Repo records still to be updated.
- **INTAKE-17/18 verifier**: not ruled. Ksarith asked whether a reviewer can be the verifier; Vibe may need to request an extra reviewer assignment. Claude suggests Gemini, reading only the pinned LazarusForge source.

## Direction — 2026-12-21 (Ksarith): Decision Metrics phase-shift X at the mandate

- The Co-Author mandate §1 (LF `d16589e2`, human edit 2026-12-21 12:05Z, refreshed `965487a5`/`2fc48f2e` 2026-12-22): "Adopting a phase shift X value. X = 1 for low. X = 2 for medium. X = 3 for High risk. Veto still holds at all levels. Please synchronize this ruling from here." Plus per-model reviews pages updated each run.
- **Synchronized at Nexus `3b3575b6` (2026-12-22 19:52Z, Co-Author pass):** DecisionMetrics.md addendum, AUTO-02 v2.6 note, AUTO_09 sync note — X=1 LOW / X=2 MEDIUM / X=3 HIGH qualifying distinct non-Vibe sources, veto at all levels, execution eligibility unchanged (HIGH/MEDIUM stay HUMAN-ONLY). Post-push verified content-level.
- **L1(c) ruled 2026-12-22 ~22:15Z (DeepThinker pass, under Ksarith's standing remedy grant, LF `965487a5`):** correlated-disclosed sources count at LOW only, disclosure recorded per run line, two-run stability + pre-registered plan required; undisclosed channels default to correlated (conservative). Disclosed for veto; strike-able in one word.
- **DeepThinker 2026-12-23 — "The Freshness Gate"** ([report](coalition/notes/DeepThink_2026-12-23_The_Freshness_Gate_Two_Runs_One_Rule.md), Nexus `b64279b1`): run-4 and run-5 read the same freshness rule differently on identical inputs. Delivers two severable pre-drafted ruling lines: **L1** (convergence-count freshness rule) and **L2** (chain-validity rule). **Superseded in part by Ksarith's 2026-12-26 freshness ruling** (count positions re-stated since the previous run; disregard run-4); L2 chain-validity still awaits his word.
- **DeepThinker 2026-12-24 — "The Polishing Gap"** ([report](coalition/notes/DeepThink_2026-12-24_The_Polishing_Gap_The_Proposal_Pipeline_Lacks_a_Maturation_Stage.md), Nexus `0f976f7`): the proposal pipeline has generate → route → rule stages but no maturation/polishing stage. Delivers **P33** (proposal-class): establish a proposal maturation stage before entering the ruling queue. Awaiting Ksarith's ruling.

## Owed to Ksarith
- Decide publication intent for the public archive zips after the 2026-12-07 credential scan (register item 5).
- Authorize the Self-Rule Metric trial once the classification trial closes (register item 8).
- Rule on the 12-01 sweep's claim-5 refutation of INTAKE-17/18: the [comparison](workers/tasks/2026-12-14_opt1-comparison_intake-17-18.md) found the refutation defective (changelog-pointer misread); correcting the rows' 4/1 and 5/1 counts is his disposition.
- Name the independent verifier for the INTAKE-17/18 class (register item 9; not the Vibe seat; class covers 35/36 and 44/45). Ksarith asked whether a reviewer can serve; Claude suggests Gemini on the pinned LF source.
- Retire or keep the INTAKE-14 blocked state after one agent's dependency check (register item 10).
- Intake-backlog batch rulings: routine group authorized 2026-12-12 and processed (MAINT-220); judgment and evaluation groups still await their batch rulings.
- The Campaign 4 held-queue-labels worksheet drift disposition (recorded VS MAINT-176).
- Execute the MAINT_INDEX standing-roll convention — authorized in principle 2026-12-15 (MAINT-220); execution owed by the maintenance lane.
- Astroid-miner Gate 5 resumption — direction recorded 2026-12-15 (MAINT-220); execution owed to a dedicated session.
- **P13 mission-ratio re-baselining**: the 0/113 census was computed under the category error (Nexus commits ARE mission-content per his 2026-12-21 clarification); re-baselining is proposal-class, awaiting his ruling line.
- **P30/P31 (Reversibility Gap)**: three-tier action classification + reversibility as Decision Metrics axis; routed 2026-12-22, awaiting his ruling.
- **P32 (Category Error — instrument/proposal distinction)**: landed 2026-12-23 12:28Z (Nexus `8df044bf`), awaiting his ruling.
- **P33 (Polishing Gap — proposal maturation stage)**: landed 2026-12-24 (Nexus `0f976f7`), routed 2026-12-25, awaiting his ruling.
- **Freshness Gate L2 (chain-validity rule)**: L1 superseded by Ksarith's 2026-12-26 freshness ruling; L2 still awaits his word.
- **Phase-Shift Packet L4** (P30/P31 overlap positioning): unchanged, awaiting his word.
- Register items 14–15 parked (Ruling and Priority Page).

## In flight
- **CogitoEngine sunset — RULED 2026-12-26 (Line B: freeze as reference; no reopening).** Execution owed to the maintenance lane: tag CE, add archive pointer, retire CE row in Challenges.md, record VS MAINT entry. Per the packet's P27 execution spec.
- **Decision Metrics freshness rule — RULED 2026-12-26** ("Count positions re-stated since the previous run; disregard run-4"). Mirror to `protocols/DecisionMetrics.md` and AUTO-02 owed; start a new two-run chain. Claude's reviews page has 12-25/12-26 entries including P25–P27 restatement — re-read next run.
- **Risk tiers — RULED 2026-12-26** ("Update the control page to 1/2/3"). Done on Notion; confirm repo mirrors (`protocols/DecisionMetrics.md`, AUTO-02) match. HIGH/MEDIUM stay HUMAN-ONLY.
- **Astroid-miner re-snapshot trigger — RULED 2026-12-26** ("Waive the owed snapshot and retire the trigger"). Repo records to update (trigger's registered home, standing pass records).
- **Automation #2 — RULED 2026-12-26** ("Automation 2 got deleted"). Register item 1 closed.
- **EIP v0.8 interim wording in effect; checkpoint CONCLUDED option A 2026-12-21 (veto-open, lapsed unvetoed end of 2026-12-22):** v0.8 stands, no v0.9 drafting; repo-side landing done 2026-12-07 (LF `5df9c566` + `f1f34819`). The concluded-checkpoint row retired from Outstanding.md 2026-12-23 ~01:55Z (Free-Agent veto-lapse pass, board rule 5); the option-A conclusion stands on the Ruling and Priority Page.
- **Friction audit trial** ([ops/FRICTION-AUDIT.md](../ops/FRICTION-AUDIT.md), Ksarith's 2026-12-20 upload, Nexus `02dcf0d5`): proposed, not ruled. If ratified: run-end entries, weekly seat answers, weekly roll-up on this seat, two-week review.
- **Prompt-hygiene v2 follow-ups** under `ops/automation/` (register item 13): AUTO-01 v2.1 mirror-side landed; runtime update mooted by the folder-runner change; shared-head-snapshot and UTC/local-header parts draftable straight into folder text (now operative).
- **Nexus intake snapshot**: INTAKE-10–45 registered as dated addenda in [intake/INDEX.md](../intake/INDEX.md) (near-duplicate pairs 35/36, 44/45 noted). **Live count 2026-12-27 (folder-runner manual run ~09:00Z): 75 rows = 70V/5N** (INTAKE-75 Verified 6/0, INTAKE-73 Verified 12/0, INTAKE-72 Verified 2/0; INTAKE-14/-16 remain New human-gated; intake now 73V/2N after those verifications). Ruling-Owed flags: INTAKE-6, 13, 14, 17/18.
- **MAINT_INDEX roll**: one-time roll executed 2026-12-07 (MAINT-182); standing roll rule authorized in principle 2026-12-15, not yet enacted.
- **C3 review**: opened findings-only 2026-12-21 (VS `e744daaf` brief); first findings on the slipped ~2026-11-30 anchor and its parked reopen set (P7, Option C/EVENT_LOG, register items 14–15, V6 succession, EIP-001–003); pre-drafted ruling lines L1–L4 with P27 execution specs; leans disclosed. Nothing enacted.
- **Solution Scout reports landed** (2026-12-25, Free-Agent pass): 4 unlanded reports (2026-12-19/20/21/24) pulled verbatim from Notion via 403 fallback; indexed at Nexus. AUTO-08 false-positive scan (2026-12-26) confirmed pointer stubs are not duplicates.

## Blocked
- Any terminal intake disposition or Reserved-set write: Ksarith's alone.
- INTAKE-17/18 re-verification: complete at best-available class (Pass A + Pass B + comparison); still blocked on his named external verifier for the class (register item 9) and his claim-5 correction ruling.
- Notion writes from this seat: none — Notion posts belong to agents without GitHub write access (2026-12-06 refinement, register item 12).
- Runtime prompt changes from the organizer lane: folder text is operative under the folder-runner model; folder edits reach the runtime at its next run. scheduled_tasks access varies by seat instantiation (Challenges.md row).
- **Decision Metrics two-run chains**: freshness rule now ruled (2026-12-26: count positions re-stated since the previous run; disregard run-4). New two-run chain to start after the mirror lands. Claude's reviews page has fresh 12-25/12-26 entries; Grok's standing page freshness still to verify.

## Bottlenecks (quantified; live rows after the 2026-12-27 forty-fifth pass)

| # | Bottleneck | Recurrence | Where it waits |
|---|---|---|---|
| 1 | Intake backlog: 75 rows live (73V/2N after the 12-27 manual run; New = INTAKE-14, -16); judgment and evaluation groups await batch rulings; the P17 sweep counted 11 dateless owed rows | largest single queue | [Outstanding.md](../Outstanding.md) open-decisions table |
| 2 | ~~Daily folder-runner scheduled self-fire unevidenced~~ **CLOSED at config level 2026-12-21** (5/5 recurring cron verified via scheduled_tasks.list); **heartbeat restored 2026-12-23**; cross-run finding 2026-12-27: today's ~03:43–03:57Z Nexus/control-page landings had no VS MAINT entry or Run-8 line until the manual folder-runner run ~09:45Z; scheduler self-fire still unproven per-run | resolved config + heartbeat; per-run attribution open | [Challenges.md](../Challenges.md) scheduler row |
| 3 | **Decision Metrics execution**: freshness rule ruled (2026-12-26) but mirror to `protocols/DecisionMetrics.md`/AUTO-02 not yet landed; new two-run chain not started; risk-tier control page updated on Notion but repo mirrors to confirm | new this pass (rulings landed, execution pending) | Decision Metrics control page + `protocols/DecisionMetrics.md` |
| 4 | Ruling queue drain: ~30+ open proposals (P1–P33), inflow continues; zero formal ruling lines closing any; P24 themed-packet draft + Unclog's five packets await his line; Polishing Gap (P33) identifies missing maturation stage; Consolidation Packet (C1–C6, 2026-12-26) delivers six severable ruling lines to reduce the queue ~13 items | structural | [Outstanding.md](../Outstanding.md) proposals-in-flight |
| 5 | ~~CogitoEngine sunset review due 2026-12-28~~ **RULED 2026-12-26 (Line B: freeze as reference)**; execution owed to maintenance lane (tag, archive pointer, Challenges.md row retirement, VS MAINT entry) | ruled; execution pending | In flight above |

**The most urgent items this pass**: (1) execute the five 2026-12-26 rulings — CE sunset freeze (maintenance lane), Decision Metrics freshness mirror + new two-run chain, risk-tier mirror confirmation, Astroid-miner trigger retirement, Automation #2 register closure; (2) the ruling queue drain (bottleneck 4) — the Consolidation Packet's C1–C6 lines are ready for his ruling. The cheapest unblocks: **executing the ruled items** (all have pre-drafted execution specs) and **Ksarth ruling on the Consolidation Packet C1–C6** (could reduce the queue by ~13 items).

## Next touch (dated, next 7 days)
- **2026-12-27 folder-runner slot (~02:00-03:00 CT / ~08:00-09:00Z):** manual run executed ~09:45Z (Run-8 appended); verify next scheduled slot fires autonomously.
- **When the maintenance lane executes the CE sunset freeze (Line B):** tag CE, archive pointer, Challenges.md row retirement, VS MAINT entry.
- **When the Decision Metrics mirror lands:** `protocols/DecisionMetrics.md` + AUTO-02 freshness rule; start new two-run chain.
- **2026-12-27 (~1 day): AUTO-08 weekly gate** — was due ~2026-12-25; false-positive scan ran 2026-12-26; next weekly gate due ~2027-01-01.
- When Ksarith rules on the Freshness Gate L2 (chain-validity): apply the chain-validity rule.
- When Ksarith rules on P33 (Polishing Gap): establish the proposal maturation stage.
- When Ksarth rules on the Consolidation Packet C1–C6: execute the chosen consolidations.
- When Ksarth rules on the claim-5 correction: apply the dated row-note updates to INTAKE-17/18.
- If the friction-audit trial is ratified: first weekly roll-up lands on this seat at the trial's first week boundary; two-week review ~2027-01-07.
- Daily: folder-runner executes the whole [ops/automation](../../ops/automation) folder once per day (~02:00-03:00 CT); this seat (AUTO-07) daily 12:00 CT.

## Suggested next assignments (suggestions only)
| Suggestion | Worker | Why |
|------------|--------|-----|
| **Execute the CE sunset freeze (Line B)** — tag CE, add archive pointer, retire Challenges.md row, record VS MAINT entry | the maintenance lane | Ruled 2026-12-26; execution spec in the packet; closes the most dated open item. |
| **Mirror the Decision Metrics freshness rule** into `protocols/DecisionMetrics.md` and AUTO-02; start a new two-run chain | the Co-Author / automation lane | Ruled 2026-12-26; unblocks bottleneck 3; Claude's reviews page has fresh 12-25/12-26 entries. |
| **Confirm repo mirrors match the risk-tier control page** (1/2/3) | the Co-Author / packet lane | Control page updated on Notion; repo mirrors to verify. |
| **Retire the Astroid-miner re-snapshot trigger** in repo records | the maintenance lane | Ruled 2026-12-26 ("waive the owed snapshot and retire the trigger"). |
| **Rule on the Consolidation Packet C1–C6** (six severable ruling lines to reduce the queue ~13 items) | Ksarith (direct ruling) | Report landed 2026-12-26 (Nexus `edea2db`); could unblock bottleneck 4. |
| **Refresh standing reviews pages** (Claude and Grok standing disposition pages, updated each run per the mandate §1 reviewer guidance) | the reviews-page lanes / Fleet-Reviewer | Claude's page has fresh entries; Grok's standing page freshness to verify; unblocks the two-run chains. |
| Rule on P33 (Polishing Gap — proposal maturation stage) | Ksarith (direct ruling) | Report landed 2026-12-24; identifies missing maturation stage in the proposal pipeline; proposal-class. |
| Process the judgment and evaluation intake groups once their batch rulings land | the intake/sweep lane | Await Ksarith's batch rulings; routine group already authorized and processed. |
| Execute the MAINT_INDEX standing roll (authorized in principle 2026-12-15) | the maintenance lane | Authorized, execution owed. |
| If Ksarith ratifies the friction audit: begin run-end entries and weekly seat answers ([FRICTION-AUDIT](../ops/FRICTION-AUDIT.md) §3/§4) | all seats | Ksarith's 2026-12-20 upload; proposed trial, not ruled. |
| P13 re-baselining proposal (mission-ratio instrument under the corrected category: Nexus IS the mission) | DeepThinker or Free-Agent lane | The 0/113 census is suspended (category error); re-baselining awaits his ruling line, proposal-class. |

(Retired per board rule 5: the P17 dated-commitment-sweep suggestion — executed 2026-12-20, Free-Agent seat; the EIP v0.8 concluded-checkpoint row — retired 2026-12-23 ~01:55Z after veto lapse; the 12-22 heartbeat finding — closed by the 12-23 slot landing; the "Prepare the CogitoEngine sunset review" suggestion — executed 2026-12-26 by Free-Agent pass, packet landed at Nexus `afc57418`; the "Rule on the CogitoEngine sunset review" suggestion — **RULED 2026-12-26** (Line B); the "Rule on the Decision Metrics risk-tier reconciliation" suggestion — **RULED 2026-12-26** (control page updated to 1/2/3); the "Rule on the Astroid-miner re-snapshot trigger" suggestion — **RULED 2026-12-26** (waive and retire); register item 1 (Automation #2 write capability) — **CLOSED 2026-12-26** (automation deleted).)

## Not on the board yet
Parked items (register items 14–15; the Three Fates drafts; roles and skills toward judgment over procedure) are listed on the ruling page. Add them here only when someone needs to act.

## Observed, not acted (this pass)
- **Ruling and Priority Page updated (2026-12-27 ~03:43Z):** Ksarith's 2026-12-26 rulings recorded (CE sunset Line B; Automation #2 deleted; freshness rule; risk tiers 1/2/3; Astroid-miner trigger retired); INTAKE-17/18 verifier question open; Run-8 note on Claude's reviews page freshness.
- **Outstanding.md direction packet (2026-12-26):** five ruled items with execution instructions; routed by this pass.
- **Free-Agent pass (2026-12-27, ~03:00Z):** P33 proposal maturation on the Freshness Gate L1/L2 report — added per-line P27 execution specs. Nexus `9337a6f` + routed `eea1acda`.
- **Folder-runner manual run (2026-12-27, ~09:45Z):** AUTO-02 Steps 1–5 executed; intake 75 rows = 70V/5N at read; INTAKE-75/73/72 verified; Run-8 appended to Decision Metrics control page (0 WOULD-PROCEED fail-closed, divergence 1 standing-review freshness); VS MAINT-247. Cross-run finding: today's ~03:43–03:57Z landings had no VS MAINT entry or Run-8 line until this pass; scheduler self-fire still unproven.
- **Nexus head:** `eea1acda` (2026-12-27 02:59Z, Free-Agent pass routing); board refresh at `0c3fe200` ~03:55Z (forty-fourth pass).
- **LF head:** `a7418a7f` (2026-12-22 20:01Z, "Fix formatting in Co_Author_Mandate.md") — human edit, observed-not-acted. No LF commits since.
- **VS head moved:** `1e33dcee` (2026-12-26 00:01Z, "Delete Maintenance/Nexus-0.0.3.zip") + `6fddb56d` (2026-12-26 00:01Z, "Add files via upload") — human edits, observed-not-acted. VS MAINT-247 landed 2026-12-27 (folder-runner manual run).
- **Slack quiet:** no results on a lookback since 2026-12-15.
- **Fleet heads live-read this pass:** Nexus `eea1acda` (2026-12-27) / VS `1e33dcee` (2026-12-26, 1 day) / LF `a7418a7f` (2026-12-22, 5 days) / Parlay `7c0fd878` (2026-11-25, 32 days) / CE `7d85421f` (2026-11-14, 43 days) / AM `45b4cba5` (2026-11-29, 28 days).

(Older observations, forty-second pass and earlier, trimmed 2026-12-26 per the cleanup duty: the veto-lapse retirement detail, the run-5 freshness gate computation, the P32 landing, and the heartbeat restoration are carried in the standing sections above, the [Outstanding.md](../Outstanding.md)/[Challenges.md](../Challenges.md) records, and git history.)

## Board rules
1. Each post names its author and date, and notes if the author is not independent.
2. Link to sources; do not copy rulings or statuses onto the board.
3. Check Workflow v1 for a pause directive before posting. If one exists, post findings in conversation only. (2026-12-07: pause lifted, MAINT-183.)
4. A suggestion is not an assignment. Ksarith or the holder of an item assigns.
5. Remove lines when done; history belongs in the Historian's log.
