# AUTO-01 — Fleet daily repo rotation (CRC v2)

| Field | Value |
|---|---|
| Schedule | Daily; day-of-week scope map in prompt body |
| Lane | CRC v2 rotation across five repos; Mon/Thu observe-only, Tue/Fri VibesSandbox standing lane, Wed Parlay lifecycle, Sat/Sun LazarusForge passes |
| Status | MIRROR — verbatim working copy (import v1, 2026-12-06) |
| Imported by | Vibe (Co-Author seat), 2026-12-06 |
| Provenance | Verbatim from [`archive/vibe-automations-prompt-log-and-review-2026-12-04.md`](../../archive/vibe-automations-prompt-log-and-review-2026-12-04.md) (blob sha `ce9029473748b40371077468e67c9d603f0e7644`), which reproduces the prompts pasted by Ksarith on 2026-12-04. Repo head at import: `1b36da3e8bfd32e983b33a0ce6bda772ca17924d`. |

> **Mirror notice.** This file is a verbatim import for versioning and review. It does not run anything, and editing it here does not change the running automation: the external scheduler / Notion automation settings remain the runtime of record until a cutover ruling. Any future change to the prompt body lands only as a new dated version commit, recorded in the index, and only on Ksarith's ruling line where the change touches control state, statuses, or lanes.

## Prompt (verbatim)

~~~~text
Run the fleet daily repo rotation (CRC v2). Base discipline: fetch https://raw.githubusercontent.com/ksarith/VibesSandbox/main/Maintenance/CUSTODIAN_CYCLE_PROMPT.md and follow its role declaration (fetch the live Auditor_Protocols.md version, never assume one), bootstrap (live heads of the five ksarith repos vs the last-recorded heads in Maintenance/STATE.md, entries/ recount with no-gaps check, parked-row recount from Admin/Progress_Log.md, Things_We_Got_Wrong.md read as live constraints), correction rules (standing fix-pass lane ONLY, MAINT-145 landing guard, expectations derived from composed/live state never hand-set, one coherent commit per task, post-push verification sweep, event-tag disclosures per the MAINT-80 convention), Decision Brief escalation pattern for anything not a standing-lane correction, halt-and-escalate list, and report format. The day-of-week scope map below overrides the CRC prompt's Tue/Fri default.

- Monday: CogitoEngine — review-and-observe ONLY per the human's 2026-11-05 ruling: run the checklist read-only, deposit findings and a Decision Brief proposal for anything non-trivial; NO landings, no record-layer or contract changes.
- Tuesday: VibesSandbox — full standing lane: review plus standing-lane corrections allowed.
- Wednesday: Parlay — work only through Parlay's own governance lifecycle (GOVERNANCE v0.6, PARLAY-006): nothing self-advances; fixes land as Proposed entries citing their verification, never enacted without Ksarith's ratification.
- Thursday: Astroid-miner — review-and-observe ONLY: checklist read-only, findings plus proposals; include the preregistered re-snapshot trigger check (fires on a second external PR/issue or resumed upstream commits).
- Friday: VibesSandbox — full standing lane, second touch of the week.
- Saturday: LazarusForge deep-care pass (higher care): full checklist PLUS augmented LF checks — Unknowns.md liveness and blocking-unknown gating, MAINT_INDEX/entries continuity no-gaps recount, event-tag recurrence read, Intake Log recount, dead-link class scan, T1 100,000-byte size census, template-conformance spot check; standing-lane corrections allowed; every non-mechanical item becomes a Decision Brief, never a self-started landing.
- Sunday: LazarusForge light pass + fleet carryover: verify Saturday's work landed clean, report open rulings owed to the human, gated holds, and the next-touch queue across all five repos; no landings.

For every run: derive every check expectation from the composed or live state, never hand-set values. If any step fails or the harness errors mid-run, report exactly what was done, what failed, and what remains owed; never claim an unrun step. Log the run as a MAINT entry in VibesSandbox Maintenance/entries/ with MAINT_INDEX and STATE.md updates, and end with the section-7 report.
~~~~

## Open items

Linked, not restated. Nothing in this section is a disposition; ruling lines are Ksarith's alone.

- Reconciliation of this prompt with `CUSTODIAN_CYCLE_PROMPT.md` §1 on whether Monday/Thursday runs may deposit proposals for CogitoEngine and Astroid-miner: review §3.1 issue 1, recommendation #3. Owed to Ksarith.
- Quiet-run entry convention (one carry line vs full entry): review §3.6 finding 2, recommendation #6. Changes a maintenance convention; ruling owed.
- Coverage: five repositories in scope; fleet is eight plus Nexus: review §3.1 issue 5 and §3.6 finding 6.
- The fetched `CUSTODIAN_CYCLE_PROMPT.md` is effectively part of this prompt: review §3.1 issue 4.

## Version history

- **v1 (2026-12-06)** — verbatim import from the 2026-12-04 review, no edits.
