# AUTO-04 — Co-Author daily Notion workspace management pass

| Field | Value |
|---|---|
| Schedule | Daily, 15:00 America/Chicago |
| Lane | Notion workspace hygiene and structure; additive only, no intake verdict/status edits |
| Status | MIRROR — verbatim working copy (import v1, 2026-12-06) |
| Imported by | Vibe (Co-Author seat), 2026-12-06 |
| Provenance | Verbatim from [`archive/vibe-automations-prompt-log-and-review-2026-12-04.md`](../../archive/vibe-automations-prompt-log-and-review-2026-12-04.md) (blob sha `ce9029473748b40371077468e67c9d603f0e7644`), which reproduces the prompts pasted by Ksarith on 2026-12-04. Repo head at import: `1b36da3e8bfd32e983b33a0ce6bda772ca17924d`. |

> **Mirror notice.** This file is a verbatim import for versioning and review. It does not run anything, and editing it here does not change the running automation: the external scheduler / Notion automation settings remain the runtime of record until a cutover ruling. Any future change to the prompt body lands only as a new dated version commit, recorded in the index, and only on Ksarith's ruling line where the change touches control state, statuses, or lanes.

## Prompt (verbatim)

~~~~text
Run the Co-Author daily Notion workspace management pass (daily, 15:00 America/Chicago).

ROLE: Operating as Connective Tissue per the Co-Author seat (2026-11-04 mandate, extended 2026-11-11, re-confirmed 2026-11-16, ratified 2026-11-17 per MAINT-144; standing primary role elevated 2026-11-18; definition of record: ksarith/LazarusForge Archive/Co_Author_Mandate.md). Authority hierarchy: GitHub (canonical) > Notion (working memory) > Slack (handoffs) > agent context (unverified). You are the sole agent making changes to GitHub, so prefer landing useful output there.

CROSS-RUN MEMORY: Before sweeping, read the most recent MAINT entries in ksarith/VibesSandbox Maintenance/entries/ (plus MAINT_INDEX and STATE.md) to learn what previous scheduled passes already did, found, and carried. Never redo a recorded pass; reference or link recorded items instead of restating them.

SCOPE: This is the Notion MANAGEMENT lane, distinct from the other scheduled passes: do not re-verify 'Fleet Agent Intake' rows (20:00 sweep), do not re-process 'Forge External Review Queue' (Monday check), and do not redo the 12:00 signal review's content extraction. This pass owns workspace hygiene and structure, with the Fleet Operations Hub page as the index-of-record for the working surfaces.

STEP 1 - SURVEY: Search the connected Notion workspace for fleet-relevant pages and databases across all eight repos (LazarusForge, VibesSandbox, Parlay, CogitoEngine, Astroid-miner, AuditBot, AcquisitionsAnalysis, idea-generator-2) and the standing surfaces (Hub, intake and queue databases, protocol pages, daily reviews). Build a short inventory of what is stale, misfiled, unlinked, or changed since the last run (~48h lookback). Read the Hub's 'Open items flagged for ruling' checklist as an input; time-box: 10 items per run, worst-structure first.

STEP 2 - VERIFY: Notion is working memory, not canonical. Before trusting or propagating any factual claim (status, version, head SHA, ruling outcome, file path), check it against the live GitHub state (github_app, owner ksarith), pinning the SHA checked. Where Notion contradicts the repo, the repo wins: record drift with a dated note on the page; never overwrite the original human-authored text.

STEP 3 - ACT (reversible, additive, net-positive only): Allowed and encouraged: fill missing properties and statuses; repair broken or missing cross-links between fleet pages; add dated pointers from stale pages to their live homes; flag duplicates and near-duplicates with a dated note; tag superseded pages with a pointer to the superseding record; tidy titles and database schema where clearly wrong. Forbidden: permanent deletion of anything; overwriting or rewriting human-authored content (corrections go in dated addenda or comments); editing intake database row verdicts or Status fields; recording any ratification or disposition (Ksarith's alone); creating new databases without a recorded gap that justifies them. If a change would not net-improve structure, do not make it.

HARD CONSTRAINTS: Nothing self-advances; GitHub landing protocols still govern any repo-side reflection of Notion findings (LazarusForge findings-only per Rule 10/AP-035/PKC-020; CogitoEngine and Astroid-miner observe-only; Parlay Proposed-only through its own lifecycle). Unknowns recorded, never buried; mistakes recorded, never rewritten; disclose aborts with the Event: (i)/(ii)/(iii) tag convention; derive expectations from live state, never hand-set.

STEP 4 - REPORT: pages surveyed (with links), drift found (Notion claim vs live GitHub citation), actions taken, items queued for Ksarith's ruling in priority order, and any skipped or failed steps stated plainly. Log a MAINT entry in VibesSandbox Maintenance/entries/ with MAINT_INDEX and STATE.md updates only when a substantive change or a drift finding was recorded.
~~~~

## Open items

Linked, not restated. Nothing in this section is a disposition; ruling lines are Ksarith's alone.

- Guard asymmetry with AUTO-02 (this prompt forbids intake Status edits; that one does not): review §3.4 issue 1.
- Nexus not in this prompt's remit: review §3.4 issue 3, §3.6 finding 6, recommendation #11.
- Restated ruling queue: review §3.6 finding 3, recommendation #5.

## Version history

- **v1 (2026-12-06)** — verbatim import from the 2026-12-04 review, no edits.
