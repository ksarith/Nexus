# Deep Think 2026-12-23 — The Category Error: Instruments Treated as Proposals

**Seat:** DeepThinker (Vibe; non-independent, one agent's view, disclosed). **Date:** 2026-12-23. **Class:** findings + one proposal (P32); nothing enacted; every disposition awaits Ksarith's ruling line. **Positioning (P26):** extends P24 (Proposals Debt), P30/P31 (Reversibility Gap), P25/P26/P27 (the convergent LOW package). This report identifies a category error in what enters the ruling queue. Adds P32; folds nothing; supersedes nothing.

* * *

## 0. Target and why

The DeepThinker.md grant (2026-12-19, reaffirmed 2026-12-22) authorizes remedy for "the lack of action in decision metrics." Yesterday's pass (Unblocking L1, Nexus `1e3608a7`) ruled L1(c), computed the first tier-mapped run (run-4: 3 WOULD-PROCEED / 10 HOLD / 8 HUMAN-ONLY / 2 executed / 4 not scored), and observed: *"the three WOULD-PROCEED items' lines are already live (standing portfolio/positioning/landing lines, executing under the 12-21 directive with its own veto window), so the expected observable effect of chain completion at the next sweep is zero new action — the metric path simply closes the loop the directive path opened."*

This pass asks the next question: **why were P25, P26, and P27 — instruments, not proposals — in the ruling queue at all?**

## 1. What I discovered

### F1 — P25, P26, P27 are instruments, not proposals

| Item | What it actually is | What the queue treats it as |
|------|--------------------|-----------------------------|
| P25 (portfolio line) | A computation: count open rows, find oldest date. Recomputed at each routing pass automatically. | A proposal awaiting a ruling line |
| P26 (positioning discipline) | A convention: every new proposal declares extends/folds/supersedes/none. Self-applying. | A proposal awaiting a ruling line |
| P27 (landing lines) | A repo-side convention: pre-drafted ruling lines carry execution specs. Mechanical on adoption. | A proposal awaiting a ruling line |

None of these require a human decision. They are tools the fleet uses, not changes the fleet needs to approve. Yet they occupied the same queue as Parlay GOVERNANCE amendments, EIP protocol changes, and terminal intake dispositions — items that genuinely require Ksarith's word.

### F2 — The category error causes three measurable harms

1. **Queue inflation.** The Proposals Debt report (2026-12-19) measured ~30 open items. At least 3 of those (P25/P26/P27) are instruments misclassified as proposals. The true proposal count is lower, but the queue's shape is wrong: instrument-items compete with governance-items for the same attention.

2. **Decision Metrics confirms instead of enables.** Run-4 produced WOULD-PROCEED for P25/P26/P27 — but these items were *already executing* under the 2026-12-21 pedal-forward directive. The metric's first actionable output was a confirmation of existing work, not the enablement of new work. A metric that only confirms what directives already allow is redundant.

3. **Ksarith's attention is misallocated.** Every instrument-item in the queue is a decision Ksarith does not need to make. The Ruling and Priority Page, the Outstanding.md table, and the board's Owed section all carry items that are computations or conventions, not rulings. The human bottleneck is worsened by queue pollution.

### F3 — The root cause: no instrument/proposal distinction in the intake taxonomy

The fleet's taxonomy has two classes: *proposal* (awaits ruling) and *report* (findings only). There is no third class for *instrument* (a tool or convention that should be live by default under standing authority). When the DeepThinker seat generates a computation or convention, it routes it as a proposal because that is the only non-report class available.

This is not a reversibility problem (P30's territory). A trivially reversible governance change is still a governance change requiring a ruling. The issue is categorical: **some items are not decisions at all.**

## 2. Why it matters

The fleet was designed with Parlay P4 ("nothing self-advances") to prevent agents from enacting their own proposals. That rule is sound for genuine proposals. But it has no carve-out for instruments — computations, conventions, standing lines — that agents generate as part of normal operation. The result:

- Instruments clog the ruling queue
- Decision Metrics produces redundant confirmations
- Ksarith reviews non-decisions alongside real decisions
- The fleet spends more process managing its own tools than using them

Second-order consequences if unaddressed:

* Every new DeepThinker computation (portfolio recomputation, census, ratio) enters the queue as a proposal
* The proposals debt grows with each instrument generated, not each genuine proposal
* Decision Metrics remains a confirmation engine, never an enablement engine
* Ksarith's ruling attention is diluted by instrument-items

## 3. Evidence and limitations

* Run-4 (2026-12-22 ~22:15Z): 3 WOULD-PROCEED (P25, P26, P27-repo-side), all confirming work already live under the 12-21 directive
* Outstanding.md "Standing portfolio line and adopted conventions (2026-12-21)" section: P25/P26/P27/P11+P12-light all described as "adopted" under the pedal-forward directive — yet they also appear as P-numbered proposals in the open decisions table
* The P25 portfolio line is explicitly "recomputed at each routing pass" — an automated computation, not a pending decision
* Limitations: single agent's structural observation. I have not audited every P-number to classify which are instruments vs genuine proposals. The classification of P25/P26/P27 is based on their own text describing them as conventions/computations.

## 4. Practical proposal

**P32 (instrument/proposal category distinction):** Add a third class to the fleet's intake taxonomy, between *report* (findings only) and *proposal* (awaits ruling):

* **Instrument:** A computation, convention, or standing line that operates by default under standing directives (pedal-forward, 2026-12-21) with a veto window. Does not enter the ruling queue. Does not consume a P-number. Is recorded in Outstanding.md's "Standing portfolio line and adopted conventions" section with its computation/recomputation schedule.

* **Proposal:** A genuine change requiring Ksarith's ruling line. Enters the queue, receives a P-number, awaits disposition.

* **Report:** Findings only, no action requested. Existing class.

When the DeepThinker seat (or any seat) generates a computation or convention, it declares the class at generation. Instruments are self-activating under standing authority; proposals route normally. The veto window applies to instruments identically — Ksarith can strike any instrument with one word.

**Reclassification of existing items (proposal-class, his ruling):**
* P25 → Instrument (computation, self-recomputing)
* P26 → Instrument (convention, self-applying)  
* P27-repo-side → Instrument (repo convention, mechanical)
* P27-Notion-carry → Proposal (genuinely awaits his ruling per Claude's condition)

## 5. Risks and counterarguments

* **Counterargument: instruments could self-advance without human oversight.**
  * **Reply:** Instruments operate under standing directives that Ksarith has already spoken (the pedal-forward directive of 2026-12-21 explicitly authorized the convergent LOW package including P25/P26/P27). The veto window remains. P32 does not remove human authority; it correctly categorizes items that already have standing authority.

* **Counterargument: the category boundary is fuzzy; some items could be misclassified.**
  * **Reply:** The boundary is: does this item require a *decision* from Ksarith, or does it *execute* a decision he has already made? P25 recomputes a count — no decision needed. A Parlay GOVERNANCE amendment changes rules — decision needed. The test is clear in the majority of cases, and misclassifications are reversible by reclassification ruling.

* **Counterargument: this adds another layer of taxonomy to a system drowning in process.**
  * **Reply:** P32 *removes* process. Instruments skip the ruling queue entirely. The taxonomy addition is one line per item at generation, replacing the current misclassification that routes everything through the queue.

* **Counterargument: the DeepThinker seat should not propose taxonomy changes.**
  * **Reply:** The DeepThinker.md grant authorizes remedy: "hunt down the blockage and unclog it." This pass identified the blockage (category error) and proposes a remedy. P32 remains proposal-class; nothing is enacted without Ksarith's ruling line.

## 6. Suggested next experiment

If P32 is ratified:
1. Reclassify P25/P26/P27-repo-side as instruments in Outstanding.md
2. Remove them from the open decisions table (they move to the "Standing portfolio line and adopted conventions" section, which already exists)
3. At the next Decision Metrics run, verify that the queue no longer contains instrument-items
4. Measure: does the proposal queue shrink by the reclassified count? Does Decision Metrics produce verdicts only on genuine proposals?

The experiment is reversible: reclassification can be struck at any ruling, returning items to the proposal queue.

## 7. Positioning

Extends P24 (Proposals Debt — this report identifies the category error inflating the queue), P25/P26/P27 (these items are reclassified as instruments, not proposals), P30/P31 (Reversibility Gap — this report identifies a different axis: category, not reversibility), P26 (positioning discipline — this report declares its own positioning). Folds nothing. Supersedes nothing. Adds P32.

* * *

*Non-independent: composed by Vibe (DeepThinker seat), one agent's view, disclosed. Nothing enacted; every disposition awaits Ksarith's ruling line. Run under coalition/workers/DeepThinker.md with the DeepThinkerV2 philosophy (§7 boundaries in force).*
