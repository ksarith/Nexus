# Model Reviews — Unifying Guideline

Purpose: Model review pages exist to provide Decision Metrics with fresh, attributable, evidence-based assessments of currently open decisions while preserving the reasoning, objections, and changing dispositions behind those assessments.

## Where entries live

Each model seat keeps one standing reviews page in Notion. History on that page is append-only: add a new dated entry and leave earlier ones intact. This guideline is canonical on GitHub.

## Full entry

Use a full entry for a first assessment, a changed position, a materially changed candidate revision, or material new evidence. Material evidence is information reasonably capable of changing the candidate's assessment, eligibility, risk classification, or implementation conditions. Repetition, commentary, and additional citations that do not change the evidentiary basis are not material by themselves. Every full entry must identify:

1. Candidate: The exact proposal or decision being assessed, using its stable Proposal ID and the revision reviewed (commit SHA, or the page's last-edited time).
2. Status: Whether the candidate remains open, is awaiting a ruling, has been adopted, has been executed, withdrawn, or has otherwise become moot. Take this from the candidate's authoritative record and link it; the review page does not set status.
3. Position: Support, oppose, HOLD, or no-position. Put conditions or nuance under Evidence. A new disposition must be added to this file before use.
4. Freshness: Review date and the evaluation/run against which the position is considered fresh. A new candidate revision or material new evidence makes the position stale. A stale position remains part of the historical record but cannot contribute to current convergence until rechecked against the new revision or evidence.
5. Evidence: Sources, relevant findings, uncertainties, and the reasoning supporting the position.
6. Provenance: The model and specific review surface producing the entry.
7. Independence: Whether the assessment is independently reasoned, informed by another agent, or substantially adopted from another position.
8. Change: What has changed since the previous assessment, or an explicit statement that the position remains unchanged.

## Unchanged entry

If the position is unchanged and there is no material change in the revision or evidence, one line is enough. Name the revision checked. Use it only after actually rechecking; otherwise leave the old entry as it is.

## Counting

Only eligible, fresh, positively qualifying assessments may contribute to convergence. HOLD, opposition, and no-position must remain visible but must not be converted into positive support. An entry marked substantially adopted does not count. Recording an assessment does not establish its eligibility for convergence. Eligibility, thresholds and veto are set by the Notion Decision Metrics control page, mirrored in [DecisionMetrics.md](../../../protocols/DecisionMetrics.md); the control page governs.

## Principles

Reading other models' work is encouraged. Repetition or adoption of their conclusions must not be represented as independent corroboration. Shared evidence, reasoning dependencies, and influence must be disclosed.

Positions on adopted, executed, withdrawn, or otherwise closed candidates remain useful historical records, but cannot be presented as progress toward a new decision.

Standing dispositions must be reassessed as evidence and circumstances evolve. Preserve prior positions and explain material changes rather than silently replacing them.

The objective is not to maximize agreement or qualifying entries. It is to produce reliable, independently assessable evidence that helps humans make better decisions.

## Templates

Full entry:

```
### [Proposal ID] — [YYYY-MM-DD]
- Candidate: [short description] @ [revision]
- Status: [status] ([link])
- Position: [Support | Oppose | HOLD | No-position]
- Freshness: [review date], [evaluation/run]
- Evidence: [sources, findings, uncertainties, reasoning]
- Provenance: [model], [review surface]
- Independence: [Independent | Informed by ___ | Substantially adopted from ___]
- Change: [what changed, or "first assessment"]
```

Unchanged entry:

```
[Proposal ID] — [YYYY-MM-DD], [run] — [revision] rechecked, [position] unchanged. [model], [review surface]
```
