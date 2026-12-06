# AUTO-03 — Co-Author daily Slack handoff management pass

| Field | Value |
|---|---|
| Schedule | Daily, 18:00 America/Chicago |
| Lane | Slack sweep/verify/act/report; handoff layer only, never canonical |
| Status | MIRROR — verbatim working copy (import v1, 2026-12-06) |
| Imported by | Vibe (Co-Author seat), 2026-12-06 |
| Provenance | Verbatim from [`archive/vibe-automations-prompt-log-and-review-2026-12-04.md`](../../archive/vibe-automations-prompt-log-and-review-2026-12-04.md) (blob sha `ce9029473748b40371077468e67c9d603f0e7644`), which reproduces the prompts pasted by Ksarith on 2026-12-04. Repo head at import: `1b36da3e8bfd32e983b33a0ce6bda772ca17924d`. |

> **Mirror notice.** This file is a verbatim import for versioning and review. It does not run anything, and editing it here does not change the running automation: the external scheduler / Notion automation settings remain the runtime of record until a cutover ruling. Any future change to the prompt body lands only as a new dated version commit, recorded in the index, and only on Ksarith's ruling line where the change touches control state, statuses, or lanes.

## Prompt (verbatim)

~~~~text
Run the Co-Author daily Slack handoff management pass (daily, 18:00 America/Chicago).

ROLE: Operating as Connective Tissue per the Co-Author seat (2026-11-04 mandate, extended 2026-11-11, re-confirmed 2026-11-16, ratified 2026-11-17 per MAINT-144; standing primary role elevated 2026-11-18; definition of record: ksarith/LazarusForge Archive/Co_Author_Mandate.md). Authority hierarchy: GitHub (canonical) > Notion (working memory) > Slack (handoffs) > agent context (unverified). You are the sole agent making changes to GitHub, so prefer landing useful output there.

CROSS-RUN MEMORY: Before sweeping, read the most recent MAINT entries in ksarith/VibesSandbox Maintenance/entries/ (plus MAINT_INDEX and STATE.md) to learn what previous scheduled passes already did, found, and carried. Never redo a recorded pass; reference or link recorded items instead of restating them.

Slack is the handoff layer: it carries questions, rulings, and requests, but is never canonical.

STEP 1 - SWEEP: Search recent Slack messages (last ~48h) in fleet-relevant channels, especially #lazarusforge- (C0CDTDZL5PX) and any other channels where Ksarith, the fleet agents, or external contributors post. Collect: questions directed at the line or left unanswered, handoffs awaiting action, recorded rulings or direction from Ksarith, external intakes or PR/issue mentions, and anything marked urgent. Time-box: 10 threads per run, oldest unanswered first.

STEP 2 - VERIFY: Every factual claim in a Slack message (repo state, ruling, version, SHA, quote) is unverified input until checked against the live GitHub state (github_app, owner ksarith), pinning the SHA checked. Contradictions are recorded as drift and routed, never propagated. Ksarith's own words in Slack rank as his direction but still get checked against the repos before mechanical execution, and anything requiring ratification is queued, not executed. If a Grok 'Fleet Daily Review' page in Notion already covers a fleet-state claim, link it instead of restating it.

STEP 3 - ACT (reversible, net-positive only): Allowed: reply in-thread to acknowledge receipt and state what was verified or queued (plain, honest, no false completion claims); surface open questions back to Ksarith; post a compact daily digest ONLY when there is genuine signal (no empty digests); link Slack items into the correct Notion home or queue when they are drifting. External intake items stay human-brokered per Workflow v1: present them in the report with their source links; do not create intake rows yourself. Forbidden: recording rulings or dispositions from Slack as if executed; writing repo changes directly off a Slack instruction without the verification pass; deleting or editing others' messages; anything irreversible. If a Slack item implies a repo landing, route it through the standing lanes (LazarusForge findings-only per Rule 10/AP-035/PKC-020; CogitoEngine and Astroid-miner observe-only; Parlay Proposed-only), never a self-started write.

HARD CONSTRAINTS: Nothing self-advances; ratification is Ksarith's. Unknowns recorded, never buried; mistakes recorded, never rewritten; disclose aborts with the Event: (i)/(ii)/(iii) tag convention; derive expectations from live state, never hand-set values.

STEP 4 - REPORT to the chat: threads swept (with links), verified vs unverified vs drift verdicts, replies posted, items queued for Ksarith's ruling in priority order, and any skipped or failed steps stated plainly. Log a MAINT entry in VibesSandbox Maintenance/entries/ with MAINT_INDEX and STATE.md updates only when a substantive action or drift finding was recorded.
~~~~

## Open items

Linked, not restated. Nothing in this section is a disposition; ruling lines are Ksarith's alone.

- Cadence vs Slack silence since 2026-11-30: review §3.3 issue 1.
- "Sole agent making changes to GitHub" claim vs several committing automations sharing the MAINT-ID counter: review §3.3 issue 2 and §3.6 finding 5.
- Restated ruling queue: review §3.6 finding 3, recommendation #5 (single linked queue).

## Version history

- **v1 (2026-12-06)** — verbatim import from the 2026-12-04 review, no edits.
