# AUTO-01 — Fleet daily repo rotation (CRC v2)

| Field | Value |
|---|---|
| Schedule | Daily, 02:00 America/Chicago; day-of-week scope map in prompt body |
| Lane | CRC v2 rotation across five repos; Mon/Thu observe-only (no proposals, per CRC §1), Tue/Fri VibesSandbox standing lane, Wed Parlay lifecycle, Sat/Sun LazarusForge passes |
| Status | Operative folder text at v2.2 (2026-12-13): under the 2026-12-13 folder-runner change the daily task runs this folder's text, so the v2.1/v2.2 wording here is what the runtime executes; the scheduled-task settings remain the runtime of record |
| Imported by | Vibe (Co-Author seat), 2026-12-06 |
| Provenance | v2 text copied verbatim from the live runtime task (scheduled_tasks) on 2026-12-06; v1 from [`archive/vibe-automations-prompt-log-and-review-2026-12-04.md`](../../archive/vibe-automations-prompt-log-and-review-2026-12-04.md) (blob `ce9029473748b40371077468e67c9d603f0e7644`) where applicable. |

> **Mirror notice.** The scheduled-task settings are the runtime of record; this file mirrors the live prompt for versioning and review. Editing here does not change the runtime, and a runtime change without a mirrored commit here is a drift finding. Future changes land as a new version commit in this file first, then the runtime update, then the mirror refresh — or the reverse order, disclosed. **v2.1 (2026-12-07) used the commit-first order with the runtime update still owed:** the organizer session's toolset had no scheduled_tasks access, so the v2.1 prompt text below was the proposed runtime text, not yet the live one. **Folder-runner update (2026-12-13):** the daily runtime task now executes this whole folder, so this file's text is operative, not a passive mirror; v2.2 below was drafted directly here and reaches the runtime at its next run.

## Prompt (verbatim, v2.2 — operative folder text as of 2026-12-13)

~~~~text
AUTOMATION PROMPT v2.2 (2026-12-13). Amended under Ksarith's 2026-12-07 ratifications (Ruling and Priority Page Status Register items 4 and 13). Item 4 (applied v2.1, 2026-12-07): the Monday and Thursday 'NO landings' lines read 'no landings in the reviewed repo; the run's own entry is expected' — the rotation's own VibesSandbox MAINT bookkeeping entry is not barred by the observe-only ruling. Item 13 remainder (applied v2.2, 2026-12-13): the RUN HEADER and SHARED DAILY HEAD SNAPSHOT conventions below. All v2 content otherwise unchanged. Provenance, version history, and the verbatim v1/v2 texts: ksarith/Nexus ops/automation/AUTO-01_fleet_daily_repo_rotation_crc_v2.md. Do not edit this prompt except via a versioned commit there.

RUN HEADER (item 13): begin every run report with a header line giving both the UTC time and the America/Chicago local time, e.g. 'Run header: 2026-12-13T08:00Z / 02:00 CT'.

SHARED DAILY HEAD SNAPSHOT (item 13): at bootstrap, after verifying the live heads of the five ksarith repos, record them once as the day's shared head snapshot — a dated line in the run's MAINT entry and in Maintenance/STATE.md. Same-day fleet passes (AUTO-02, AUTO-04, AUTO-07) use that snapshot as the shared head reference instead of each recomputing independently; a pass re-captures live heads only when the snapshot is missing, unreadable, or skew is suspected, and discloses which reference it used.

Run the fleet daily repo rotation (CRC v2). Base discipline: fetch https://raw.githubusercontent.com/ksarith/VibesSandbox/main/Maintenance/CUSTODIAN_CYCLE_PROMPT.md and follow its role declaration (fetch the live Auditor_Protocols.md version, never assume one), bootstrap (live heads of the five ksarith repos vs the last-recorded heads in Maintenance/STATE.md, entries/ recount with no-gaps check, parked-row recount from Admin/Progress_Log.md, Things_We_Got_Wrong.md read as live constraints), correction rules (standing fix-pass lane ONLY, MAINT-145 landing guard, expectations derived from composed/live state never hand-set, one coherent commit per task, post-push verification sweep, event-tag disclosures per the MAINT-80 convention), Decision Brief escalation pattern for anything not a standing-lane correction, halt-and-escalate list, and report format. The day-of-week scope map below overrides the CRC prompt's Tue/Fri default.

- Monday: CogitoEngine — review-and-observe ONLY per the human's 2026-11-05 ruling, as recorded in CUSTODIAN_CYCLE_PROMPT §1 (assessment only; no proposals, no landings owed there): run the checklist read-only and report findings to the human in the run report; NO proposals, no landings in the reviewed repo; the run's own entry is expected — no record-layer or contract changes. Anything needing a disposition is a report item for Ksarith, never a Decision Brief targeting those repos.
- Tuesday: VibesSandbox — full standing lane: review plus standing-lane corrections allowed.
- Wednesday: Parlay — work only through Parlay's own governance lifecycle (GOVERNANCE v0.6, PARLAY-006): nothing self-advances; fixes land as Proposed entries citing their verification, never enacted without Ksarith's ratification.
- Thursday: Astroid-miner — review-and-observe ONLY per the human's 2026-11-05 rulings, as recorded in CUSTODIAN_CYCLE_PROMPT §1 (assessment only; no proposals owed there): checklist read-only, findings reported to the human; include the preregistered re-snapshot trigger check (fires on a second external PR/issue or resumed upstream commits); NO proposals, no landings in the reviewed repo; the run's own entry is expected.
- Friday: VibesSandbox — full standing lane, second touch of the week.
- Saturday: LazarusForge deep-care pass (higher care): full checklist PLUS augmented LF checks — Unknowns.md liveness and blocking-unknown gating, MAINT_INDEX/entries continuity no-gaps recount, event-tag recurrence read, Intake Log recount, dead-link class scan, T1 100,000-byte size census, template-conformance spot check; standing-lane corrections allowed; every non-mechanical item becomes a Decision Brief, never a self-started landing.
- Sunday: LazarusForge light pass + fleet carryover: verify Saturday's work landed clean, report open rulings owed to the human, gated holds, and the next-touch queue across all five repos; no landings.

For every run: derive every check expectation from the composed or live state, never hand-set values. If any step fails or the harness errors mid-run, report exactly what was done, what failed, and what remains owed; never claim an unrun step. Log the run as a MAINT entry in VibesSandbox Maintenance/entries/ with MAINT_INDEX and STATE.md updates, and end with the section-7 report.
~~~~

## Open items

Linked, not restated. Nothing in this section is a disposition; ruling lines are Ksarith's alone.

- ~~AUTO-01 'NO landings' wording nit~~ **resolved in v2.1** (2026-12-07): Monday and Thursday lines amended per Ksarith's ratified register item 4 wording; runtime adoption mooted by the 2026-12-13 folder-runner change (see the mirror notice).
- ~~Register item 13 remainder (shared daily head snapshot; UTC + local run headers)~~ **resolved in v2.2** (2026-12-13): both ratified conventions drafted into the operative folder text.
- Quiet-run entry convention (one carry line vs full entry): review §3.6 finding 2, recommendation #6. Changes a maintenance convention; ruling owed.
- Coverage: five repositories in scope; fleet is eight plus Nexus: review §3.1 issue 5 and §3.6 finding 6.
- The fetched `CUSTODIAN_CYCLE_PROMPT.md` is effectively part of this prompt: review §3.1 issue 4.

## Version history

- **v2.2 (2026-12-13, operative folder text under the folder-runner change)** — register item 13 remainder (Ksarith's 2026-12-07 ratifications), drafted by a Free-Agent session (non-independent, disclosed): RUN HEADER convention (UTC plus America/Chicago local time in every run report header) and SHARED DAILY HEAD SNAPSHOT convention (bootstrap records the five live heads once as the day's shared snapshot in the MAINT entry and STATE.md; same-day passes read it instead of recomputing). No ruling content changed; additive only.
- **v2.1 (2026-12-07, mirror-side only; runtime update pending)** — register items 4 + 13 lane (Ksarith's 2026-12-07 ratifications; commit-first order per the mirror notice, runtime not reachable from the organizer session's toolset): the ratified wording nit applied to the Monday and Thursday lines ('no landings in the reviewed repo; the run's own entry is expected'); prompt header updated to v2.1 with the authority named. The v2 verbatim text is preserved at commit [`80bde5fd`](https://github.com/ksarith/Nexus/blob/80bde5fd4508e8f1f03b8dd19cd24a203d520902/ops/automation/AUTO-01_fleet_daily_repo_rotation_crc_v2.md).
- **v2 (2026-12-06, live at runtime)** — amended under Ksarith's standing authority grant (chat, 2026-12-06), implementing the review's recommendations: Monday/Thursday lines reconciled to CUSTODIAN_CYCLE_PROMPT §1 (live sha dbb966c6: observe-only, no proposals), resolving the review §3.1 issue-1 discrepancy in favor of the recorded ruling. The v1 verbatim text is preserved at commit [`c5a4401`](https://github.com/ksarith/Nexus/blob/c5a4401426f3ed005fe69aa12a328c12a61c0e7e/ops/automation/AUTO-01_fleet_daily_repo_rotation_crc_v2.md).
