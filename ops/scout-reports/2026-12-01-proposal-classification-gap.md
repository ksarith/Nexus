# Solution Scout — 2026-12-01 — Proposal Classification Gap

> **Provenance:** Verbatim working copy of the Notion page [Solution Scout — 2026-12-01 — Proposal Classification Gap](https://app.notion.com/p/429c8fd8e1eb81a1875ae49b6570c010), fetched 2026-12-12 and landed in Nexus `ops/scout-reports/` by Vibe (Free Agent session). The Notion page remains the live working surface; later edits there are not re-mirrored automatically. Tooling, not doctrine: nothing in this report is an adopted decision.

---

## Authorization Record

**Authorized by Ksarith** on 2026-12-01.

Trial status: **ACTIVE**

- Scope: Read-only shadow classification of new Fleet Agent Intake rows.
- Duration: 14 days from authorization or next 10 new intake rows, whichever comes first.
- Start date: 2026-12-01.
- Labels (applied only in Solution Scout reports): Proposal | Review / Audit | Operational Report | Research / Experiment | Permissions / Capability Investigation | Intake / Reconciliation | Other / Ambiguous.
- Rules: Record reason + proposal-convergence eligibility for each row. No source-row edits, no schema changes, no Decision Metrics updates, no status changes.
- Owner for shadow register: Solution Scout (Grok or successor).
- Success / failure / stop criteria remain as written in §7 of the original proposal.

Next action: Begin shadow labels on the first new intake row after this authorization (or the next daily review cycle).

## 1. Executive signal

The Fleet Agent Intake data source currently combines proposals with daily fleet reports, repository audits, research/intake briefs, and permissions investigations. Its schema has no artifact-classification property, while the Decision Metrics page says it computes convergence for "proposal-class rows." This creates an avoidable classification dependency: proposal identity must be inferred from titles and page contents rather than read from a stable field. A bounded shadow-classification trial can test whether an explicit artifact type would improve proposal discovery and convergence calculations before any schema or workflow change is considered.

**Outcome:** Ready-to-trial proposal for a read-only, two-week shadow classification. No source records or schemas were changed.

## 2. Problem statement and evidence

**Problem:** Fleet Agent Intake has one shared intake/verification lifecycle but stores materially different artifact types. The database schema currently contains Intake, Repository, Source Agent, Head SHA Pinned, Status, Ruling Owed, Verification Notes, Verified Findings, and Refuted Findings. It contains no Artifact Type / Proposal Class property.

**Direct observations:**

- A read-only query of the current data source returned 20 rows (INTAKE-1 through INTAKE-20).
- At least three rows are explicitly proposals by title: INTAKE-2, INTAKE-4, and INTAKE-13.
- Other rows include daily reviews, repository integrity audits, a permissions investigation, a blocked automation-direction report, and repository-review/intake-reconciliation records.
- The Decision Metrics page explicitly scopes its convergence calculation to "proposal-class rows" in Fleet Agent Intake and the Forge External Review Queue, but the Fleet Agent Intake schema does not expose a property that identifies that class.
- The Fleet Operations Hub already records a near-duplicate pair: INTAKE-17 and INTAKE-18 share the same title, repository, pinned SHA, and audit direction version; INTAKE-18's verification notes say it was created 27 minutes later. The Hub flags this for human reconciliation.

**Sources:**

- [Fleet Operations Hub](https://app.notion.com/p/421c8fd8e1eb81d8850df76d14d52977) — current open-item note on INTAKE-17/18 and the workflow/queue distinction; fetched 2026-12-01.
- [Fleet Agent Intake — Workflow v1](https://app.notion.com/p/421c8fd8e1eb81dd8b6ce5ff243a9d98) — statuses describe New → Verified → Relayed → Recorded/Refuted; human ruling remains controlling; fetched 2026-12-01.
- [Decision Metrics — Agent Convergence Auto-Proceed (v0.1, ARMED)](https://app.notion.com/p/428c8fd8e1eb81baa319e09d943c24cf) — convergence is defined for proposal-class rows and only verified-or-later signals count; Activation is OFF; fetched 2026-12-01.
- [Proposed Action — Fleet Review → Notion Intake Automation](https://app.notion.com/p/423c8fd8e1eb817b85cbd76d4e9d6da9) — contains an existing duplicate-avoidance proposal (A4: do not restate items already in an open intake row); Status Verified, Ruling Owed Yes.
- [Directions Proposal — Notion-Hosted Automation Directions (Outline Draft 3)](https://app.notion.com/p/427c8fd8e1eb81a29846f5422e496d37) — verified but unratified; rollout conditional on permissions evidence.

**Existing work / duplicate check:** The duplicate-prevention idea is already present in INTAKE-4 amendment A4, so this report does not re-propose it. The classification gap is distinct: A4 addresses duplicate submissions, not how proposal rows are distinguished from reports and investigations for convergence calculations.

## 3. Baseline and cost of inaction

**Baseline:** 20 current Fleet Agent Intake rows; heterogeneous record types; no explicit artifact-classification property. The Decision Metrics page must therefore rely on some non-schema interpretation to determine which rows are proposals.

**Cost of inaction:** A proposal-discovery or convergence sweep may include non-proposals, omit proposals whose titles are not explicit, or require repeated manual interpretation. This can distort the signal presented to the human and create unnecessary review work. The exact frequency and time cost are not yet measured.

**Important qualification:** The current Decision Metrics page is explicitly Activation OFF and compute-only. This report does not claim an auto-proceed has occurred or that the classification gap has already caused an incorrect disposition.

## 4. Options compared

| Option | Benefit | Trade-off / risk |
| --- | --- | --- |
| A. Keep current approach | No changes or added work | Classification remains implicit; repeat interpretation is needed |
| B. Two-week shadow classification (recommended) | Tests categories and ambiguity without changing the database or workflow | Small temporary review burden; does not itself automate classification |
| C. Add an Artifact Type property immediately | Makes classification explicit and queryable | Premature schema change before categories and edge cases are tested; requires human approval and downstream metric review |

## 5. Recommended solution

Run Option B first. For each new Fleet Agent Intake row over 14 days (or the next 10 rows, whichever comes first), assign a shadow label in the Solution Scout report only:

- Proposal
- Review / Audit
- Operational Report
- Research / Experiment
- Permissions / Capability Investigation
- Intake / Reconciliation
- Other / Ambiguous

Record the reason and whether the item should count toward proposal convergence. Do not change source rows, add properties, update the Decision Metrics page, or alter any status. At the end, report category distribution, ambiguous cases, false-positive/false-negative examples, and whether a stable Artifact Type property is justified.

If the trial shows repeated ambiguity or material counting risk, a separate proposal can request a schema addition and a corresponding update to the metric's inclusion rule. If categories are easy to infer and no meaningful errors occur, retain the existing schema.

## 6. Scorecard

| Metric | Score | Rationale |
| --- | --- | --- |
| Evidence E | 3/3 | Direct schema inspection, 20-row query, and explicit proposal-class language in Decision Metrics |
| Impact I | 2/3 | Could materially improve proposal filtering and reduce review noise; actual error rate is not yet measured |
| Feasibility F | 3/3 | Read-only shadow labels can be maintained in reports with existing access |
| Reversibility R | 3/3 | Stop the trial; no source records or schema are changed |
| Burden B | S (1) | Estimated small manual classification effort per cycle; not yet measured |

**Priority arithmetic:** (2 × 2) + 3 + 3 + 3 − 1 = **12/15 — P1**.

**Confidence:** Medium. Confidence is high that the schema lacks an explicit type field and the intake is heterogeneous; confidence is medium that this causes material misclassification because no historical convergence error has yet been demonstrated.

## 7. Small reversible trial

**Owner:** Human approval granted by Ksarith on 2026-12-01 (see Authorization Record above); Solution Scout maintains the shadow register in its own dated reports.

**Duration:** 14 days or 10 new intake rows, whichever comes first.

**Steps:**

1. Classify each new intake row using the seven shadow labels.
2. Record the evidence for the label and whether it is eligible for proposal-convergence counting.
3. For ambiguous cases, preserve the ambiguity rather than force a label.
4. At the end, compare shadow labels with the current title/body-based interpretation.

**Success criteria:**

- Every trial row receives a defensible label or an explicit Ambiguous designation.
- Proposal-class inclusion decisions can be explained from source content.
- Any disagreement or potential false inclusion/exclusion is recorded with examples.
- The trial adds no more than an estimated 2 minutes per row; record actual time where practical.

**Failure / redesign criteria:**

- Categories overlap so often that reviewers cannot apply them consistently.
- The labels add effort without changing any proposal inclusion decisions.
- The trial creates a second competing source of truth.

**Stop condition:** Stop early if the labels cannot be applied consistently after the first five rows, or if the trial begins to require source edits or workflow changes.

**Rollback:** Discontinue shadow labels; leave all source pages, database properties, statuses, and metrics untouched.

## 8. Dependencies, risks, counterevidence, unknowns

- **Dependency:** Access to Fleet Agent Intake and the Decision Metrics page during the trial.
- **Risk:** The classification scheme itself may become bureaucratic. Keep it to one label per row and permit Ambiguous.
- **Counterevidence:** Current Decision Metrics Activation is OFF; a human is still required to activate any future auto-proceed. The classification gap is not evidence that the current metric has executed an incorrect action.
- **Existing safeguard:** INTAKE-4 amendment A4 already proposes duplicate checks; INTAKE-17/18 demonstrates a concrete duplicate case. This report deliberately avoids duplicating that proposal.
- **Unknown:** Whether current proposal convergence calculations have actually misclassified any row, how much time manual classification consumes, and whether the proposed labels will remain stable across reviewers.

## 9. Human decision requested

Authorize or decline the 14-day / 10-row read-only shadow-classification trial. No database schema, workflow, status, proposal, or automation change is requested at this stage.

## 10. Provenance and limitations

- Notion source pages and the Fleet Agent Intake data source were read directly on 2026-12-01. The row count and schema statements are direct observations from a read-only query and schema fetch.
- Notion page verification metadata is not equivalent to independent corroboration. This analysis is a single-agent synthesis and is not an independent review.
- The connected GitHub repository listing returned no repositories in this run, so no live GitHub repository or commit claims are made here. The selected opportunity is grounded in Notion data and did not require GitHub access.
- Scores are reasoned estimates, not measured outcomes. No trial has yet been run and no performance improvement is claimed.
- No Fleet Agent Intake rows, source pages, schemas, workflow rules, permissions, GitHub repositories, or automation settings were changed.

**Ethical anchor:** Attempt to do no harm. Defer to Ethical_Constraints.md if present.

**Disposition:** Shadow-classification trial authorized by Ksarith on 2026-12-01 (see Authorization Record above). Trial only: no schema, workflow, status, or metric change is adopted, ratified, or enacted.
