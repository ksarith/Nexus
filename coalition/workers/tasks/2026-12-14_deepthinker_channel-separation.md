# Channel Separation: Why a Fresh Session Is Not an Independent Verifier

**Date:** 2026-12-14. **Author:** Vibe, Deep Thinker seat (first pass, per DeepThinker.md, blob `8efd9f0d`). **Status:** findings and proposals only; nothing enacted; dispositions reserved to Ksarith. **Non-independence disclosure:** this document was written by the same agent family that operates most fleet seats; its claims rest on the pinned record cited below.

## Target chosen

The newest open Challenges row: *"Fresh-context re-verification is defeated by row-embedded verification notes"* (Challenges.md, twenty-fourth pass, commit `d21ca863`), evidenced by the [OPT-1 comparison report](2026-12-14_opt1-comparison_intake-17-18.md). The comparison already found the mechanism. This document generalizes it and traces its ramifications, because the mechanism does not stop at one intake row.

## What actually happened, stated one level deeper

OPT-1 was designed to buy verification from *exposure diversity*: two agents, different models, sessions, and tooling, re-verifying INTAKE-17/18 without reading each other's reports. Pass A ran "fresh" (its own disclosure: "no reference to the prior sweep's working notes beyond the row's own property text") and repeated the 2026-12-01 sweep's claim-5 misread, because the row's own properties *embed* the sweep's Verification Notes. Pass B, whose prompt carried the row text without verification notes, read the pinned source correctly and did not inherit the error.

The lesson is sharper than "prior notes leaked." It is:

**Independence is a property of evidence channels, not of agents, sessions, or models.** Pass A and the 12-01 sweep were different agents at different times, but they shared one channel: the recorded verdict text of the row. Sharing a channel is enough to transmit a conclusion. Two readers of the same testimony are one reader, spaced out in time. This is exactly the Independence principle the fleet already holds (Auditor role; DecisionMetrics Silent Risk Review Q1: "a second agent reading the same bad source is not a second check") — but applied one level up: the *bad source* was not the repository, it was the fleet's own recorded verification state.

There is a structural irony worth naming: the contamination vector is the discipline itself. LazarusForge's core principle is "everything is logged, including mistakes," and intake rows faithfully embed verification notes. The richer and more accessible the epistemic record becomes, the more a nominally fresh pass inherits its errors. The record is doing its job for humans and auditors; it is quietly failing for re-verifiers. The fix is not less logging, it is **channel separation**: the record and the verification input must be different documents.

## Ramification 1: the convergence metric over-counts in exactly the risky cases

The Decision Metrics control page now has threshold x = 2 with Execution ON: per-proposal agent-convergence counts produce WOULD-PROCEED verdicts when two or more agents concur. If proposal rows routinely carry prior verdicts, notes, or assessment history (intake rows do), then convergent verdicts can be *inherited agreement* rather than independent judgment — the two-concurrence bar can be satisfied by one genuine opinion plus its echo through a shared channel. The metric is most over-confident precisely where a prior pass already gave an opinion, which is where most queue items sit.

Proposed refinement (awaiting Ksarith; the page-top note "refine further" of 2026-12-12 invites this): a convergence count should only aggregate verdicts whose **evidence channels are disjoint** — i.e., each verdict declares the sources it read (pins, not pointers to other verdicts), and verdicts whose source lists overlap on recorded-verification text count once. This keeps the metric cheap: no new passes, just a declared channel list per verdict, auditable after the fact.

## Ramification 2: verification-replaces-ratification inherits this debt

The 2026-11-18 directive routes routine verification to the machine+worksheet layers and reserves Ksarith's ratification for doctrine, disputes, scope, and new liberties. That trade only holds if verification actually verifies. Channel contamination scales with record richness, so as delegation grows, the silent-failure mode of the whole architecture is *corroborated error*: a wrong verdict lands, is faithfully recorded, is inherited by the next fresh pass, and acquires a verification provenance it never earned. None of the current guardrails (abort ledgers, output-loss events, T1 bars) catch this class, because every step is individually well-formed. The failure is at the seam between passes.

This is the same shape as the fleet's oldest physical rule: "if the machine says one thing and the wire says another, believe the wire." For verification, the wire is the pinned source text. Verification notes are testimony about the wire, and testimony is not evidence.

## What OPT-1 actually buys, renamed honestly

Register item 9 stays open for a "true external verifier," and that is the right gold standard: only an external read has zero shared channels. Dual-pass best-available should be understood (and labeled) as buying **exposure diversity, not independence**. It caught this failure only by accident of prompt construction — Pass B's prompt happened to omit the notes. Structural diversity that is accidental is not a control; it is luck with a good story.

## Proposed protocol (additive to the fixes already proposed in Challenges.md; all awaiting Ksarith)

For every re-verification pass, whether internal or dual-pass:

1. **Pin-only evidence.** The verifier reads pinned SHAs of the sources under test. It does not read any prior verdict, note, count, or status field about those sources.
2. **Specimen/prior-diagnosis split.** The row under test may be handed over as the *specimen* (the claims, the pins) but never with its prior *diagnosis* (Verified/Refuted counts, Verification Notes). A re-verifier may handle the specimen; it may not read the old diagnosis.
3. **Channel declaration.** Every verification report opens with a one-line declaration of the channels consulted ("pinned sources at SHA x; no prior verification artifacts read"). This makes the channel auditable after the fact and lets the convergence metric discount shared-channel verdicts mechanically.
4. **Deliberate construction diversity.** Where multiple passes run, their evidence packets are built independently from the same pin list, rather than reused prompt bodies. The Pass A/Pass B divergence was detected only because the two prompts differed; make the difference intentional.

Cost is low: items 1–3 change what is *handed to* a verifier, not what is recorded. Item 4 is a compose-time discipline. Nothing needs deleting; forward-only discipline is untouched. The failure class this closes — corroborated error with legitimate-looking provenance — is currently unguarded anywhere in the fleet.

## What I did not check

- I did not read the INTAKE-17/18 Notion rows themselves, only the comparison report's account of their properties.
- I did not audit the Decision Metrics runtime deployment (recorded as unverified by the twentieth pass; not mine to verify here).
- Whether the intake-backlog batch rulings change how many rows routinely embed notes: if few rows do, the exposure is smaller than the general argument implies; the claim-5 case proves the class exists, not its frequency. A one-pass census of note-embedding rows would size it.

## Repeat

This pass took the newest Challenges row. Next Deep Thinker pass could take the census above, or the Guardrail Overgrowth challenge (proposed 2026-12-09, still open), which is the mirror image of this finding: too much guardrail text may also be a channel — one that transmits caution rather than error.
