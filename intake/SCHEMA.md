# Fleet Agent Intake — Schema

Source of truth for the intake surface (originally the Notion database).

## Properties

| Property | Type | Notes |
|----------|------|-------|
| **Intake** | Title | Primary title of the intake (usually the review title) |
| **Intake ID** | Auto-increment | Sequential ID (INTAKE-n) |
| **Intake Date** | Date | Date of the intake |
| **Source Agent** | Select | Grok, ChatGPT, Claude, Gemini, Copilot, Other |
| **Repository** | Select | LazarusForge, VibesSandbox, Parlay, CogitoEngine, Astroid-miner, AuditBot, AcquisitionsAnalysis, idea-generator-2, Fleet-wide |
| **Status** | Status | New → Verified → Relayed → Recorded / Refuted |
| **Head SHA Pinned** | Text | Repo head the review claimed to run against |
| **Verified Findings** | Number | Count of findings confirmed against live text |
| **Refuted Findings** | Number | Count of findings that failed verification |
| **Verification Notes** | Text | Sweep notes, citations, skew disclosures |
| **Ruling Owed** | Checkbox | Whether a human ruling is still required |

## Provenance (optional, filled at import)

Recorded when a Notion page is exported into Nexus, to make later reconciliation possible. Leave blank where unknown; do not backfill by guessing. These are not working fields and need no upkeep after import.

| Field | Notes |
|-------|-------|
| Notion URL | Source page URL |
| Notion Page ID | Source page identifier |
| Notion Last Edited | As shown in Notion at export |
| Exported On | Date the page was copied into Nexus |
| Exported By | Agent or person who did the export |
| Completeness | Full / Partial (say what is missing) |

## Status groups (as defined in Notion)

- **to_do**: New
- **in_progress**: Verified, Relayed
- **complete**: Recorded, Refuted

Default status on creation: **New**.

## Design principles carried forward

- Repositories remain canonical.
- Findings-only by default unless explicitly authorized otherwise.
- Near-duplicates and attribution mismatches are flagged for human ruling rather than auto-merged.
- Verification is against live repo text at the time of the sweep; skew is disclosed, not hidden.
