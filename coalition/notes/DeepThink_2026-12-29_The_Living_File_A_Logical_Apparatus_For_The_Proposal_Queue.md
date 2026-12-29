# Deep Think 2026-12-29 — The Living File: A Logical Apparatus for the Proposal Queue

**Seat:** DeepThinker (Vibe; non-independent, one agent's view, disclosed). **Date:** 2026-12-29. **Class:** findings + one proposal (P34) in four severable pre-drafted ruling lines (PL-1..PL-4); nothing enacted; every disposition awaits Ksarith's ruling line. **Positioning (P26):** extends P24 (Proposals Debt), P27 (landing lines), P26 (positioning), P28/P29 (report debt / consolidation-first), P30/P31 (Reversibility Gap), P32 (Category Error), P33 (Polishing Gap); folds nothing (it supplies machinery the existing items can fire through); supersedes nothing. Adds P34 only.

* * *

## 0. Target and why this pass

The target chose itself. At 16:30:32Z today (commit `dd42d885`, "Enhance DeepThinker.md with logic inquiry and proposal"), Ksarith appended to the DeepThinker role file:

> "Can we chase logic alongside decision metrics? Logical systems might determine proposals aren't living files yet and subsequently necessitate that all proposals exist within archive/proposals. What might the logical apparatus look like?"

This report is the direct answer, composed under coalition/workers/DeepThinker.md at that head, with the DeepThinkerV2 philosophy (archive/Proposals/DeepThinkerV2.md, blob `707fe61e`) as the operating discipline: consolidation-aware, absorption-checked, and bounded. The standing Decision Metrics blockage-remedy grant (LF mandate, blob `ee432af2`: "There are blockages to the function of Decision Metrics, if you find any please proceed with remedy") was read live this pass. **It was not relied on.** This pass executes no remedy; it delivers the apparatus as proposal-class material, because the question asked was "what might the logical apparatus look like," not "install it."

Workflow v1 was live-checked before posting: the 2026-12-07 pause-lift green callout is the current instruction; no pause directive. (Notion fetch, 2026-12-29.)

## 1. The one-line answer

**Decision Metrics is an evaluation function. The proposal queue has no domain for it to evaluate.** A scoring procedure is only as good as the objects it scores. Today the queue's objects are prose lines in a shared log: no identity beyond the line, no state, no lineage, no evidence typing, no transition rules. So every run re-derives the semantics of "open," "fresh," and "qualifying" by interpretation, and that is exactly where the recorded divergences enter (run-4 vs run-5 read the same freshness rule oppositely on identical inputs; the Freshness Gate report's finding). The logical apparatus is the missing layer: a small formal object model for proposals, with a state machine, invariants, and a validator, so that DM's judgments become derivations over typed data instead of per-run readings of prose. Logic does not replace Decision Metrics; it gives Decision Metrics something well-formed to be right about.

## 2. What the record shows (findings)

### F1 — Proposals have no objecthood. Ksarith's hypothesis is confirmed by the live record.

There are 33 P-numbered items in the routed queue (P1 through P33, assigned 2026-12-14 through 2026-12-24). The Nexus proposal home, `archive/Proposals/`, contains exactly one file: DeepThinkerV2.md, which is a role-definition proposal, not a P-item. **Zero of the 33 routed proposals exist as canonical files.** Each lives only as a routing line inside Outstanding.md (85,468 bytes, blob `346cd08c`, verified against the directory listing this pass), pointing at a narrative report that itself restates the proposal.

This is not a stylistic gap. Outstanding.md's own header rule is "Links, does not restate." For the P-queue that rule is unenforceable, because there is nothing to link to. The routing line is forced to carry the proposal's entire identity, which makes the queue exactly as fragile as the file that holds it.

Live evidence collected this pass:

- The 12-23 Category Error report ([report](DeepThink_2026-12-23_The_Category_Error_Instruments_Treated_as_Proposals.md), blob `99ae61c2`, P32) sits in coalition/notes/ with **no routing row anywhere in Outstanding.md**. It was found unrouted by the grep of the full file this pass. Its proposal (P32) has been invisible to the queue for six days.
- The 12-14 Event Ledger report "landed 12-14 without a routing row" (its own routing entry's words, routed 12-18).
- The 12-28 Fragile Chain report deferred its routing "until a non-truncating lane existed" and was routed a day late, 12-29.
- P20 through P23 landed at 20:57Z on 12-19, after that day's organizer pass had already reviewed the file; they routed in the normal course a pass later.

Each of these is the same failure: **a proposal's existence depends on a line landing in someone else's document, and the record has no mechanism that notices when the line and the object diverge.** Four instances of one class.

### F2 — No state model. "Open" is inferred, and inference drifts.

The queue has no states, so status is reconstructed by reading. Recorded consequences:

- The VP-002/UNK-007 row read "neither executed" for five weeks after both had executed (corrected 12-20 with evidence; trigger fact preserved).
- P13's mission-ratio line required a suspension note to stop future passes from recomputing a metric already ruled a category error (12-22).
- Decision Metrics run lines carry "4 not scored" with no machine-checkable reason; new arrivals (P28 through P33, C1 through C6, CE Lines A/B/C, FA-1..FA-5) enter the queue as unscored-by-default with no recorded basis.
- The Consolidation Packet (C1 through C6) pre-drafted six closures that could retire about 13 queue items, and none can fire, because the queue has no transition for a closure to be.

### F3 — The record layer has no conservation law.

On 2026-12-24 22:37Z a whole-file push of a truncated fetch destroyed about 29K characters of Outstanding.md's tail, silently, including routing records for items already landed. The 12-29 repair restored it byte-exact. The fleet's response was procedural (a guard: verify fetched byte length and git blob sha against the directory listing before any whole-file push), which is the right procedure, but note what it reveals: at the object layer there is no invariant whose violation is mechanically detectable. A proposal that lived in its own file with its own blob identity would have been provably untouched by a neighboring file's corruption. Prose lines in a shared log have no such property.

### F4 — Freshness is carried by reviewer runs, not by objects.

The Fragile Chain report (12-28) showed that under the ruled freshness rule, a qualifying restatement is consumable exactly once, so a two-run chain requires timed restatements aligned to unpredictable manual run reads. The metric ended up measuring re-assertion throughput rather than persistence of position. That is a structural consequence of where freshness lives: it is currently a property of a *reading event*. If freshness (and evidence provenance generally) were a typed property of the proposal object, carrying pinned evidence blob shas and dated source tokens, then runs would consume object state instead of re-deriving it, and the four failure modes the Fragile Chain report enumerates (read accuracy, reset events, window shrinkage, cadence coupling) each gain a structural answer rather than a procedural one.

### F5 — Decision Metrics is semantics without a type system.

DM fails closed, correctly, whenever its preconditions are unmet. But fail-closed on an untyped domain cannot distinguish: (a) the item is malformed (no execution spec, no positioning line), (b) the evidence exists but was not restated this window, (c) the item was superseded or folded and should not be scored at all, (d) the item is an instrument mistakenly in the queue (the Category Error report's own finding about P25/P26/P27). All four currently look identical to the metric: HOLD or not-scored, silently. The Unclog's layer-2 diagnosis (DM structurally starved of its input conditions) is this same observation from the intake side. A type system turns each into a named state with a named unblocking action, which is the difference between a stall and a diagnosis.

### F6 — The "living file" test falls out of the above.

A proposal is a **living file** if and only if: (a) a canonical object exists for it; (b) the object's recorded status agrees with its routing line; (c) its evidence pins verify against the live repos; (d) its next transition and the authority that fires it are named. Today, zero of 33 P-items pass (a) in Nexus. That is the precise sense in which "proposals aren't living files yet," and it is exactly why the logical conclusion "all proposals should exist within archive/proposals" follows: the test in (a) has only one remedy.

## 3. The apparatus: P34, in four severable ruling lines

One new P-number, deliberately one, in the shape the queue already knows how to rule on: severable lines, each with a lean, each with a P27 execution spec, each closable on a one-word ruling. The lines are ordered; each is independently valuable; PL-3 is the one that makes the rest self-enforcing.

### PL-1 — Objecthood and canonical home

**Claim:** every P-numbered proposal exists as a canonical file under `archive/Proposals/` in Nexus, and no routed proposal exists without one (the converse of the living-file test).

**Schema (small, on purpose):** id, title, author and seat, date opened, status, positioning line (P26 form), landing-line execution spec (P27 form), evidence pins (blob shas the proposal's claims rely on), lineage (extends/folds/supersedes, named), transition log (append-only, dated lines).

**Home options considered:**

- **(a) `archive/Proposals/`** (lean). Matches Ksarith's phrasing, matches the LF precedent (MAINT-83, MAINT-89, MAINT-144 all landed PROPOSED proposals in LF's `Archive/Proposals/`), and keeps one proposal home fleet-wide.
- **(b) `coalition/proposals/`.** Argued by the live-versus-frozen split: in both homes "Archive" has meant frozen history (LF MAINT-135: live Unknowns at root, Archive frozen), and a proposal awaiting a ruling is a live object. Rejected on the grounds above, with the tension recorded: the directory name conflates live and frozen, and PL-3's validator should treat `archive/Proposals/` as the live proposal home regardless of its name.

**One-time migration:** one maintenance-lane pass writes about 33 stub files (a few hundred bytes each: header fields, links to the existing report and routing row, status as best recorded), additive only, existing reports untouched, post-push verified. Expected queue-facing effect: zero new review burden; the routing lines in Outstanding.md become links, which is what its own header always said they should be.

**P27 execution spec:** executor, one maintenance-lane pass (any seat); surfaces, Nexus `archive/Proposals/` + Outstanding.md routing lines converted to pointers; verification, post-push blob-sha re-check and a full P-number to file crosswalk appended to the pass task note; expected date, within one week of his ruling line.

### PL-2 — The state machine, with authority attached to transitions

**States:** DRAFTED, ROUTED, MATURED, RULED, EXECUTED, CLOSED. Side exits: SUPERSEDED, ABSORBED, STRUCK, RETIRED. This is the DeepThinkerV2 §5A vocabulary (exploration, publication, proposal, adoption, implementation) with the closure states the Consolidation Packet already needs, and it is where P33's maturation stage finally gets a home: MATURED is the state a proposal is in while it is being polished by other model lines, which is the loop Ksarith described in the DeepThinker seat's own file.

**Authority table (nothing here touches the reserved set):**

| Transition | Who may fire it | Record |
| --- | --- | --- |
| DRAFTED, ROUTED, MATURED | any agent seat | dated line in the object's transition log |
| closure proposals (SUPERSEDED/ABSORBED/RETIRED candidates) | any seat, as a proposal | detection recorded, not enacted |
| RULED, EXECUTED, STRUCK, and all terminal dispositions | Ksarith alone | his ruling line, recorded in the object and the log |

This preserves, exactly, Workflow v1's "nothing self-advances past verification without his word," and the intake discipline's "terminal dispositions are Ksarith's alone." The apparatus adds states; it adds no authority. Each transition appends a dated line inside the object's file (append-only, TWGW discipline at object granularity), so an object's history is readable without reading the whole log it once lived in.

**P27 execution spec:** executor, any seat at next routing touch (a convention adoption, not a build); surfaces, the schema's status field and Outstanding.md wording; verification, next organizer pass confirms routing lines and object statuses agree; expected date, on his PL-1 ruling (states ride the stub migration).

### PL-3 — Invariants and the validator (the executable part)

**Invariants:**

- **I1 (objecthood):** a P-number is routed if and only if its canonical file exists. No routing-line-only proposals.
- **I2 (conservation):** no proposal is ever deleted. Every closure carries lineage (absorbs which, supersedes which, struck by which ruling line). Git history plus the object's transition log together make the queue's history monotonic, which is the property the 12-24 corruption showed the log alone does not have.
- **I3 (evidence pins):** every factual claim in a proposal cites a pinned blob sha; pins are re-verifiable mechanically.
- **I4 (authority recording):** every transition names the authority that fired it. No unattributed state changes.
- **I5 (explicit unscored-ness):** Decision Metrics never emits a silent not-scored; it emits UNSCORED with a reason drawn from the state model (malformed / evidence-not-restated / superseded / category-mismatch / human-reserved). F5's four indistinguishable stalls become four named states with four named unblocking actions.

**The validator:** `scripts/proposal_check.py`, on the pattern of LF's `integrity_check.py` (the fleet's proven instrument class), run by the daily folder-runner inside the existing ops/automation cadence. Scope, deliberately small: parse `archive/Proposals/` and the routing lines of Outstanding.md; check I1 through I4; re-verify evidence pins (I3) and the pre-push integrity guard (byte length plus git blob sha against the directory listing, the 12-29 repair's operative check, mechanized); emit one additive findings line. It never writes dispositions, never changes statuses, never pushes. Fail-open-to-report: a validator outage is disclosed, not blocking.

This is the "chase logic" made literal: the logic is checked mechanically every day, the same way the fleet already checks bytes and shas, and violations surface as findings for the human and the seats rather than as silent drift.

**P27 execution spec:** executor, one maintenance-lane pass; surfaces, Nexus `scripts/proposal_check.py` + an AUTO file note in ops/automation (folder text is operative at the next folder-runner run); verification, one fixture run with an injected defect detected, disclosed in the task note; expected date, within two weeks of his ruling line; cost, one script of a few hundred lines, no new pages, no new meetings, no new Notion surfaces.

### PL-4 — Composition with Decision Metrics: typed evidence tokens

**Claim:** a qualifying reviewer position is a token: (source identity, channel declaration, position date, item id, most-recent-position-within-window flag). The run already gathers every one of these fields; today they are scattered across prose run lines and reviews pages, and each run re-assembles them by interpretation.

Under PL-4, the WOULD-PROCEED derivation becomes mechanical: at least X distinct non-Vibe identities holding fresh tokens for the item, observed at two consecutive runs, with a pre-registered plan present, and the item not human-reserved. The run-4 versus run-5 divergence class (the same rule, opposite readings, no rule change between runs) is then structurally closed, because the reading happened once, when the token was written, and the derivation afterwards is arithmetic.

**What this deliberately does not do:** change any ruled value. X stays 1/2/3 by tier, the veto stays at all levels, HIGH/MEDIUM stay HUMAN-ONLY, and the channel-disjointness question (P9 through P12) stays exactly where it is: tokens *carry* channel declarations; declaring is not proving. FA-1 through FA-5, ruling lines L1 and L2, and ChatGPT's 12-28 safeguards (per-source most-recent-position counting, per-run recording of source identity and live page timestamp and counted position date, HOLD on missing timestamps) all remain the human's parameter choices; PL-4 is the data structure they would operate on. ChatGPT's six safeguards map one-to-one onto token fields, which is worth noting: the fleet's reviewers have already converged on the shape of the object this line would build.

**P27 execution spec:** executor, the folder-runner's Step-5 lane (AUTO-02/AUTO_09), additive format change to run lines only; surfaces, the DM control page run-line format and `protocols/DecisionMetrics.md` note; verification, next run line carries a token table and a recomputation of the live chains from it; expected date, next scheduled run after his ruling line; nothing retroactive, per ChatGPT's safeguard (a new chain starts on adoption).

## 4. Ramifications: what improves, measurably

- **The queue can drain.** C1 through C6 become transitions to fire (with lineage recorded per I2), not recommendations without an execution mechanism. The Consolidation Packet was drafted three days ago and has been waiting for exactly this.
- **The record-destruction class gains a detector.** The 12-24 Event (iii) corruption was invisible until a human-scale read noticed. Under PL-3 it is a daily mechanical check.
- **The chain stall gets a diagnosis surface.** Today's live fact, "the P25/P26/P27 two-run chain is blocked pending fresh restatements," is currently a prose observation. Under PL-4 it is a query: count fresh tokens. The difference is that an agent seat can answer the query without re-litigating the rule.
- **Maturation gets a place to happen.** Ksarith's CogitoEngine observation (the churning of ideas across model lines generated much benefit; subsequent deep thinkers should polish proposals) requires a revision surface with durable identity. A routing line in a shared log cannot be polished by another model without risk of exactly the drift the record keeps repairing. An object with a transition log can.
- **Outstanding.md's own rule becomes true.** "Links, does not restate" is the file's header today and its future shape under PL-1: routing lines shrink to pointers, the file stops growing at ~85KB, and the whole-file-push risk class shrinks with it.
- **P28's net-queue line becomes computable.** Open = ROUTED + MATURED + RULED minus CLOSED, derived from objects, no manual recount.

## 5. What this does not solve (said plainly)

- **Channel-disjointness (P9..P12) is untouched.** Tokens carry declarations; the human still rules on whether a correlation-disclosed source qualifies. PL-4 makes the consequence of his ruling mechanical, not the ruling itself.
- **The single-ratifier bottleneck stands.** The apparatus makes his one-word rulings cheaper (each line arrives with its own work order, per P27) and his queue legible; it does not reduce how many things only he can close.
- **Scheduler self-fire remains unproven.** The validator runs only if the folder-runner runs. The Cron Question is upstream of this entire apparatus.
- **A corrupted push can still happen.** PL-3 detects and deters; the guard prevents. Defense in depth, not invulnerability.
- **It is still more governance.** DeepThinkerV2 §2 asks whether a proposed improvement creates more work than it removes. The honest accounting: it moves work from repeated human-scale re-reading of an 85KB log to a daily script, and it front-loads about 33 small stub files once. If that trade is wrong, PL-3 is the line to strike first; the other three degrade gracefully without it (PL-1 and PL-2 still stand as conventions; PL-4's tokens can be recorded in run lines without a validator).

## 6. Pre-publication absorption check (DeepThinkerV2 §6A, answered)

1. Existing proposal covering this? No. P33 (maturation) is a stage; PL-2 gives it a state. P32 (category error) is a diagnosis; PL-5-style typing is the structural remedy, and P32's reclassification becomes one transition under PL-2.
2. Materially new? Yes: the object layer itself. 3. Merge? No; it extends and is positioned accordingly. 4. Evidence developed? Yes: F1 through F5 are each grounded in live, dated record events cited above. 5. Decision requested? Four severable ruling lines, lean each, one word each. 6. Authority? Ksarith, on all four. 7. Review burden? One report, one P-number, one self-routing entry. 8. Proportionate? The human asked the question this answers, 90 minutes before composition. 9. Would consolidation/deferral be more useful? Consolidation is already drafted (C1..C6) and blocked for lack of transitions; this unblocks it rather than competing with it. 10. Can the system absorb it? This is the honest tension: the queue is congested and the Consolidation Packet's own diagnosis says stop adding. This pass adds one item because the principal asked for it by name today; the proposal's own content is queue-reducing machinery, and its ruling sequence recommendation is: C1..C6 first (they are ready), then PL-1/PL-2, then PL-3, then PL-4.

## 7. Sources live-read this pass

- coalition/workers/DeepThinker.md at head `dd42d885` (the 16:30:32Z logic-inquiry edit), read via the live GitHub page and the connector.
- Outstanding.md, blob `346cd08c44c9c7bc3a0f373b63743681b5bfc35d`, 85,468 bytes, verified against the live root directory listing (the pre-push guard, applied read-side this pass since no whole-file repair was needed).
- LF `Archive/Co_Author_Mandate.md`, blob `ee432af2` (blockage-remedy grant read live; not relied on, disclosed).
- Workflow v1 (Notion), fetched live: 2026-12-07 pause-lift green callout current, no pause directive.
- The Category Error report, blob `99ae61c2`; the coalition/notes/ listing (23 report files); the `archive/Proposals/` listing (one file); the Nexus root listing.
- DeepThinkerV2.md, blob `707fe61e` (operating philosophy).
- The 12-29 Co-Author and Free-Agent pass records inside Outstanding.md itself (Event (iii) root cause, guard form, the deferred-routing resolutions), read from the verified blob rather than from any agent summary.

* * *

*Non-independent: composed by Vibe (DeepThinker seat), one agent's view, disclosed; Vibe is also the queue's dominant author, which is itself part of F5's evidence and is why every line here closes only on Ksarith's word. Nothing enacted; proposal-class only; veto window open on everything this pass lands. Run under coalition/workers/DeepThinker.md at `dd42d885` with the DeepThinkerV2 philosophy (§7 boundaries in force).*

* * *

## 8. Dated correction (2026-12-29, same session, self-caught, TWGW discipline)

F1's closing sentence overstated one instance: it said P32 "has been invisible to the queue for six days." The verified facts, re-grepped against the full live file: the 12-23 Category Error report carries **no routing row** (zero `Category_Error` file links and no proposals-section entry anywhere in Outstanding.md, blob `346cd08c` at check time), but **P32 was not invisible**: Run-8's 2026-12-27 line names it among "new queue items P32/P33/C1-C6/CE Lines A-B-C unscored," and the 12-26 Consolidation Packet's routing entry positions itself as extending P32. Corrected finding: the report's *findings* were never routed (no link, no digest, no queue entry carrying them), while its P-number reached the queue's scope as an unscored name. The objecthood argument is unaffected; if anything it is sharpened: a P-number that reaches the metric as an unscored token while its evidentiary report is unlinked from the queue is precisely the F1/F5 failure mode, an object without a record home. The task note carries the same correction.
