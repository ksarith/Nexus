# Automation prompts (mirror)

Versioned working copies of the fleet's scheduled Vibe automation prompts. The scheduled-task settings are the runtime of record; this directory mirrors them verbatim so prompts are reviewable, diffable text on GitHub.

**Rules for this directory**

1. Prompt bodies are mirrored verbatim from the runtime; annotations, open items, and notes live outside the verbatim block.
2. Every prompt file names its provenance (source, blob sha or runtime capture, import date) and records a version history; superseded verbatim texts are preserved by their GitHub commit links.
3. Open items are links, not restatements. Rulings and dispositions stay in the ruling queue and the repos; this directory records none.
4. Change order: a runtime prompt change is mirrored here in the same session it is made, with the change list and authority named in the version history. A runtime change without a mirrored commit is a drift finding (watch: the Nexus issue tracker).

**v2 state (2026-12-06):** AUTO-01 through AUTO-05 were amended at the runtime under Ksarith's standing authority grant of 2026-12-06, implementing the 2026-12-04 review's recommendations #1, #2, #3, #7 and parts of #5/#6 (see each file's version history). AUTO-02 was resumed only after its read-only Step 3 was verified live. The 2026-12-03 pause on intake status/disposition writes is now carried inside the prompts themselves (fail-closed), so it binds even when a run never reads Workflow v1.

**Pause status:** the 2026-12-03 ruling paused automated intake Status/disposition writes. AUTO-02 now runs read-only by construction; AUTO-04/05 fail closed to read-only toward intake whenever the pause directive is present. Lifting the pause is Ksarith's ruling line.

## Files

| ID | Name | Schedule | File |
|---|---|---|---|
| AUTO-01 | Fleet daily repo rotation (CRC v2) | Daily 02:00 CT, day-of-week map | [prompt](AUTO-01_fleet_daily_repo_rotation_crc_v2.md) |
| AUTO-02 | Fleet Agent Intake verification sweep | Daily 20:00 CT | [prompt](AUTO-02_intake_verification_sweep.md) |
| AUTO-03 | Co-Author daily Slack handoff pass | Mon/Wed/Fri 18:00 CT | [prompt](AUTO-03_slack_handoff_pass.md) |
| AUTO-04 | Co-Author daily Notion workspace pass | Daily 15:00 CT | [prompt](AUTO-04_notion_workspace_pass.md) |
| AUTO-05 | Co-Author daily Notion signal review | Daily 12:00 CT (+ Sunday addendum) | [prompt](AUTO-05_notion_signal_review.md) |
| AUTO-06 | Forge Review Queue Monday check | Mondays 09:00 CT | [prompt](AUTO-06_forge_review_queue_monday_check.md) |

## Related

- [Decision Metrics snapshot 2026-12-06](../decision-metrics-snapshot-2026-12-06.md) — dated snapshot; the Notion page remains the live control surface.
- The 2026-12-04 review: [archive](../../archive/vibe-automations-prompt-log-and-review-2026-12-04.md).

## Outstanding (not imported)

- Automation Directions (LF-AUDIT-v1 PILOT and successors) — see `ops/README.md`.
- Solution Scout reports, Co-Author Action Pass notes — still pending import.
