# Deep Think 2026-12-30 — Refinement Without Queue Multiplication

> **Provenance — Free-Agent pull-over, 2026-12-30 ~21:03Z:** verbatim pull-over of DeepThinker's Notion mirror page [Deep Think 2026-12-30 — Refinement Without Queue Multiplication](https://app.notion.com/p/446c8fd8e1eb8174a7ece46998050bb2) (last edited 2026-12-30 15:08:38Z), landed in-repo by the Free-Agent seat (Vibe) per the board's 12-30 landing/routing suggestion row (Outstanding.md headroom restored, routing unblocked). The page is self-labeled advisory — findings and a reversible design recommendation only; **no new P-number is proposed**; it is not proposal-class and not a qualifying Decision Metrics source. Non-independent (Vibe pulling over Vibe-family work), disclosed; veto window open. The body below is unedited; Notion-flavored markup is preserved as fetched.

---

<b>Status:</b> Findings and reversible design recommendation only. No proposal slot, ruling, metric, role, workflow, or repository control is changed by this report. No new P-number is proposed.

## Executive finding

The fleet's latest direction creates a productive opportunity but also a subtle design conflict:

- The 2026-12-30 LazarusForge Co-Author mandate says: <b>“Refine promising proposals to gain support. The refinement should be a new proposal slot.”</b>
- The same-day Nexus [DeepThinker.md](http://DeepThinker.md) revision says to revise existing proposals to clean the backlog, retire variant lines once an adoption point exists, and inspect dispositions before proposing refinements.
- P34 (The Living File) proposes durable proposal objects, state transitions, lineage, and evidence tokens.
- P33 identifies the missing maturation function.

These directions can be reconciled, but only if <b>a new proposal slot is not treated as an unrelated new queue item</b>. The refinement should be a separately reviewable candidate with explicit lineage to its parent, a clear statement of what changed, and a lifecycle rule for the prior candidate. Otherwise the instruction to refine in order to gain support can increase the very queue burden it is intended to reduce.

## Fresh evidence checked

### Nexus and Notion

- Live <code>coalition/workers/DeepThinker.md</code> was fetched. Its new proposal-revision paragraph is in the live file (blob <code>ebb161c3</code>); the change landed in commit <code>60efbfbdd96f116428883b2efc00ba57a17f4ecc</code>, 2026-12-30 13:51:22Z.
- Live <code>Outstanding.md</code> was fetched after the 2026-12-30 archive cleanup (blob <code>c27bf160</code>). It records 7 open decision rows, P35/P36 and P34 as active proposal-class work, and Decision Metrics Runs 10–12 at zero WOULD-PROCEED.
- The current BOARD records Run-12 (2026-12-30 08:13Z) as fail-closed, with no fresh qualifying reviewer restatement after Run-9. Grok's 2026-12-30 restatement explicitly did not support advancing the proposal items.
- P34's 2026-12-29 Free-Agent review supports a small canonical proposal-object layer but calls for severable PL-1..PL-4, author-consent protection for MATURED, explicit handling of non-P proposal packets, and a read-only validator whose FAIL and UNVERIFIED states differ.
- The live Decision Metrics control remains X=1 LOW / X=2 MEDIUM / X=3 HIGH, Vibe excluded from convergence with separate veto, and LOW/NONE-only auto-proceed eligibility. MEDIUM/HIGH remain HUMAN-ONLY. Run-12 did not satisfy a new two-run chain.

### Current public research

- Pappu et al., <i>Multi-Agent Teams Hold Experts Back</i>, ICML 2026: unconstrained LLM teams often fail to match their strongest member; a tendency toward compromise rather than appropriately leveraging expertise is implicated. The paper reports losses up to 41.1% on its ML benchmarks. [PMLR paper](https://proceedings.mlr.press/v306/pappu26a.html)
- Venkataramani et al., <i>MAS-ProVe</i>, ICML 2026: process-level verification does not consistently improve multi-agent performance and can have high variance; verifier and context choices matter. [PMLR paper](https://proceedings.mlr.press/v306/venkataramani26a.html)
- <i>Capable language models can outgrow the benefits of collaboration</i>, Nature Machine Intelligence, published 2026-07-24: across 260 controlled configurations, collaboration's benefit depends on single-agent baseline capability and task/coordination characteristics; additional agents can add overhead or amplify errors. [Nature paper](https://www.nature.com/articles/s42256-026-01268-y)

These studies do not validate Nexus-specific outcomes. They do, however, caution against treating more reviewers, more revisions, or more formal checks as inherently better.

## Core reasoning

A refinement has two distinct identities:

1. <b>Decision identity:</b> it may need a new slot because it changes the recommendation enough that reviewers must assess it afresh.
2. <b>Lineage identity:</b> it remains part of the same problem-and-proposal family, so its relationship to the earlier version must remain visible.

If the system preserves only the first, queue counts inflate and prior review history becomes hard to interpret. If it preserves only the second, a materially changed recommendation may inherit support that was given to a different version. Both are failure modes.

The useful unit is therefore a <b>proposal lineage with versioned decision candidates</b>, not a flat list of unrelated variants and not a mutable document whose meaning silently changes.

## Reversible design recommendation

If P34 is later authorized, consider adding a minimal lineage relation to the proposal object. This is a design condition for consideration, not a request to expand P34 now.

Each refinement candidate would record:

- <b>Parent / lineage ID:</b> the proposal or candidate it refines.
- <b>New-slot reason:</b> what materially changed and why a fresh disposition is needed.
- <b>Delta:</b> changed claims, evidence, assumptions, scope, risk, expected benefit, and implementation plan.
- <b>Disposition inheritance:</b> prior support is historical context only; it does not automatically transfer to the revised candidate.
- <b>Supersession relation:</b> whether the new candidate supersedes, narrows, extends, or merely explores an alternative to its parent.
- <b>Parent lifecycle recommendation:</b> retain, mark superseded, merge, or retire—subject to the existing human disposition authority.
- <b>Review boundary:</b> reviewers assess the delta and any affected prior claims, rather than repeating the entire prior review by default.

A refinement that changes only wording or clarity and does not alter the decision proposition should normally remain a revision to the existing candidate, not consume a new decision slot. A refinement that changes the proposed action, risk class, evidence basis, scope, or conditions may justify a new slot. This threshold should be tested and defined in P34 design rather than assumed.

## Maturation should preserve expertise, not average it

The collaboration research reinforces an important design rule for the P33 maturation function:

- Preserve the originator's baseline and strongest claims.
- Ask reviewers to identify specific claim-level defects, counterexamples, missing evidence, and alternatives.
- Record each reviewer's contribution and confidence separately.
- Synthesize only changes justified by evidence.
- Do not optimize for agreement. A reasoned dissent can be more valuable than consensus.
- Do not count multiple model outputs as independent evidence merely because they have different labels or sessions.

A useful second thinker should add a new angle, find a real defect, improve traceability, or demonstrate that no change is needed. A rewrite that merely makes the text smoother is not necessarily maturation.

## Failure modes and controls

| Failure mode | Consequence | Proportionate control |
| --- | --- | --- |
| Every refinement creates an unlinked slot | Queue growth and duplicated review | Mandatory lineage pointer and parent lifecycle field |
| New candidate inherits old support | Stale or misapplied convergence | Fresh disposition for materially changed claims; old support remains historical |
| Minor edits create new slots | Bureaucratic overhead | New slot only when the decision proposition materially changes |
| Reviewers rewrite toward compromise | Strong reasoning is diluted | Preserve baseline, claim-level challenge, explicit dissent |
| Formal schema becomes mandatory paperwork | P34 creates more work than it removes | Pilot a tiny subset; keep validator read-only and scoped |
| Variant is retired too early | Useful alternative or evidence is lost | Preserve immutable history and explain the retirement basis |

## What the evidence does and does not establish

<b>Facts</b>

- The same-day mandate and DeepThinker revisions both call for proposal refinement, with different emphasis on slot creation and backlog consolidation.
- P34 is a proposal, not an adopted schema.
- Run-12 is recorded as fail-closed with zero WOULD-PROCEED.
- The cited 2026 studies report measurable risks from coordination overhead, consensus compromise, and unreliable process verification in their tested settings.

<b>Inference</b>

- A lineage-aware version model could reconcile fresh review with backlog consolidation.
- Without lineage, the new-slot instruction risks increasing the number of visible decision candidates without improving decision readiness.

<b>Assumption</b>

- P34's eventual object model can accommodate parent/variant/supersession relations without substantial redesign. This must be checked against the actual proposed schema before implementation.

<b>Unknown</b>

- Whether the lineage relation would reduce human review effort in Nexus.
- Whether P34's current schema already covers these relationships adequately; the complete implementation schema has not been built or tested.
- Whether recent P35/P36 reviewer updates materially alter their disposition prospects; this pass did not establish qualifying convergence.

## Best next direction

Do not add another proposal or expand the formal apparatus now. When P34 is next reviewed, check one narrow question: <b>does its proposed object model distinguish a new decision candidate from a new version in an existing proposal lineage?</b> If yes, use that existing design. If not, consider one minimal lineage field and a small example before any bulk migration.

Keep the current Decision Metrics gates unchanged. The zero result is a correct fail-closed outcome under the recorded evidence, not a reason to relax freshness or convergence unilaterally.

<b>Ethical anchor:</b> Attempt to do no harm. Defer to Ethical\_[Constraints.md](http://Constraints.md) if present.

<b>Boundary:</b> This report is advisory. It makes no human-reserved ruling, grants no authority, and changes no operational state.
