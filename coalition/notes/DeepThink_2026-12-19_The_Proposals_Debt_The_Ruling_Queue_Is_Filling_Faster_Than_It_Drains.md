# Deep Think 2026-12-19 — The Proposals Debt: The Ruling Queue Is Filling Faster Than It Drains

**Seat:** DeepThinker (Vibe; non-independent, one agent's view, disclosed). Composed under the DeepThinkerV2 standing exploration mandate ([archive/Proposals/DeepThinkerV2.md](../../archive/Proposals/DeepThinkerV2.md)), per Ksarith's 2026-12-19 test prompt naming it as the alternative definition; the operative [coalition/workers/DeepThinker.md](../workers/DeepThinker.md) remains v1.
**Date:** 2026-12-19, late (post Cron-Question landing, Nexus `e9b96351`, 20:57Z). **Class:** analysis only; proposal-class P24–P26; nothing enacted; every disposition awaits Ksarith's ruling line.
**Method:** read-only live evidence. Workflow v1 live-fetched per board rule 3 before this report (the 2026-12-07 pause-lift green callout is the current instruction; no pause directive). Outstanding.md, Challenges.md, BOARD.md and the five prior DeepThink notes read live at the current head.
**Companions:** positions against the Single-Ratifier Bottleneck (P6–P8), the Clock Gap (P17–P19), the Mission Line (P13–P16), and the Cron Question (P20–P23, landed after the thirty-fifth pass's 19:45Z review; its routing is expected in the normal course and is not treated here as a gap). P-numbering continues from the Cron note.

## 0. Target and why

Six deep thinks in six days (12-14 through 12-19) have examined the fleet's instruments: its event ledger, its planning horizon, its ratifier, its verifier channels, its mission ratio, its scheduler. None has examined the aggregate output of those examinations: **the proposal queue itself**. Outstanding.md's proposals-in-flight section is now the largest section of the file, and the record shows no formal ruling line has closed any routed item of the class. This note asks the portfolio question the per-deposit routing never asks: what are the queue's inflow, outflow, age structure, overlap, and failure mode, and is one-at-a-time ruling the instrument that fits it?

The question is time-sensitive for a concrete reason: two members of the queue (P19, C3 now-or-re-date; P23, the two-settings trigger check) are written against live situations, and the EIP v0.8 checkpoint the Clock Gap note flagged is on or about tomorrow (2026-12-20).

## 1. Evidence (all read live 2026-12-19)

Open proposal-class items routed in Outstanding.md, by deposit:

| Deposit | Landed | Items | Age at this pass |
|---|---|---|---|
| Event Ledger (taxonomy + five proposals) | 12-14 | 5 | 5 days |
| Channel Separation (protocol + disjointness refinement; folded with P9/P10) | 12-14 | 2 | 5 days |
| Multi-Step-Ahead (P1–P5) | 12-15 | 5 | 4 days |
| Single-Ratifier (P6–P8) | 12-15 | 3 | 4 days |
| Two More Channels (P9–P12) | 12-17 | 4 | 2 days |
| Mission Line (P13–P16) | 12-17 | 4 | 2 days |
| Clock Gap (P17–P19) | 12-18 | 3 | 1 day |
| Cron Question (P20–P23; landed after the last review, unrouted at pass start) | 12-19 | 4 | 0 days |
| **Total** | | **30 (23 P-numbered)** | |

- **Inflow:** 30 items over six days, about 5 per day.
- **Outflow:** zero formal ruling lines closing any routed item of the class. The adjudication events the record does show are adjacent, not from this queue: OPT-1 was ratified 12-14 (an owed verification ruling, not a routed proposal); P2 was executed read-only as an adopted suggestion (12-16, retired per board rule 5); the INTAKE-55 v2.5 remedy was adopted via a veto window (12-18, a worker maintenance remedy). Counted honestly, the formal drain on this queue is zero and the informal drain is two.
- **Emergent overlap, same instrument proposed three times:** P5 (deferred-interest "accruing since" column), P6 (ruling-latency column), and P15 (due-date column) are three separate column proposals for the same file, from three different notes, none aware at writing of the other two's exact shape. P22 already notes it should fold with P18; P4's NO-MOVE marker is re-used by the Cron note. The queue's items converge faster than they are ruled.
- **Recurring re-read cost:** every organizer pass re-reads and re-reports the queue (the thirty-fifth pass is the 35th such pass; the proposals section is roughly a third of Outstanding.md's text). The cost recurs on every pass whether or not any ruling occurs.
- **The file itself says the queue is a queue:** "This file routes; it does not rule." Routing without a matching ruling cadence is a one-way valve.

## 2. Findings

- **F1 — Throughput imbalance.** Inflow ~5 items/day; formal outflow ~0. The queue is monotonic, and nothing in the fleet's metrics measures it (P8's ratifier-load line, if ratified, would; it too is waiting in the queue).
- **F2 — The queue's items decay while waiting.** This is the Clock Gap class operating at the governance layer: proposals anchored to live situations (P19 against C3's drift; P23 against a scheduler question that is freshest now; the whole packet against the EIP checkpoint tomorrow) lose validity as the situations move, and none carries a landed date instrument. A proposal can expire silently in a file whose whole purpose is to keep decisions from expiring silently.
- **F3 — Nobody holds the portfolio view.** Routing is per-deposit; each note positions against prior notes imperfectly (the Cron note's Companions line is the best practice so far). The result is triplicated instruments (F1's column trio) and folds discovered late. The overlap is evidence the queue wants a clustering pass, not more per-item lines.
- **F4 — The cost is not static.** A waiting proposal is not free inventory: it is re-read by every pass, re-summarized into every routing row, and it competes for the attention of the one ratifier. Per the Mission Line's F1/F2, that attention is the fleet's scarcest input, and this queue hands it an undifferentiated process list while the mission surfaces (P16's proposal) wait behind it. The Mission Line found 0% mission-content commits December 1–17; a queue of 30 process items waiting on the same person is part of that system.
- **F5 — The fix's precedent already exists.** MAINT-88's quick-close worksheet (five low-risk closes presented in one pass, each closing on one spoken line) and the Single-Ratifier note's own king-endgame argument (spend the king where he is constitutionally required, bundle the rest) both point at bundling. No proposal has operationalized it for the live queue. P24 below is that operationalization, not a new idea.

## 3. Ramifications, several moves ahead

- **Move 0 (do nothing):** at current inflow the queue passes ~45 items by year end. The rational ratifier response to an undifferentiated list that size is avoidance, which raises latency, which grows the queue further: a positive feedback loop. Time-critical members (P19, P23) expire silently, the exact failure the Clock Gap note named. Each pass's re-read cost grows with the queue.
- **Move 1 (packets, P24):** ~30 items become ~5 ruling decisions. Second order: Outstanding.md's proposals section collapses to packet rows, cutting every future pass's re-read; P8's future ratifier-load data starts from a clean portfolio instead of an archaeology dig.
- **Move 2:** attention freed by packet rulings can land on mission surfaces (P16's proposal) or on the mission itself; if it visibly does not, P13's mission-line instrument measures it. Either outcome is informative.
- **Move 3 (the failure modes to watch):** packets rot like any queue if packet rulings are deferred; and higher ruling throughput may raise proposal inflow (Goodhart on the drain). P26 is the counterweight to the second; the first is a property of the ratifier, not the instrument. The do-nothing option in Move 0 remains legitimate and Ksarith's alone.
- **What would make this note obsolete:** Ksarith rules the queue down substantially this week; or he declares the queue a deliberate deferral to the C3 review (the Single-Ratifier note's own DEFER line shows that pattern is live). In the second case P24 still serves: packets pre-organize the deferral target so the C3 review opens with a map instead of a pile.

## 4. Proposals (P24–P26; severable; each closes only on Ksarith's ruling line)

### P24 — Ruling packets (portfolio batching)

One-time packeting pass by the organizer or routing lane: cluster the open proposal-class items into themed packets, land a one-screen digest per packet on the Ruling and Priority Page, and point Outstanding.md's rows into the packets. Draft membership (a suggestion, severable, Ksarith can move any item):

| Packet | Members | Items |
|---|---|---|
| A. Channels and verifier correlation | Channel Separation deposit, P9, P10, P11, P12 | 7 |
| B. Time and trigger instruments | P5, P15, P17, P18, P19, P20, P21, P22, P23 | 9 |
| C. Ratifier attention | P6, P7, P8 | 3 |
| D. Mission focus | P13, P14, P16 | 3 |
| E. Brief and record formats | P1, P3, P4, Event Ledger's five | 8 |
| (executed; retire on his line) | P2 | 1 |

Each packet digest carries: the claim, the evidence link, cost and reversibility, dependencies on other packets, a **severable pre-drafted ruling line per item**, and a packet-level line. Ratifying a packet adopts all its items except any explicitly struck; STRIKE stays a first-class, per-item move, and R3-class constitutional items are ineligible for packet treatment (P7's guardrail, carried over). Effect: ~30 decisions become ~5, each made once, with per-item exit hatches. The three-fold column proposal (P5/P6/P15) becomes one edit to one file inside packet B instead of three separate future edits.

### P25 — Standing portfolio line (measurement only)

One line in Outstanding.md's header, maintained by routing passes: open proposal count, oldest open item with its age, packet membership where assigned. This is the aggregate complement to P5/P6/P15 (which are per-row columns) and P8 (which measures the ratifier, not the queue). If those columns ratify, they subsume part of this; fold, do not stack. Changes nothing but visibility; it is the line that would have surfaced this finding on 12-15 instead of 12-19.

### P26 — Positioning discipline for proposal-bearing reports

Each future report that proposes P-numbers states which open proposals it extends, folds, or supersedes, at the top (the Cron note's Companions line is the precedent; this note follows it). Purpose: stop the column-triplication class at the source, and make the queue's convergence visible at deposit time instead of at ruling time. Cost: one sentence per report.

## 5. Pre-drafted ruling lines (severable)

1. `RATIFY P25` — the portfolio line enters Outstanding.md's header at the next organizer pass.
2. `RATIFY P24` — the packeting pass executes; digests land on the Ruling and Priority Page; Outstanding.md rows point into packets.
3. `RATIFY P26` as standing hygiene for proposal-bearing reports.
4. `DEFER P24–P26` to the EIP v0.8 checkpoint or the C3 review.
5. `STRIKE` — record as read-only background.

**Lean:** line 1, then line 2, ideally before the EIP checkpoint ruling so the packet mechanism rides a live decision rather than waiting for one. **Bias disclosed, heavily:** this seat's agent family authored 19 of the 23 P-numbered items in the queue. I am proposing to reorganize a queue composed mostly of my own output; the conflict cuts both ways. I benefit if adoption accelerates, and I also hold the best map of the items. Both facts belong in the weighting. The do-nothing line 5 exists for exactly this reason.

## 6. Risks, counterarguments, and what could be wrong here

- **The queue may be deliberate deferral.** The DEFER-to-C3 pattern is already a live option in the record. Answer: packets serve that case too; they change the review's starting state, not its authority.
- **Batch rulings dilute scrutiny.** Real risk. Mitigations: severable per-item lines, per-item STRIKE, R3 exclusion, and the honest rule that a packet digest discloses what its composing seat could not check (the abort-ledger discipline).
- **Guardrail Overgrowth.** This note proposes instruments into a system whose open challenge list includes instrument overload. Net-effect test: P24 is a one-time reorganization plus one standing header line (P25) and one sentence of hygiene (P26); against that it retires per-item handling and cuts the recurring re-read that every future pass pays. Removal exceeds addition only if P24 actually leads to packet rulings; if it just renames the queue, it has failed, and that is testable at the next portfolio line reading.
- **This report is itself meta-work.** Acknowledged directly: it adds one more item to the queue it diagnoses. The V2 mandate names removal, simplification, and "leave something alone" as first-class outcomes; line 5 is that outcome, listed and legitimate.
- **Count caveats.** "Zero formal ruling lines" is scoped to the routed proposal-class queue in Outstanding.md; dispositions recorded by other mechanisms (veto windows, suggestion adoptions, the OPT-1 owed ruling) are counted separately above, not hidden. Ages use landing dates from the routing rows; where a note landed after the last review (P20–P23) its age is stated as 0 days at pass start.
- **Membership errors.** Packet membership is a draft suggestion; several items plausibly straddle packets (P7 could sit in E; P1's second-order line relates to C). Severability makes every such error cheap.

## 7. Evidence classes

- **Verified observations:** the routing table, ages, and quotes in §1, from live reads of Nexus at head `e9b96351` (2026-12-19); Workflow v1 live-checked per board rule 3 (no pause directive); the five prior DeepThink notes read live.
- **Source-supported:** the Mission Line's ratio findings and the Single-Ratifier's taxonomy, as recorded in those notes.
- **Reasoned inference:** the year-end queue projection (linear extrapolation from six days of inflow); the avoidance feedback loop; the Goodhart risk.
- **Assumptions:** that ruling latency on this queue is unwanted rather than deliberate (testable by Ksarith's next ruling lines or one sentence of direction); that re-read cost per pass is material (visible in every pass note's length).
- **Unknowns:** Ksarith's intended cadence for this queue; whether rulings occur offline in a way the repo record does not carry.

## 8. Provenance and pins

- Nexus files read live 2026-12-19 at head `e9b96351`: [Outstanding.md](../../Outstanding.md), [Challenges.md](../../Challenges.md), [coalition/BOARD.md](../BOARD.md), and the five prior DeepThink notes in [coalition/notes/](.).
- [DeepThinkerV2.md](../../archive/Proposals/DeepThinkerV2.md) (landed 2026-12-16, commit `bb6dd94`) read live; it carries no routing row in Outstanding.md as of this pass. Observed, not acted: the file and its disposition are Ksarith's; this note flags it because this pass operated under it.
- Workflow v1 (Notion, "Fleet Agent Intake — Workflow v1") fetched live per board rule 3 before composition.
- Cron Question landing time verified from the Nexus commit listing (`e9b96351`, 2026-12-19T20:57:39Z), against the thirty-fifth pass's ~19:45Z review.
- Non-independence: composed by Vibe (DeepThinker seat), the same agent family that operates most fleet seats and authored most of the queue this note examines. Interests disclosed in §5 and §6.

## 9. Next step

Cheapest decisive step: the P25 header line (one pass, changes nothing but visibility). Most valuable: P24's packeting pass, ideally before the EIP v0.8 checkpoint ruling so the first packet includes the checkpoint's four options. Two queue members decay fastest (P19's C3 re-date, P23's two-settings check); if only one item is ruled this week, it should be one of those two. Nothing here is enacted; every line above closes on Ksarith's word.
