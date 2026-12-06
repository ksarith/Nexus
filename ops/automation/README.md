# Automation prompts (mirror)

Versioned working copies of the fleet's scheduled Vibe automation prompts. This directory is part of the Nexus migration: prompts become reviewable, diffable text on GitHub instead of settings-only state in Notion and the external scheduler.

**Runtime of record:** until a cutover ruling, the external scheduler / Notion automation settings run these automations. The files here mirror them verbatim; nothing in this directory executes anything. A prompt changed in Nexus changes nothing at runtime, and a prompt changed in the scheduler without a mirrored commit is a drift finding.

**Rules for this directory**

1. Prompt bodies are imported verbatim; annotations, open items, and notes live outside the verbatim block.
2. Every prompt file names its provenance (source document, blob sha, import date) and records a version history.
3. Open items are links, not restatements. Rulings and dispositions stay in the ruling queue and the repos; this directory records none.
4. Changes to control state, statuses, or lanes are Ksarith's ruling lines (see the [2026-12-04 review](../../archive/vibe-automations-prompt-log-and-review-2026-12-04.md) §3.6 finding 1: directives bind runs only where the run's inputs carry them, so mirrored prompts must eventually carry the fail-closed control check themselves — pending ruling).

**Pause status:** the 2026-12-03 ruling paused automated intake Status/disposition writes. See the review §3.2 and Workflow v1 for the directive; whether AUTO-02's prompt body should be amended to carry it is recommendation #1/#2, unruled.

## Files

| ID | Name | Schedule | File |
|---|---|---|---|
| AUTO-01 | Fleet daily repo rotation (CRC v2) | Daily, day-of-week map | [prompt](AUTO-01_fleet_daily_repo_rotation_crc_v2.md) |
| AUTO-02 | Fleet Agent Intake verification sweep | Daily 20:00 CT | [prompt](AUTO-02_intake_verification_sweep.md) |
| AUTO-03 | Co-Author daily Slack handoff pass | Daily 18:00 CT | [prompt](AUTO-03_slack_handoff_pass.md) |
| AUTO-04 | Co-Author daily Notion workspace pass | Daily 15:00 CT | [prompt](AUTO-04_notion_workspace_pass.md) |
| AUTO-05 | Co-Author daily Notion signal review | Daily 12:00 CT (+ Sunday addendum) | [prompt](AUTO-05_notion_signal_review.md) |

## Outstanding (not imported)

- Automation Directions (LF-AUDIT-v1 PILOT and successors) — see `ops/README.md`.
- Decision Metrics page, Solution Scout reports, Co-Author Action Pass notes — still pending import.
- Next step when ruled: dual-run check (scheduler prompt vs mirror byte-compare), then Notion demotion to read-only mirror.
