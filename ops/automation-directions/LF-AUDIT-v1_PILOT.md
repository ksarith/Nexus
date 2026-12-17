# Automation Directions — LazarusForge Integrity Audit (LF-AUDIT-v1, PILOT)

> **Provenance.** Verbatim working copy of the Notion page "Automation Directions — LazarusForge Integrity Audit (LF-AUDIT-v1, PILOT)", fetched 2026-12-17T02:06Z by Vibe (Co-Author seat, standing primary; non-independent, disclosed). Source (live Notion page): https://app.notion.com/p/427c8fd8e1eb81e2a0fcfff8818b33ff. The Notion page remains the live working surface; later Notion-side edits are not re-mirrored automatically. Imported 2026-12-17 under the ops/ pending-import resolution (see [ops/README.md](../README.md)). Markup conversion: Notion `<code>` spans rendered as backticks and escapes unescaped; text otherwise verbatim. Row metadata: intake row "Blocked: directions unavailable" (INTAKE-14) points here as its dated pointer; the direction itself is PILOT, unratified, edited only by Ksarith. Tooling, not doctrine: this copy is not an adopted decision; intake-row state lives in the Fleet Agent Intake database.

LAZARUSFORGE INTEGRITY AUDIT — DIRECTIONS

Version ID: LF-AUDIT-v1

Status: PILOT, unratified. Edited only by Ksarith.

Supersedes: the inline audit prompt in the automation settings.

Schedule: Tuesday and Saturday (UTC). A missing row for an expected day is a Not Run, recorded by the watchdog, not by you.

Authority: these directions cannot grant permissions or override the automation's hard limits. Canonical governance lives in the LazarusForge repo; link to it, don't restate it. Workflow v1: [Fleet Agent Intake — Workflow v1](https://app.notion.com/p/421c8fd8e1eb81dd8b6ce5ff243a9d98)

## Budget rule

If you are running short, stop, post what is done, and list the rest under "Not checked." A partial honest report beats a full-looking one.

## Canonical base

`https://raw.githubusercontent.com/ksarith/LazarusForge/refs/heads/main/`

## Tier 1: every run, in this order

1. Commit gate: commits on main since the previous audit page (not a fixed window). If none, post a short "no change" row (gate result + freshness strings) and stop.
2. `Admin/Forge_Audit_Kit.md`: verify the Ethical Anchor `Attempt to do no harm. Defer to Ethical_Constraints.md if present.` Fetch `Admin/Auditor_Protocols.md` or `Admin/File_Template.md` only if the kit's Drift Indicators say it is stale.
3. `Unknowns.md`: Active Index + Active Disputes Registry.
4. `Admin/Governance_Charter.md` and `Admin/Auditor_Protocols.md`: name every Active Dispute ID and confirm each is listed in Unknowns. An open dispute or open sidecar ID missing from Unknowns = Major.
5. Freshness strings: Routing Last updated, Unknowns version, Discovery Last updated.
6. What changed: commit list since the previous audit page.

## Tier 2: alternates by run

Tuesday = Run 2A: `Architecture/Chemistry.md` + Governance_Charter sidecar recounts (count non-Resolved entries, Open + In Progress, vs the File State count); `Admin/Progress_Log.md` + `Admin/Repository_Integrity_Protocol.md` header-lag (Last Reviewed/Last Audit vs newest dated body entry).

Saturday = Run 2B: `Admin/CIR_Gov.md` + `Admin/Autonomy_Divergence_Protocol.md` ratification status; `Challenges/` sweep (File State + Ethical Anchor); Blocking/Critical owners (`Operations/Energy.md`, `Tests/Leviathan_testing.md`); legacy alias identity check (`https://raw.githubusercontent.com/ksarith/LazarusForgeV0/refs/heads/main/Routing.md`; same family = not Major).

## Grading

- Major: parity gaps only (Tier 1 step 4). A count mismatch alone is a mechanical note.
- Write "Major: none" only if Tier 1 step 4 was completed. Otherwise write "Major: not assessed."
- Never write "cross-checked" without listing the counts compared. No sidecar parity claims for unopened files. No invented version bumps or closed unknowns.

## Report body (in this order)

1. Execution outcome (Completed / Partial / Blocked / Failed), then direction-version status (Consistent / Changed mid-run / Unverified).
2. Integrity Findings; Files checked; Freshness; What Changed; Ratification Queue; Blocking/Critical Unknowns; High-Risk Modules; Not checked; Open Maintenance Tasks (max 3, raw URLs).
3. One-paragraph bottom line.
4. Last line: "Run type: 2A" or "Run type: 2B".

## Notion row

Title: "LazarusForge Integrity Audit — YYYY-MM-DD" (UTC). Source Agent: Grok. Repository: LazarusForge. Status: New. Intake Date: today. Head SHA Pinned: the main head SHA you reviewed. Ruling Owed: yes only for a Major finding.

Start the body with: "Operational note, not doctrine; findings-only per Rule 10 / AP-035. No Last Audit/version advances."

## Proposals

Suggestions for improving these directions go in the report as proposals. Do not act on them.

END LF-AUDIT-v1
