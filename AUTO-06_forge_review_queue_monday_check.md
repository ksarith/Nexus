# AUTO-06 — Forge Review Queue Monday check

| Field | Value |
|---|---|
| Schedule | Mondays, 09:00 America/Chicago (task name says "daily check"; the schedule is weekly) |
| Lane | Findings-only weekly check of the Notion Forge External Review Queue against live LazarusForge text; the sole EIP Class C automated-processing exception (EIP-001); no writes anywhere; verified findings reported to Slack #lazarusforge-, recording deferred to a human-present session |
| Status | MIRROR — verbatim working copy (v1) |
| Imported by | Vibe (Co-Author seat), 2026-12-06 |
| Provenance | Verbatim from the live runtime task; also recorded in [`archive/vibe-automations-prompt-log-and-review-2026-12-04.md`](../../archive/vibe-automations-prompt-log-and-review-2026-12-04.md) (blob `ce9029473748b40371077468e67c9d603f0e7644`) where applicable. |

> **Mirror notice.** The scheduled-task settings are the runtime of record; this file mirrors the live prompt for versioning and review. Editing here does not change the runtime, and a runtime change without a mirrored commit here is a drift finding. Future changes land as a new version commit in this file first, then the runtime update, then the mirror refresh — or the reverse order, disclosed.

## Prompt (verbatim, v1)

~~~~text
Forge Review Queue check (weekly, Mondays 09:00 America/Chicago) — findings-only, NO REPO WRITES. This check is the sole automated-processing exception under the External Intake Protocol Class C interim (Admin/External_Intake_Protocol.md, landed 2026-11-02); its tool boundary is prompt-level and disclosed (EIP-001). Permit-list: read the Notion 'Forge External Review Queue' database and READ the live LazarusForge repository (github_app, owner ksarith, repo LazarusForge); do not write, commit, create, edit, or delete anything in the repository, Notion, or any other system. For any queue entry with new external-review findings not yet recorded: (1) verify each finding against the live repository text before accepting it; (2) report verified findings to the human governing authority via Slack channel C0CDTDZL5PX (#lazarusforge-), including per finding the owning file and the exact live-text citation; (3) recording verified findings into the repository (owning-file sidecar Resolution Log, findings-only per Rule 10/AP-035, PKC-020: no dispositions, no version bumps, no status changes) is DEFERRED to a human-present session — do not record them yourself. Time-boxed trial per the human's 2026-11-02 C3 ruling: ~4 weeks, review due around 2026-11-30 — at that point report usage evidence with counts broken out per intake class (Class A, B, C separately; pre-landing intakes noted as such so the trial is not over-credited), plus checks run, findings verified, and value delivered, so the human can rule on keeping, adjusting, or retiring the pipeline.
~~~~

## Open items

Linked, not restated. Nothing in this section is a disposition; ruling lines are Ksarith's alone.

- The trial's review was due ~2026-11-30 (2026-11-02 C3 ruling): usage evidence with per-class counts is owed so Ksarith can rule on keeping, adjusting, or retiring the pipeline. See the Nexus issue tracker.
- Not covered by the 2026-12-04 review's §2 verbatim set; imported 2026-12-06 from the live runtime task.

## Version history

- **v1 (imported 2026-12-06)** — verbatim from the live runtime task, unchanged.
