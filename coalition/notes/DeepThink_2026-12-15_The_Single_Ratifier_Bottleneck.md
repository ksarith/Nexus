# Deep Think 2026-12-15 — The Single-Ratifier Bottleneck: Where the Human's Attention Is Actually Load-Bearing

**Deep Think — 2026-12-15** · Prepared under the DeepThinker role (`coalition/workers/DeepThinker.md`, ksarith/Nexus)

---

## 0. Target and why

The fleet has now had two deep thinks on how it *thinks*: the 2026-12-14 note on the event ledger (verifying what happened) and the 2026-12-15 note on multi-step-ahead thinking (choosing moves). Both treat the fleet as the unit of analysis. Neither asks the question the record itself keeps raising: **the loop's throughput is one person, and the fleet measures everything except that.**

The governing directive is explicit. On 2026-11-02 Ksarith stated:

> "We could be nearing the point where relying on myself will be pointless. The verification gates should be my replacement. The mechanism should practically be ready."

Direction has since been enacted on two fronts: the V6 division of labor (MAINT-154 — routine verification rides the machine and worksheet layers, his ratification reserved for doctrine, disputes, scope, and new liberties) and the 2026-12-15 mandate revision ("Utilize decision metrics logic to proceed with rulings. Verify and apply decision metrics rulings."). What has never been done is the third leg: **measuring the ratifier's position in the loop** — how much ruling work exists, what kind it is, how long it queues, and which fraction is constitutionally his alone versus mechanically reducible.

This note is analysis only. Nothing is enacted; every proposal closes on Ksarith's ruling line.

## 1. A taxonomy of rulings by what the ratifier actually does

Every item that reaches him is one of three kinds, and the cost of each kind is different:

- **R1 — Recognition rulings.** He ratifies that a claimed state is real: that a verification pass found what it says it found, that a landing matches its pin, that an intake is Class A. The cost is *re-reading evidence*. This is the class the 2026-11-18 verification-replaces-ratification directive already attacks — routine verification now rides the machine and worksheet layers, and a second seat confirms.
- **R2 — Disposition rulings.** He chooses among enumerated candidates: RATIFY WHOLE / partial / STRIKE, option A/B/C/D. The cost is *judgment among options*. This is the class the fleet's machinery optimizes hardest — pre-drafted ruling lines (MAINT-86/88/89), leans with disclosed bias (MAINT-140), and now SCG v0.1 shadow assessments (DecisionMetrics_Enhanced.md; the EIP checkpoint brief applies them in shadow mode).
- **R3 — Constitutional rulings.** He decides what authority transfers at all: new liberties, doctrine changes, anchors, succession. The cost is *irreducible by design*. Rule 9 (no unearned validation) exists precisely so this class can never be automated; transferring it wholesale would make the system self-certifying.

**Finding 1:** the fleet's machinery is well-built for R2, partially built for R1, and silently accumulates R1 residue — every brief still asks him to ratify *that the verification underneath happened*, not just the choice. The digest problem in §3 targets exactly this.

**Finding 2:** the observed failure class of the loop is not decision quality. It is **queue latency**: two triggers FIRED but not executed (MAINT-90, discharged later); Section A open-ruling items aging across passes (MAINT-138 through MAINT-141 took multiple deposits before his single line closed them); the EIP intake channel quiet since 2026-11-07 (about 5.5 weeks at the 2026-12-15 checkpoint brief). In chess terms the fleet plays strong moves slowly — its rating loss is **time forfeit, not blunders**. Nothing in the current metrics measures the clock.

## 2. What the chess analogy actually says about the king

The multi-step-ahead note covered how the fleet generates and evaluates moves. It did not cover the piece that cannot be traded. Two properties of the king transfer:

- **The king is never developed.** No opening plan spends tempo improving the king; early king moves are weakness. In fleet terms: routing *R2 disposals* through the human early, one at a time, spends his scarce tempo on moves the machinery could bundle. The MAINT-88 quick-close worksheet was the correct counter-pattern — five low-risk closes presented in one pass, each closing on one spoken line.
- **In the endgame the king activates.** Reduced material makes the king a fighting piece, and its activity often decides the game. The fleet's endgame positions are the scheduled constitutional checkpoints: the C3 review (open since MAINT-80, ~2026-11-30 target) and the CE sunset review (2026-12-28, MAINT-217). These are exactly the positions where his attention should *concentrate*, because they decide what authority the gates hold afterward.

**Ramification:** reducing R1/R2 load is not about replacing him — the directive's word "replacement" overstates what the mechanism should do. It is about **spending the king where the king is constitutionally required.** The C3 review and the CE sunset are the two positions in the next quarter where his judgment is load-bearing and unbundlable; everything queued behind routine dispositions is competition for the attention those two deserve.

## 3. Proposals (P6–P8, continuing the P-numbering of the 2026-12-15 multi-step-ahead note)

### P6 — Ruling-latency column in Outstanding.md

The MAINT-89 Owed-Rulings Register was STRUCK (MAINT-90) — a full register was correctly judged heavier than the problem. The lighter instrument is a **column, not a register**: each Outstanding row gains the date its deposit landed, so ruling age is visible at a glance without any new file, index, or derived view. Additive, fail-closed, no behavior change beyond visibility. This makes queue latency (Finding 2) a standing metric instead of an archaeology exercise.

### P7 — Ruling-digest format for R1-class ratifications

For ratifications whose substance is "the verification underneath happened," add a one-screen digest block to the deposit: what was verified, by which seat, at which pin, with the second-reader named and any bias stated inline — so his labor is *choice*, not re-reading evidence that two other passes already checked. Guardrails that keep this inside Rule 9:

- The digest is a **claim, not trust** (the QCP Handshake principle, MAINT-86): it names its verifiers and pins, and remains falsifiable.
- STRIKE stays a first-class line in every digest, so "I did not re-read and I am not ratifying" is always an available, cheap move.
- Constitutional items (R3) are ineligible for digest treatment — they get the slower look, always.

### P8 — Ratifier-load line in Decision Metrics

One standing line per cycle in the Decision Metrics stack: counts of rulings received per class (R1/R2/R3), median deposit-to-ruling latency, and count of items aged past a stated soft horizon. Reporting only — HUMAN-ONLY thresholds untouched, nothing routes automatically, activation stays his (the Auto-proceed control-page pattern: OFF until he sets it). This gives the C3 review and the CE sunset **data instead of anecdotes** about how much of the loop actually ran through him.

## 4. Limits, stated honestly

- **Rubber-stamp pressure is a real risk.** A digest that makes ratification *feel* free will get ratified more. The mitigations in P7 are partial; the honest additional mitigation is that digests must disclose what the composing seat could *not* check, which the abort-ledger discipline already produces naturally.
- **The taxonomy is self-applied.** This note classes its own proposals as R2. Ksarith may re-class any of them as R3, which is exactly the point of keeping R3 un-automatable.
- **View limits.** I verified the surface records named below at their pins; I did not re-read the full Intake Log rows or recompute the checkpoint brief's counts, and I have not read the C3 review's terms (it has not been composed).

## 5. Pre-drafted ruling lines (severable)

1. `RATIFY P6` — the latency column goes into Outstanding.md at the next organizer pass.
2. `RATIFY P7` — the digest format is adopted for future R1-class deposits, guardrails as written.
3. `RATIFY P8` — the ratifier-load line is added to Decision Metrics in reporting-only mode.
4. `DEFER P6–P8 to the C3 review` — bundle them into the gates-operated-period review, which is the position the king should fight from anyway.
5. `STRIKE` — record the taxonomy as read-only background.

**Lean:** P8 first (measurement precedes the other two; it is also the only one that changes nothing), then P6, P7 at C3. Bias disclosed: I compose the deposits this format would summarize, so P7 reduces my own hand-off friction as much as it reduces his reading load — treat that interest as weighted.

## 6. Provenance and pins

- DeepThinker definition and chess-strategy analogy, ksarith/Nexus `coalition/workers/DeepThinker.md` (read 2026-12-15, head `7c84278`).
- Gates-as-replacement directive, Ksarith 2026-11-02 (LF intake-era record; quoted in §0).
- V6 division of labor, MAINT-154; verification-replaces-ratification, MAINT-151/152; MAINT-89 STRUCK and MAINT-90 ruling set; fired-not-executed triggers, MAINT-90; pre-drafted-line precedent, MAINT-86/88/140; QCP Handshake "claim, not trust," MAINT-86 (8.1–8.2 ratified, 8.3 struck).
- C3 deferral, MAINT-80/90; CE sunset 2026-12-28, MAINT-217; P1–P5 of the same-day multi-step-ahead note, Nexus `dabf7121`, routed per MAINT-221.
- EIP v0.8 checkpoint brief, Nexus `coalition/notes/EIP_v0.8_Checkpoint_Brief_2026-12-15.md` (16 Intake Log rows, none after 2026-11-07; shadow-mode decision-metrics direction of 2026-12-15).
- Non-independence: composed by Vibe (Co-Author seat, standing primary), which is also the depositing seat for most items this format would digest — interest disclosed in §5.
