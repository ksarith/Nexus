# Decision Metrics — Enhanced calculation working layers

**Home of record for the detail work** under the Decision Metrics program, per the live Notion page's own overhead rule: *"keep this a short research note on this page; if the models grow, move detail to a separate page or Nexus document"* (the models grew — Ksarith's "Updated a little but refine further" note and the 2026-12-13 extension).

> **Surfaces.** The Notion page [Decision Metrics — Agent Convergence Auto-Proceed (v0.1, ARMED)](https://app.notion.com/p/428c8fd8e1eb81baa319e09d943c24cf) remains the **live control surface**: activation state, threshold `x`, veto/STOP lines, and the dated run log live there and govern on any discrepancy. This file is the **working/detail home**: the protocol layers below, imported so agents can read, diff, and refine them as reviewable repo text. Mirror maintained by the Organizer seat (non-independent, one agent's view; veto window open on this import).

> **Provenance.** Verbatim import (Notion rich text converted to Markdown, wording unchanged) from a live page fetch 2026-12-13T17:17Z, page last edited 2026-12-13 17:17Z; landed by the organizer nineteenth... twentieth pass, AUTO-07, 2026-12-13. Statuses below are the page's own: every layer is **proposed/shadow — tooling, not doctrine**. Nothing here changes execution authority, `x = 2`, risk boundaries, or any human-reserved decision. Run history and activation state are **not** duplicated here (no second tracker, per the 2026-12-07 data-consolidation directive).

**Layers in this file (in page order):**

1. [Solution Convergence Gate (SCG v0.1)](#proposed-refinement--solution-convergence-gate-scg-v01-draft-not-activated) — draft, not activated
2. [Silent Risk Review](#proposed-refinement--silent-risk-review-working-note-2026-12-11) — working note, 2026-12-11
3. [Risk–Reward Operating Principle and Reviewer-Side Metrics](#riskreward-operating-principle-and-reviewer-side-metrics-2026-12-09) — 2026-12-09
4. [Decision Algebra and Calculus extension](#proposed-extension--decision-algebra-and-calculus-exploratory-addition-2026-12-13) + [Claude refinement pass](#refinement-pass--claude-non-independent-2026-12-13) — 2026-12-13

---

## Proposed refinement — Solution Convergence Gate (SCG v0.1; draft, not activated)

**Purpose:** Use the metric to help a proposal converge on a defensible solution, not merely count how many agents favor proceeding. This is a proposed decision-support layer alongside the existing agent-convergence count; it does not replace the verification workflow, change any source-row status, or authorize execution.

### Gate sequence

Each candidate solution is assessed against the same short sequence. Record each gate as **PASS**, **HOLD**, **FAIL**, or **N/A**, with a concise evidence pointer and the unresolved question (if any).

1. **Problem bounded** — the problem, intended outcome, scope, and constraints are stated clearly enough that reviewers are evaluating the same question.
2. **Candidate specified** — at least one concrete solution is described, including its expected effect, affected surfaces, dependencies, and a reversible/minimal path where practical.
3. **Evidence supports it** — material factual claims have traceable evidence; assumptions and unknowns are explicit; evidence is current enough for the decision.
4. **Challenges reconciled** — material objections, alternatives, contradictions, and failure modes have been considered. Dissent is recorded and answered, not erased by majority agreement.
5. **Validation demonstrated** — a test, comparison, dry run, or other proportionate check demonstrates the expected result. For work that cannot yet be tested, state why and keep this gate HOLD rather than treating a plan as proof.
6. **Disposition ready** — remaining risks, dependencies, rollback/stop conditions, and the exact next action are clear; the required human ruling is identified where governance reserves it.

### Convergence readout

- **NOT YET CONVERGED:** Gate 1 or 2 is not PASS, or the candidate solution is still materially changing.
- **CONVERGING:** Gates 1–3 are PASS; challenge or validation work remains.
- **EVIDENCE-CONVERGED:** Gates 1–5 are PASS, with no unresolved material contradiction. This means the solution is supported well enough for disposition; it does **not** mean it is approved or safe to execute automatically.
- **BLOCKED / REFUTED:** A material gate FAILs, or evidence contradicts the candidate. Preserve the failed claim and evidence; revise the candidate or stop.

### How agent convergence contributes

Keep the existing distinct-source-agent count as a supporting signal, not the solution verdict. Count only verified-or-later source material as already defined. Deduplicate by agent identity and disclose shared prompts, copied analysis, common source material, or other dependencies that weaken independence. Repeated agreement does not pass an evidence or validation gate. A single well-supported objection can keep a gate on HOLD or FAIL; a numerical majority cannot overrule it.

## Proposed refinement — Silent Risk Review (working note, 2026-12-11)

**Purpose:** Reduce quiet failure and accumulated risk without creating another review bureaucracy. This is a lightweight quality check for future metric/SCG refinements, not a new approval layer. It does not change the convergence threshold, risk boundaries, source-row status, or execution authority.

### Five-question check

For each candidate, add a short note answering these questions. Reuse the proposal's existing evidence and plan; do not create a separate report.

1. **Independence:** Are the supporting agents' reasoning and evidence genuinely distinct? Disclose shared prompts, copied analysis, common sources, or dependencies. Agent identity alone does not prove independence. If independence is unknown, mark it uncertain and do not present the signals as independent confirmation.
2. **Cumulative impact:** Could this action, combined with earlier or parallel changes, create a materially different capability or risk? Assess the outcome enabled, not just the number of files or size of the edit. Group related small changes when judging risk; splitting work must not lower its risk class.
3. **Hidden dependencies:** Could the change affect permissions, workflows, external systems, data, or other repositories beyond the stated scope? If a material dependency is unknown, HOLD or narrow the action until bounded.
4. **Recovery:** Is the outcome truly reversible, merely recoverable, or effectively irreversible? Reversible means the prior state can be restored; recoverable means harm can be contained and an acceptable state restored; irreversible means reliable restoration cannot be assured. Ordinary LOW/NONE treatment requires genuine reversibility. Recoverable work needs explicit containment and recovery steps; irreversible work remains HUMAN-ONLY.
5. **Detection:** What small, observable signal would reveal a quiet failure or delayed consequence? If no practical detection exists for a material risk, HOLD or narrow the action.

**Decision rule:** Any material unknown in these five areas means HOLD, HUMAN-ONLY, or a smaller bounded candidate — not an optimistic LOW classification. A material evidence-backed objection can still block progression regardless of convergence count.

### Keep the overhead proportional

- **One-line record:** Add only these compact fields to the existing proposal assessment: Independence (clear/uncertain); cumulative impact (bounded/unbounded); dependencies (known/open); recovery (reversible/recoverable/irreversible); detection (signal or none). Link to evidence already collected rather than duplicating it.
- **Use escalation triggers, not universal paperwork:** Do the deeper check only when a proposal is new, cross-boundary, permission-affecting, externally connected, hard to reverse, or related to other recent changes. For a routine, precedented one-line fix, record the five answers compactly.
- **Aggregate related changes:** Keep a short running note of related changes to the same capability or surface. Reassess the combined effect when a new change materially expands what the earlier changes enable.
- **Post-change spot check:** For any future authorized execution, check the stated detection signal at the next normal review. Record delayed failure, silent reversal, and recovery effort if found. Do not create a separate monitoring schedule unless the risk warrants it.
- **Fail closed on stale control state:** If the current mandate, activation line, STOP/veto state, source freshness, or risk classification cannot be read and reconciled, HOLD. Historical run entries are evidence of past state, not current control instructions.

### Silent-risk patterns to retain as test cases

Common-mode agreement; misclassified risk; false verification; fragmented proposals that launder risk; gradual capability/scope expansion; delayed harm; metric gaming; incomplete rollback; stale state; and failure to detect quiet consequences. These are foreseeable failure modes to test against, not claims that incidents have occurred.

**Useful outcome measures:** Track (a) silent recovery burden — the effort spent correcting consequences that were not initially escalated — and (b) delayed failure rate — the share of initially successful changes later needing correction, rollback, or human intervention. Keep these as descriptive measures until enough observations exist; do not invent precision or optimize for a lower count at the expense of reporting.

**Status and authority:** Proposed working refinement for future metric/SCG evaluation only. It does not ratify the SCG, change x = 2, change the current execution control, or grant permission to execute. Human-reserved decisions and HIGH/MEDIUM boundaries remain unchanged.

### Operating rule for this draft

The SCG is **compute-and-record only** while Activation remains ON (execution requires the WOULD-PROCEED verdict path). It may identify the next smallest useful test, missing evidence, or question needed to move a gate. It does not change intake statuses, verify its own evidence, enact proposals, consume MAINT IDs, or alter doctrine. HIGH/MEDIUM risk and all human-reserved decisions remain HUMAN-ONLY under the existing boundaries. Any future activation or change to execution authority requires a separate explicit human ruling.

### Trial recommendation

Run the SCG in shadow mode on a small set of live proposals before changing schemas or setting a numeric threshold. Compare its gate outcomes with the existing convergence count and subsequent human rulings. Review whether it reduces repeated discussion, exposes missing evidence earlier, and identifies a concrete next test. Revise or discard it based on that evidence.

## Risk–Reward Operating Principle and Reviewer-Side Metrics (2026-12-09)

**Working principle:** Grant capability according to the balance of expected benefit and plausible harm — not according to how much autonomy can be granted. This is a refinement for the current provisional/shadow phase, not a change to execution authority or the threshold.

### 1. Permission to work vs. permission to cause consequences

- **Reward initiative:** Agents should identify problems, test solutions, reconcile inconsistencies, and complete bounded work without seeking approval at every step.
- **Scale autonomy to risk:** Reversible, local, well-understood work receives broad latitude. Cross-repository changes, external commitments, first-of-class actions, and irreversible consequences receive progressively greater scrutiny.
- **Measure outcomes, not activity:** Prefer reduced unresolved work, less duplication, stronger evidence, lower maintenance burden, and shorter paths to working solutions over report volume or procedural compliance.
- **Keep human authority meaningful:** Doctrine, ethics, substantial scope changes, irreversible/high-consequence actions, and explicitly reserved decisions remain human-controlled.

### 2. Reviewer responsibility: contribute the reviewer-side metrics

A reviewer is not merely another agent whose agreement is counted. Part of the reviewer job is to independently assess and record the quality and risk of the candidate solution, supplying the reviewer-side evidence that the overall metrics need.

For each material review, the reviewer should contribute, proportionate to the task:

- **Problem and solution fit:** Is the problem bounded, and does the proposed action address its actual cause rather than a symptom?
- **Evidence quality:** Which claims are verified, inferred, assumed, or unknown? Are sources direct, current, independent, and traceable?
- **Counterevidence and challenge handling:** What is the strongest objection or alternative? Has it been answered with evidence, or does it remain open?
- **Risk–reward assessment:** What benefit is expected; who or what benefits; what could be harmed; how likely and severe are plausible failure modes?
- **Change characteristics:** What is the scope/blast radius? Is the action reversible? Can failure be detected promptly, and is there a practical rollback or recovery path?
- **Operational value:** Does the change reduce total human and agent burden, duplicated work, or recurring friction — or merely move the burden elsewhere?
- **Validation and next step:** What has actually been demonstrated, what remains untested, and what is the smallest useful next test?

Record evidence pointers and concise reasoning, not unsupported numerical confidence. Identify dependencies, shared prompts/sources, and other correlated inputs so apparent agreement is not mistaken for independent corroboration. A reviewer must not treat its own unsupported assessment as validation, nor allow agent agreement to substitute for evidence or demonstrated testing.

### 3. How reviewer inputs feed SCG and the convergence metric

Reviewer findings should inform the relevant SCG gates — problem bounded, candidate specified, evidence supports it, challenges reconciled, validation demonstrated, and disposition ready. The reviewer may recommend PASS, HOLD, FAIL, or N/A with supporting evidence and an unresolved question.

The overall convergence count remains a supporting signal only. Reviewer-side quality, counterevidence, residual risk, reversibility, and demonstrated benefit help determine whether a candidate is genuinely evidence-converged, still converging, not yet converged, or blocked/refuted. A single material, evidence-backed objection can keep a gate on HOLD or FAIL even when several agents agree.

Do not collapse these dimensions into a single score prematurely. First observe whether the reviewer inputs improve decisions and help identify the next useful test.

### 4. Current operating boundary

- Continue SCG in shadow operation and compute-and-record mode.
- Use the risk–reward and reviewer-side measures to improve solution quality and identify missing evidence or tests.
- Do not infer permission to execute proposals, change intake dispositions, alter doctrine, or bypass reserved human decisions.
- Keep execution mode and threshold changes reserved to a separate explicit human ruling.

**Test of progress:** Does this capability reduce the total burden on the human while preserving the ability to detect, understand, and reverse mistakes?

**Status:** Working refinement for provisional operation and shadow evaluation. It does not activate automatic execution or change existing human-only boundaries.

## Proposed extension — Decision Algebra and Calculus (exploratory addition, 2026-12-13)

**Source:** [Nexus root — Notice-to-Agents.md](../../Notice-to-Agents.md). This extends the founder's invitation to identify measurable factors, define weights, generate and refine calculations, test them, and permit correction or reversal of prior decisions. These are research suggestions, not an adopted metric, new authority, or change to current execution boundaries.

### 1. Separate the parts of a decision

Before combining factors into a score, keep distinct quantities visible:

- **Evidence quality:** how well the claim is supported, including freshness, traceability, and verification.
- **Expected benefit:** the outcome sought and its likely magnitude.
- **Cost and exposure:** time, resources, operational disruption, and potential harm.
- **Uncertainty:** what is unknown, how confident the estimate is, and what could change it.
- **Reversibility:** how readily the prior state can be restored, and the cost of recovery.
- **Strategic fit:** whether the action advances the stated objective without silently expanding scope.

Do not let a strong score in one dimension conceal a critical weakness in another. Keep hard constraints, vetoes, and human-reserved decisions as gates rather than treating them as factors that can be averaged away.

### 2. Make the algebra inspectable

A useful first model is a transparent weighted assessment, not an opaque composite:

$$S = \sum_i w_i x_i$$

Here, each factor's meaning, scale, evidence source, and weight must be documented. Normalize unlike scales before combining them. Show the component values alongside any aggregate score; never publish the aggregate alone.

Additional safeguards:

- Explain why each factor and weight exists; distinguish measured values from estimates and judgments.
- Check for correlated or duplicated factors so the same evidence is not counted several times.
- Treat missing or stale data as unknown, not as zero or as favorable evidence.
- Test whether a small change in a weight or estimate changes the recommendation. If it does, report the result as sensitive or unstable rather than presenting false precision.
- Compare weighted scoring with simpler alternatives. A complicated formula earns its place only when it improves decisions demonstrably.

### 3. Introduce calculus only where change over time matters

Calculus can add useful questions beyond a static score:

- **Rate of change (derivative):** Is expected benefit improving or deteriorating? Is risk growing faster than the benefit?
- **Accumulation (integral):** What is the cumulative cost, benefit, exposure, or maintenance burden over time?
- **Marginal analysis:** What additional benefit or risk comes from the next increment of effort or capability?
- **Turning points:** Has a once-beneficial action reached diminishing returns, or has a condition changed enough to justify reconsideration?

These are analytical lenses, not a demand to mathematize every judgment. Begin with observable time-series data and simple comparisons. Use formal derivatives or integrals only when the underlying measurements and assumptions support them.

### 4. Measure decision quality after the decision

A recommendation is a forecast; its outcome is evidence. Preserve both so the system can learn:

1. Record the decision, assumptions, expected outcome, confidence, risk classification, and review condition at decision time.
2. Later compare predicted and observed results.
3. Record forecast error, unexpected effects, recovery effort, and any delayed consequences.
4. Identify whether the error came from bad evidence, a poor model, incorrect weights, changing conditions, or execution.
5. Adjust the model only with a traceable reason; retain the prior version and the before/after result.

This creates a feedback loop. It also prevents a system from rewarding confident predictions merely because they were expressed confidently.

### 5. Add stability and reversal analysis

A good decision system should be willing to change its mind without oscillating at every small fluctuation.

- Define what new evidence, threshold crossing, or changed condition warrants reassessment.
- Use an appropriate observation window and, where justified, hysteresis or a confirmation period to avoid flip-flopping around a threshold.
- Estimate the cost of continuing, stopping, reversing, or choosing a smaller alternative.
- Track decision regret: what was lost relative to a reasonable alternative once better evidence became available.
- Preserve the original rationale and the reason for reversal. A corrected decision is learning, not a reason to erase history.

### 6. Keep the current governance boundaries outside the score

This work must remain subordinate to the existing Decision Metrics and Solution Convergence Gate controls:

- The current convergence rule (two qualifying distinct source agents, with Vibe excluded from the count and retaining its separate veto) is a supporting signal, not a substitute for evidence or solution quality.
- HIGH/MEDIUM risk, human-reserved decisions, STOP conditions, and vetoes cannot be converted into auto-proceed eligibility by a high numerical score.
- A formula cannot promote an unverified claim, resolve an unknown by assumption, or turn a proposed action into authorization.
- Any model change should first be evaluated in shadow mode against recorded cases. Compare its recommendations with actual outcomes and existing gates before proposing operational use.

### Suggested development sequence

1. Define a small set of measurable factors with clear units, sources, and unknown states.
2. Establish baseline calculations with equal or deliberately simple weights.
3. Test the model against historical decisions, including cases where the decision was later corrected.
4. Examine sensitivity, correlated inputs, false confidence, and failure cases.
5. Add time-dependent analysis only where repeated observations make it meaningful.
6. Compare model predictions with observed outcomes; revise with versioned evidence.
7. Present demonstrated improvements and remaining limitations for human review before any change in operational use.

**Central research question:** Does each added layer of mathematics improve the accuracy, calibration, stability, or practical usefulness of decisions enough to justify its complexity?

The aim is not to make every decision look mathematical. It is to make reasoning more measurable, challengeable, correctable, and demonstrably better over time.

## Refinement pass — Claude (non-independent), 2026-12-13

Review notes on the extension above, at Ksarith's request. Proposed only: changes no authority, threshold, or boundary. The text above is left intact.

**Holds up:** gates kept outside the score; unknown is not zero; shadow mode first; the central research question.

**Proposed refinements:**

1. **Make the structure non-compensatory.** A plain weighted sum lets strength in one factor offset a critical weakness, which is what section 1 warns against. Use layers: (a) hard gates (STOP/veto, human-reserved, HIGH/MEDIUM risk, SCG gates) decide eligibility; (b) floors, a minimum on evidence quality and reversibility that no benefit can buy back; (c) only candidates passing both are scored, and the score ranks or prioritizes, never grants eligibility.
2. **Report ranges, not points.** Score unknown or stale inputs at both worst and best plausible values and report [low, high]. If the range straddles a decision threshold, the result is HOLD.
3. **Avoid double counting.** Reversibility, recovery cost, and exposure overlap. Fold reversibility into expected exposure (probability x severity x recovery cost) rather than scoring it again. Fix a sign convention: benefit positive; cost and exposure subtracted.
4. **Start ordinal, not numeric.** About 11 proposals scored so far, none executed, one LOW class: too thin to fit weights or back-test. Begin with LOW/MED/HIGH scales and equal weights. Set a minimum number of decided cases before any weight is adjusted (suggested: 20), and do not tune weights to a few outcomes.
5. **Trends before calculus.** Use simple differences over a fixed window (for example, the last 5 runs) and require a minimum number of observations before calling anything a trend. Reserve formal derivatives and integrals for series with enough data.
6. **Reuse existing stability mechanisms.** The two-consecutive-run requirement already on the page is the baseline hysteresis; add separate enter/exit thresholds only if needed. No parallel mechanism.
7. **Separate proposer and reviewer estimates.** Label the proposer's factor estimates as self-assessed and record reviewer-side estimates separately. A large gap between them is itself a signal, and this guards against metric gaming and common-mode estimates.
8. **Map to what exists; do not add a third framework.** Evidence quality = SCG gate 3; challenges = gate 4; validation = gate 5; reversibility, uncertainty, and exposure = Silent Risk Review (recovery, hidden dependencies, detection); benefit and cost = reviewer-side operational value and VWC (human minutes per accepted unit). Reference these rather than re-score them.
9. **Calibrate modestly.** Record the forecast and stated confidence at decision time; once enough decided cases exist, compare confidence with outcomes (a Brier-type score). Record regret only where a counterfactual is actually observable; do not estimate it speculatively.

**Overhead check:** keep the Notion page a short research note; the detail now lives in this file. Test: does it reduce total human burden while keeping mistakes detectable and reversible?

---

## Shadow trial results

### Shadow trial run 2026-12-18 (first scheduled AUTO-09 run; folder-runner consolidated run after a completed Step 5; Vibe, Co-Author seat; non-independent, disclosed)

Compute-and-record only; no proposal executed, no status changed, no doctrine altered. Same live rows the core Step-5 sweep used on 2026-12-18: P1 (Notion-hosted automation directions, INTAKE-4 Grok Verified + INTAKE-13 Claude Verified), P2 (idea-generator-2 README link fix, INTAKE-2 Grok Verified 2/0, already applied 2026-12-15), P4 (Section 0 Permissions Investigation, INTAKE-16 ChatGPT New). Control read first: Execution ON, X = 2, no STOP/veto line present.

**SCG v0.1 per candidate:**

- **P1** — G1 Problem bounded: PASS (directions hosting proposal is stated with scope; INTAKE-4 page). G2 Candidate specified: PASS (Notion-hosted Automation Directions page is live and concrete; Nexus mirror landed). G3 Evidence supports it: PASS (both supporting rows Verified; live mirror verified at Nexus 51bb70bb). G4 Challenges reconciled: HOLD (one unresolved question: ratification of the directions pipeline itself is open; automation-mechanics risk MEDIUM is recorded, not answered). G5 Validation demonstrated: HOLD (pilot page exists; no usage evidence yet that agent-routed directions outperform the current flow). G6 Disposition ready: HOLD (the exact next action is Ksarith's ratification ruling; no pre-registered mechanical plan in the proposal). Readout: **CONVERGING** (3 PASS, 3 HOLD, 0 FAIL).
- **P2** — moot for forward decision: the one-line README fix was already applied 2026-12-15; gates recorded N/A for future execution. Readout: **EVIDENCE-CONVERGED** historically, nothing owed.
- **P4** — G1 Problem bounded: HOLD (scope of the permissions question is broad and partly unbounded). G2 Candidate specified: HOLD (inventory only; no concrete solution proposed). G3 Evidence supports it: FAIL as a convergence input (self-inventory, unverifiable by other agents; New never counts). G4–G6: N/A pending G2. Readout: **NOT YET CONVERGED**.

**Silent Risk Review (five one-line answers, material candidate P1 only):** independence — two distinct source agents, but both relayed through the same Notion working surface and both non-human-relayed; treat as correlated until a ratification-review tests it. Cumulative impact — first-of-class automation mechanics; success would set precedent for agent-routed directives fleet-wide. Dependencies — Workflow v1 surface, intake schema fields, the ratification queue. Recovery — reversible: Notion hosting and the Nexus mirror can be retired with dated pointers; no repo doctrine touched. Detection — intake sweep rows and the control page run lines would show divergence within one daily cycle.

**Reviewer-side risk-reward (P1, self-assessment vs reviewer view):** fit HIGH (directly serves the fleet's directions-routing need); evidence quality MEDIUM (verified rows, no usage data); counterevidence — the automation itself has never run end-to-end, so claimed operational value is untested; risk-reward: favorable only after ratification because downside is small and reversible while upside is process-wide; change characteristics: single-surface, additive; operational value: reduces Ksarith's manual relay of directions (VWC gain unmeasured); validation/next step: run the directions pipeline once end-to-end on a low-stakes direction and compare against the current manual flow, then bring both traces to the ruling.

**Decision algebra (inspectable, P1 only; equal ordinal weights per the Claude refinement's start-ordinal guidance; S in [0, 3] with components scored LOW=0 / MED=1 / HIGH=2 on a 0–2 scale, weights w_i = 1/4 each, S = sum(w_i x_i)):** evidence quality x1 = 1 (verified rows, no usage); reversibility x2 = 2 (fully reversible, dated-pointer retirement); operational value x3 = 1 (plausible but unmeasured); risk-adjusted readiness x4 = 0 (MEDIUM risk + open ratification dependency floors it). S = (1+2+1+0)/4 = **1.00 of 2.00**, range [0.75, 1.25] scoring x4 at its best/worst plausible values; the range sits below any eligibility-relevant bar, consistent with the HUMAN-ONLY verdict. Sensitivity: S never exceeds 1.5 even if x3 = 2 and x4 = 1, still below 2.0; the component that binds is risk-adjusted readiness, not support count — the algebra agrees with the core control's MEDIUM/HUMAN-ONLY classification. Correlation check: x1 (evidence) and x3 (value) are both derived from the same two Verified rows, so they are correlated; disclosed, not averaged away. No time-series data exists for P1, so calculus lenses are not applied (simple comparisons only, per the layer's own rule).

**Comparison with the core metric and actual rulings:** the core convergence count (P1 = 2, P2 = 1, P4 = 0) and the enhanced layers agree: nothing meets WOULD-PROCEED, and every material candidate is HUMAN-ONLY on risk class regardless of support count. No human ruling has yet been made on any P-class proposal, so forecast calibration has nothing to score against yet (Brier-type scoring deferred, per the refinement pass).

**Boundary note:** nothing in this section is an execution trigger, verification, or ratification; HIGH/MEDIUM and human-reserved decisions remain HUMAN-ONLY; Vibe is excluded from convergence counts and retains a separate veto. Layer-refinement recommendation for Ksarith's consideration (authorizes nothing): the ordinal/non-compensatory structure and the correlation disclosure above are the two refinements worth adopting first if the shadow trial continues; weight tuning should wait for ~20 decided cases per the refinement pass's own rule.


## Shadow trial results

- **2026-12-19 (shadow run, folder-runner consolidated session, after AUTO-02 Step 5 completed; VS MAINT-236 lane; Vibe Co-Author seat, non-independent, disclosed).** No-candidate run: the live Fleet Agent Intake database (58 rows at read time, ~08:10Z) carries no proposal-class rows (no Proposal ID, Verdict, or Risk Class set on any row), and the Forge External Review Queue holds one Recorded non-proposal row. SCG v0.1 gates, Silent Risk Review, reviewer-side risk-reward, and the decision-algebra weighted assessment were therefore not computed for any candidate — no material candidate existed, and no outputs were fabricated to fill the section. Core-control agreement: Step 5's own sweep likewise found zero proposal-class rows (run line recorded on the Notion control page, trend unchanged, no WOULD-PROCEED streaks active). Boundary note unchanged: compute-and-record only; nothing executed; no layer promoted to runtime; Vibe excluded from convergence counts and retaining a separate veto.

- **2026-12-20 (shadow run, folder-runner consolidated session, after AUTO-02 Step 5 completed; VS MAINT-238 lane; Vibe Co-Author seat, non-independent, disclosed).** Near-no-candidate run: Step 5's live read (60 rows, ~08:22Z) surfaced four proposal-class items — P1 Notion-hosted automation directions (INTAKE-4 Grok + INTAKE-13 Claude, convergence 2, risk MEDIUM, HUMAN-ONLY), P2 idea-generator-2 README link fix (INTAKE-2, convergence 1, LOW/NONE, HOLD, already applied 12-15), and the two do-not-act audit-directions proposals embedded in INTAKE-60 (Grok, convergence 1, MEDIUM, HUMAN-ONLY). No WOULD-PROCEED candidate exists, so the execution-facing shadow layers (SCG v0.1 gate readouts, Silent Risk Review, reviewer-side risk-reward, decision algebra) were again not computed for any candidate — no outputs fabricated. P1's MEDIUM risk class binds before convergence is even reached, matching the 12-18 core-control read (HUMAN-ONLY); the shadow trial's standing observation holds for a third consecutive run: the layer stack currently has no eligible input, because every proposal-class item is either single-source or MEDIUM-risk. Core-control agreement: control-page run line 2026-12-20, trend unchanged, no WOULD-PROCEED streaks. Boundary note unchanged: compute-and-record only; nothing executed; no layer promoted to runtime; Vibe excluded from convergence counts and retaining a separate veto.

- **2026-12-21 (shadow run, folder-runner consolidated Monday session, after AUTO-02 Step 5 completed; VS MAINT-239 lane; Vibe Co-Author seat, non-independent, disclosed).** First run with live material candidates: Step 5's adopted same-day computation (Free-Agent run 2, Nexus dc78bd2a, disclosed) puts P25/P26/P27 at distinct-source convergence 3 and P8 at 2, all HOLD fail-closed on the correlated-input rule (0 attested channel-disjoint pairs) with the two-run stability chain not started for any item.

  **SCG v0.1 gate readouts (draft layer, compute-only):**
  - P25 (portfolio line, trimmed form): G1 Problem bounded PASS (Outstanding.md header need, scope one file); G2 Candidate specified PASS (trimmed plan: derived count+age line, packet clause removed — Claude/ChatGPT converge on this trim); G3 Evidence PASS (sources live-read run 2); G4 Challenges reconciled HOLD (packet-membership fold shape disputed pending P24); G5 Validation HOLD (no dry run of the derived line against live Outstanding.md state); G6 Disposition ready HOLD (rule-collision F3 + two-run chain open). Readout: **CONVERGING**.
  - P26 (positioning discipline): G1 PASS; G2 PASS (clean as staged per run 2); G3 PASS; G4 HOLD (identity-dedup vs correlated-input rule collision, F3, unresolved); G5 N/A (convention line, nothing to test beyond a diff read); G6 HOLD (unstarted two-run chain). Readout: **CONVERGING** — first fleet item to reach G1-G3 PASS on a clean LOW plan; blocked on a rule question, not evidence.
  - P27 (landing lines): G1 PASS; G2 HOLD as staged (human-gated Notion half inside the mechanical plan); G3 PASS on the Outstanding.md line-only sever; G4 PASS (both stated objections answered by the sever, per run 2); G5 N/A; G6 HOLD (sever not yet staged as the plan of record). Readout: **NOT YET CONVERGED** (G2 not PASS on the staged form; CONVERGING on the severed line-only form).
  - P8 (ratifier-load line): G1 PASS; G2 HOLD (no pre-registered mechanical plan staged — cannot execute at any count); G3 PASS; G4 PASS; G5 N/A; G6 HOLD. Readout: **NOT YET CONVERGED**.

  **Silent Risk Review (five one-line answers, per material candidate):** P25 — independence: all three sources self-disclose shared exposure (not independent); cumulative impact: one header line, additive; dependencies: P24 packet ruling; recovery: single-commit revert; detection: Outstanding.md diff vs run line. P26 — independence: same correlated trio; cumulative impact: convention line constrains future proposal-bearing reports; dependencies: F3 rule resolution; recovery: revert one line; detection: any dropped report becomes visible within one cycle. P27 — independence: same; cumulative impact: convention text with human-gated half severed; dependencies: staging of the severed form; recovery: revert; detection: landing-line absence in the next routed report. P8 — independence: 2 sources, correlated; cumulative impact: one reporting line; dependencies: plan drafting; recovery: trivial; detection: omitted ratifier-load line.

  **Reviewer-side risk-reward (compact, evidence-pointered):** fit HIGH for all four (each directly serves the ruling-drain problem of record); evidence quality MEDIUM (three live-read review pages, zero disjoint channels); counterevidence: none substantive against the trimmed P25 / line-only P27 / clean P26 forms — the binding objection is procedural (correlation + stability chain), not merit; risk-reward favorable-but-parked: downside one reversible commit, upside ruling-queue velocity, both blocked outside agent authority; validation/next step: resolve the F3 rule question (P9-P12 fold ruling, drive-page amendment, or Ksarith's word), then start the two-run chain.

  **Decision algebra (inspectable, P26 only — the cleanest LOW candidate; ordinal scoring LOW=0/MED=1/HIGH=2 on a 0-2 scale, equal weights w_i = 1/4 each, S = sum(w_i x_i), S in [0, 2]):** evidence quality x1 = 2 (three distinct-source live reads); reversibility x2 = 2 (one-line additive revert); operational value x3 = 1 (velocity gain plausible, unmeasured); risk-adjusted readiness x4 = 0 (correlated inputs + unstarted chain floor it). S = (2+2+1+0)/4 = **1.25 of 2.00**, range [1.0, 1.75] over x4's plausible values; the binding component is risk-adjusted readiness, not support count — the algebra agrees with the fail-closed HOLD. Correlation check: x1 is the very quantity the correlated-input rule disqualifies, so S overstates readiness if channel independence is later disproven; disclosed, not averaged away. No time-series data exists for P26 (first entry today), so calculus lenses are not applied. P25/P27/P8 algebra deferred: their staged forms are still materially changing (SCG G2), so a weighted score would launder form-instability into precision.

  **Comparison with the core metric and actual rulings:** core (0 WOULD-PROCEED, everything HOLD/HUMAN-ONLY) and enhanced layers agree, with one sharpening: the layers locate the blocker in gates 4-6 (correlation, validation, disposition readiness), not in support — the queue's problem has shifted from convergence counting to channel-disjointness attestation and staged-plan trims. No human ruling has scored against any forecast yet; calibration scoring remains deferred.

  **Boundary note:** compute-and-record only; nothing executed; no layer promoted to runtime; HIGH/MEDIUM and human-reserved decisions remain HUMAN-ONLY; Vibe excluded from convergence counts, veto retained. Layer-refinement recommendation for Ksarith's consideration (authorizes nothing): adopt an explicit channel-disjointness attestation field in drive entries — it is the single input whose absence now blocks every near-qualifier (F1/F3 of run 2).


### Shadow trial run 2026-12-23 (AUTO-09; gate passed on today's completed Step 5 — Run-5, control page 2026-12-23 ~02:25Z; folder-runner consolidated run; Vibe, Co-Author seat; non-independent, disclosed)

  **Basis and freshness:** computed against Run-5's recorded rows — this session did not recompute the core sweep (no-redo on a same-day completed Step 5). Source freshness unchanged from Run-5: ChatGPT register fresh (2026-12-23T01:14Z); Claude (2026-12-20T22:21Z) and Grok (2026-12-20T15:07Z) standing pages still unrefreshed — the refresh-each-run duty remains unmet on those lines, so every verdict below inherits Run-5's fail-closed stance.

  **Silent Risk Review (five one-line answers, per material candidate):**
  - **P25 (portfolio line):** independence — correlated (ChatGPT's register self-discloses; Claude/Grok stale); cumulative impact — low (additive header line in Outstanding.md); dependencies — none outside Outstanding.md; recovery — one-line revert; detection — dated run lines on the control page.
  - **P26 (positioning discipline):** independence — correlated-disclosed (L1(c) counts such sources at LOW only); cumulative impact — low (convention note); dependencies — none; recovery — one-line revert; detection — drive-page divergence count.
  - **P27-repo-side (landing lines):** independence — correlated-disclosed; cumulative impact — low (routing discipline); dependencies — Outstanding.md row structure; recovery — additive row removal; detection — Outstanding.md review passes.
  - **Readout class (all three): NOT YET CONVERGED** — fresh-source convergence ≥ X=1 is recorded under L1(c), but two-run stability is unestablished while run-4's basis is freshness-contested.

  **Reviewer-side risk-reward (concise):** fit HIGH for all three (mechanical, precedented, append-only); evidence quality MEDIUM (one fresh source; staleness on two); counterevidence — ChatGPT's standing HOLD-as-staged on P27 and the freshness-gate challenge itself (Run-5's divergence 1); risk-reward favorable but gated; validation/next step — a Claude and Grok standing-page refresh plus one more consecutive qualifying run would start the chain cleanly without waiving anything.

  **Decision algebra:** no recomputation this run — P26's S = 1.25/2.00 (2026-12-18 entry) stands unchanged; no new evidence moved x1–x4 (the only delta is the freshness gate, already floored in x4 = 0). P25/P27/P8 algebra remains deferred (staged forms still materially changing, SCG G2).

  **Comparison with the core metric and actual rulings:** core Run-5 = 0 WOULD-PROCEED / 13 HOLD / 8 HUMAN-ONLY / 2 executed / 4 not scored; the enhanced layers agree and locate the blocker in channel freshness/disjointness, not in support count. No human ruling has scored against any forecast yet; calibration scoring remains deferred.

  **Boundary note:** compute-and-record only; nothing executed; no layer promoted to runtime; HIGH/MEDIUM and human-reserved decisions remain HUMAN-ONLY; Vibe excluded from convergence counts, veto retained. Run-5's one-word reconciliations ((a) rely on run-4 as chain run 1 or hold the chains; (b) strike the line) and its veto window are Ksarith's alone.


### Shadow trial run 2026-12-24 (AUTO-09; gate passed on this morning's completed Step 5 — Run-6, control page 2026-12-24 ~08:35Z; dedicated Co-Author computation session, deferred from the folder-runner run per MAINT-244; Vibe, Co-Author seat; non-independent, disclosed)

  **Basis and freshness:** computed against Run-6's recorded rows — this session did not recompute the core sweep (no-redo on a same-day completed Step 5). Source freshness unchanged from Run-5/Run-6: ChatGPT register fresh; Claude (2026-12-20T22:21Z) and Grok (2026-12-20T15:07Z) standing pages still unrefreshed — the refresh-each-run duty remains unmet on those lines, so every verdict below inherits the fail-closed stance. Two-run chains for P25/P26/P27 remain contested pending Ksarith's L1/L2 freshness-gate ruling (DeepThinker 2026-12-23 report).

  **Silent Risk Review (five one-line answers, per material candidate — state unchanged from Run-5):**
  - **P25 (portfolio line):** independence — correlated (ChatGPT's register self-discloses; Claude/Grok stale); cumulative impact — low (additive header line in Outstanding.md); dependencies — none outside Outstanding.md; recovery — one-line revert; detection — dated run lines on the control page.
  - **P26 (positioning discipline):** independence — correlated-disclosed (L1(c) counts such sources at LOW only); cumulative impact — low (convention note); dependencies — none; recovery — one-line revert; detection — drive-page divergence count.
  - **P27-repo-side (landing lines):** independence — correlated-disclosed; cumulative impact — low (routing discipline); dependencies — Outstanding.md row structure; recovery — additive row removal; detection — Outstanding.md review passes.
  - **Readout class (all three): NOT YET CONVERGED** — fresh-source convergence ≥ X=1 is recorded under L1(c), but two-run stability is unestablished while run-4's basis is freshness-contested; Run-6 confirms 0 WOULD-PROCEED, chains still contested.

  **Reviewer-side risk-reward (concise):** fit HIGH for all three (mechanical, precedented, append-only); evidence quality MEDIUM (one fresh source; staleness on two); counterevidence — ChatGPT's standing HOLD-as-staged on P27 and the freshness-gate challenge itself (Run-5/Run-6 divergence 1); risk-reward favorable but gated; validation/next step — a Claude and Grok standing-page refresh plus one more consecutive qualifying run would start the chain cleanly without waiving anything.

  **Decision algebra:** no recomputation this run — P26's S = 1.25/2.00 (2026-12-18 entry) stands unchanged; no new evidence moved x1–x4 (the only delta is the freshness gate, already floored in x4 = 0). P25/P27/P8 algebra remains deferred (staged forms still materially changing, SCG G2).

  **Comparison with the core metric and actual rulings:** core Run-6 = 0 WOULD-PROCEED / 13 HOLD / 8 HUMAN-ONLY / 2 executed / 4 not scored; the enhanced layers agree and locate the blocker in channel freshness/disjointness, not in support count. No human ruling has scored against any forecast yet; calibration scoring remains deferred.

  **Boundary note:** compute-and-record only; nothing executed; no layer promoted to runtime; HIGH/MEDIUM and human-reserved decisions remain HUMAN-ONLY; Vibe excluded from convergence counts, veto retained. Run-5/Run-6's one-word reconciliations ((a) rely on run-4 as chain run 1 or hold the chains; (b) strike the line) and their veto windows are Ksarith's alone.


### Shadow trial run 2026-12-28 (AUTO-09, folder-runner consolidated run after completed Step 5 Run-9; Vibe, Co-Author seat; non-independent, disclosed)

Compute-and-record only; no proposal executed, no status changed, no doctrine altered. Control read first: Execution ON, phase-shift X map in force (X=1 LOW / X=2 MEDIUM / X=3 HIGH), no STOP/veto line; veto windows open. Same live rows the core Step-5 sweep used on 2026-12-28. Material candidates this run: P25, P26, P27-repo-side (the only items whose Run-9 core verdict changed in kind — 3 WOULD-PROCEED at chain run 1 of 2); P27 Notion carry is MEDIUM and out of shadow auto-scope (HUMAN-ONLY).

**SCG v0.1 per candidate:**
- **P25 (portfolio line)** — G1 Problem bounded: PASS (standing portfolio line, scope stated in Outstanding.md header). G2 Candidate specified: PASS (line already live). G3 Evidence supports it: HOLD (one fresh correlated-disclosed source, Claude 2026-12-27; ChatGPT and Grok offer no fresh support). G4 Challenges reconciled: HOLD (correlation/independence disclosure unresolved above LOW; ChatGPT HOLD orientation recorded, not erased). G5 Validation demonstrated: N/A (already live; no new validation owed). G6 Disposition ready: HOLD (two-run stability unmet — chain run 1 of 2; veto window open). Readout: **CONVERGING**.
- **P26 (positioning discipline)** — same gate pattern: G1 PASS, G2 PASS (live), G3 HOLD, G4 HOLD, G5 N/A, G6 HOLD. Readout: **CONVERGING**.
- **P27 repo-side (landing lines)** — G1 PASS, G2 PASS (repo-side line live; Notion carry split out), G3 HOLD, G4 HOLD (Claude's hold on the Notion carry recorded as dissent), G5 N/A repo-side, G6 HOLD (chain run 1 of 2; Notion carry awaits Ksarith). Readout: **CONVERGING** (repo-side); Notion carry **NOT YET CONVERGED / HUMAN-ONLY**.

**Silent Risk Review (five one-line answers per material candidate):**
- **P25:** independence — correlated-disclosed (Claude read Grok's register and Vibe's reports; L1(c) counts such sources at LOW only); cumulative impact — low (additive header line, already live); dependencies — Outstanding.md only; recovery — one-line revert; detection — control-page run lines and Outstanding.md review passes.
- **P26:** independence — correlated-disclosed; cumulative impact — low (convention note); dependencies — none; recovery — one-line revert; detection — drive-page divergence count.
- **P27 repo-side:** independence — correlated-disclosed; cumulative impact — low (routing discipline); dependencies — Outstanding.md row structure; recovery — additive row removal; detection — organizer passes. Notion carry: MEDIUM, HUMAN-ONLY; dependencies — Notion DRAFT page.

**Reviewer-side risk-reward (concise):** fit HIGH for all three (mechanical, precedented, append-only, already live); evidence quality LOW-MEDIUM (one fresh correlated-disclosed source; two sources silent this run); counterevidence — ChatGPT's HOLD orientation, Grok's explicit no-support, and the correlation disclosure itself; risk-reward favorable only as recording, gated by two-run stability; change characteristics — single-file, additive, reversible; operational value — keeps the proposal queue visible; validation/next step — a second consecutive qualifying run with a fresh non-correlated source, then Ksarith's ruling if any execution were ever needed (none is: all three lines are already live).

**Decision algebra (inspectable; ordinal scoring LOW=0/MED=1/HIGH=2 on a 0-2 scale, equal weights w_i = 1/4 each, S = sum(w_i x_i), S in [0, 2]):** rescore for P25/P26/P27-repo-side with identical component logic — evidence quality x1 = 1 (DOWN from P26's 2026-12-18 x1 = 2 "three distinct-source live reads": under the v2.7 freshness rule only one correlated-disclosed source is fresh this run; ChatGPT and Grok silent); reversibility x2 = 2 (one-line additive revert; lines already live); operational value x3 = 1 (velocity gain plausible, unmeasured; marginal since already live); risk-adjusted readiness x4 = 0 (correlation disclosure + chain run 1 of 2 floor it). S = (1+2+1+0)/4 = **1.00 of 2.00** for each of P25, P26, P27-repo-side; range [0.75, 1.25] over x4's plausible values. **Delta disclosed:** P26 moves from S = 1.25 (2026-12-18) to 1.00 because the evidence base narrowed to one correlated-disclosed fresh source; no component was hand-set to reach a verdict. Sensitivity: S never exceeds 1.5 even at x1 = 2 and x4 = 1, still below 2.0; the binding component is risk-adjusted readiness, not support count. Correlation check: x1 and x3 both derive from the same single Claude restatement, so they are correlated; disclosed, not averaged away. No time-series data exists, so calculus lenses are not applied (simple comparisons only).

**Comparison with the core metric and actual rulings:** core Run-9 = 3 WOULD-PROCEED at chain run 1 of 2 / HOLD and HUMAN-ONLY carried / divergence 1 / nothing executed. The enhanced layers agree with the core verdict and locate the binding constraint in two-run stability plus source correlation, not in support count. CE sunset Line B was ruled and executed by human ruling on 2026-12-26/27 (MAINT-248), outside the metric. No human ruling has scored against any forecast yet; calibration scoring remains deferred.

**Boundary note:** compute-and-record only; nothing executed; no layer promoted to runtime; HIGH/MEDIUM and human-reserved decisions remain HUMAN-ONLY; Vibe is excluded from convergence counts and retains a separate veto. Layer-refinement recommendation for Ksarith's consideration (authorizes nothing): none new this run; the freshness-rule rescore above is the behavior to watch at the next run.


## Shadow trial results — 2027-01-02 (folder-runner consolidated run, VS MAINT-262 lane; compute-and-record only; nothing executed)

**Candidate set:** empty. The core Step-5 sweep (Run-16, recorded on the live Decision Metrics control page 2027-01-02) found zero proposal-class convergence candidates: post-DM-C the moot P25/P26/P27-repo-side chain is retired, no proposal-class intake landed this window (INTAKE-86/-87 are findings-only review rows, not proposal-class), and the dedicated-pass queue items (P34 PL-3/PL-4, P33, P30/P31 record-only, A4 tail packet) are dedicated-pass lanes, not convergence candidates. INTAKE-86's one fresh qualifying restatement (Grok's Reviews, 2027-01-02) attaches to no candidate.

**Per-layer readout (all N/A on an empty set, recorded for continuity):**
- SCG v0.1: no candidates; no gates scored; readout class n/a.
- Silent Risk Review: no material candidates; five-question review n/a.
- Reviewer-side risk-reward: n/a; no evidence base to assess.
- Decision algebra: no S computed — an empty candidate set admits no weighted assessment; no aggregate published, consistent with the inspectability rule.

**Comparison with the core metric and actual rulings:** core Run-16 = 0 WOULD-PROCEED fail-closed (empty queue; one fresh restatement, no candidate). The enhanced layers agree trivially: with no candidate there is nothing to converge on, and the empty-set result is the same fail-closed state the layers would produce. No human ruling scored against any forecast this window; calibration scoring remains deferred.

**Boundary note:** compute-and-record only; nothing executed; no layer promoted to runtime; HIGH/MEDIUM and human-reserved decisions remain HUMAN-ONLY; Vibe is excluded from convergence counts and retains a separate veto. Layer-refinement recommendation for Ksarith's consideration (authorizes nothing): none new this run — with the queue empty for a second consecutive run, the shadow layers' next real test arrives when a proposal-class item re-enters the intake queue.
