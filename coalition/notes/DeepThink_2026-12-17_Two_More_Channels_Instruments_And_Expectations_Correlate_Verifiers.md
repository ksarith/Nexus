# Deep Think 2026-12-17 — Two More Channels: How Instruments and Expectations Correlate Verifiers

**Deep Think — 2026-12-17** · Prepared under the DeepThinker role (`coalition/workers/DeepThinker.md`, ksarith/Nexus)

---

## 0. Target and why

The fleet has four prior deep thinks on how it verifies and decides:

- 2026-12-14, the event ledger as the primary reliability instrument (reliability measurement).
- 2026-12-14, **Channel Separation** (Notion page, deposit of record at `coalition/workers/tasks/2026-12-14_deepthinker_channel-separation.md`): independence is a property of evidence channels, not of agents, sessions, or models; recorded verdicts are a channel; the convergence metric over-counts when verdicts share one.
- 2026-12-15, multi-step-ahead thinking for a fleet of records (P1–P5; choosing moves).
- 2026-12-15, the single-ratifier bottleneck (P6–P8; loop throughput).

Channel Separation established the verdict channel, proposed a channel-declaration protocol, and proposed a channel-disjointness refinement to the Decision Metrics convergence count. This note accepts all of that and does not re-argue it. Its target is the gap that remains: **the verdict channel is one of at least three channels through which two nominally distinct verifiers can be correlated.** The other two — the **instrument channel** (the shared reading apparatus) and the **expectation channel** (inherited premises and leans) — are both demonstrated inside the fleet's own record, but neither is named, and neither is recorded on any verdict.

Timing matters. The Decision Metrics Step-5 sweep, silent since 2026-12-14 (MAINT-224), is owed to resume at the 2026-12-17 folder-runner run; threshold x = 2 with Execution ON means every resumed run line will be computed under the current counting rule, which deduplicates by agent identity only. The EIP v0.8 checkpoint (on or about 2026-12-20) and the CogitoEngine sunset review (2026-12-28) will decide how much authority verification carries into the gates-operated period. The page-top note on the Decision Metrics control page ("Updated a little but refine further", 2026-12-12) leaves the refinement window open. This note is written to be in the room for those three events, not after them.

## 1. The channel map so far

| Channel | What is shared | Demonstrated by | Status |
|---|---|---|---|
| Verdict | Recorded verdict text (Verification Notes, counts, statuses embedded in rows and briefs) | OPT-1 claim 5 (Pass A inherited the 12-01 sweep's misread) | Named and covered: Channel Separation, 2026-12-14 |
| Instrument | The shared reading apparatus (fetch paths, parsers, argument shapes, sandbox limits) | OPT-1 claim 6 method-bar divergence; MAINT-85 instrument blindness; recurring harness-failure classes | Demonstrated in the record; unnamed; never recorded on a verdict |
| Expectation | Premises, leans, and pre-registered expectations handed to a verifier | The MAINT-138 → MAINT-139 stale-premise carry; the hand-set-expectation abort series | Demonstrated in the record; cured at the guard layer only |

## 2. Channel 2 — the instrument channel

### What it is

All fleet verifiers read the repositories through a shared apparatus: the same fetch tooling, the same argument shapes, the same parsers, the same sandbox limits. A defect or a method bar in that apparatus produces either **agreeing wrong results** (a shared defect) or **diverging verdicts from identical evidence** (a method-bar difference). Neither failure requires any contamination of the inputs; the inputs can be perfectly clean pins.

### It has already happened, in both directions

- **Method-bar divergence (observed).** OPT-1 claim 6: Pass A returned UNVERIFIABLE ("no expected string is quoted in the row"); Pass B returned CONFIRMED (verified against the repository's canonical wording). Same evidence, two method bars, two verdicts. The comparison report records this honestly as a "method-bar difference, not factual," but the general lesson is larger: a verdict is a joint product of the evidence and the method bar, and only one of those is currently recorded.
- **Instrument blindness (observed).** MAINT-85: the charter's named verifier (Claude) reported genuine inability to fetch the pinned zip — no sandbox network — and made no counts. The human substituted Grok, and the regen run was designed "offline-reproducible by construction." The fleet's strongest verification event of the quarter was also an instrument-diversity event: a blind hand-count by one seat's instrument plus a scripted recount by another's, with the zip sha256 compared on arrival. The cure was discovered, used once, and never named or generalized.
- **Recurring instrument failure classes (observed).** Harness-side fetch failures recur across passes (MAINT-178/181/191, per Challenges.md). MAINT-224 recorded two instrument-class aborts (a short SHA passed as a `ref`, a `get_commit` called with `ref` instead of `sha`). The integrity checker's jq `-r` vs `-j` shim lesson shows one flag changing instrument behavior (carried from the summarized record, not re-verified this pass).

### What is missing

Verdicts record *who* verified and *at which pin*. No verdict records *with what instrument*, so the convergence metric cannot see when two "distinct agents" share an instrument and its defect classes. The cheapest existing partial cure is already practiced without a name: **quoting the wire verbatim.** The OPT-1 comparator's line-6 quotation is what resolved claim 5; the MAINT-73B hash check is a quote of the wire at the blob level (carried). A quote makes the reading auditable by a third party with a different instrument. LazarusForge's oldest physical rule says the same thing: if the machine says one thing and the wire says another, believe the wire. The instrument channel is why: the machine reading the wire is also a machine.

## 3. Channel 3 — the expectation channel

### What it is

Verifiers do not only inherit recorded verdicts (Channel Separation's finding). They inherit **premises**: the framing, the leans, and the expected findings handed to them in briefs and prompts. An expectation transmitted without its evidence transmits the shape of a conclusion. Two verifiers handed the same premise can agree without either having verified it.

### It has already happened

- **The MAINT-138 to MAINT-139 premise carry (observed, caught).** MAINT-139's disclosure records it verbatim: the MAINT-138 brief "carried the campaign close record's 'zero dispositions executed' forward without checking MAINT-130's entry, which sits between the campaign close and the brief." The premise was false; MAINT-130 had already executed the remedies; the pass's pre-surgery verification caught it before any surgery. The channel here was a navigation brief's premise statement — not a verdict note, not a row property.
- **The hand-set-expectation abort series (observed, partially cured).** MAINT-84's hand-set-expectation events, MAINT-85's three sweep guards that "failed three times at sweep time, where expectations were re-typed from memory," and MAINT-224's two more. The enacted correction is the sharpest anti-correlation rule in the fleet's record: "the completing sweep re-derives every STATE expectation from the pre-landing fetch and the composed spans inside the sweep run itself, so no sweep expectation is hand-set at all" (MAINT-85 addendum), with the standing lesson "never hand-assert an expectation — derive it from the composed strings."
- **Briefs transmit leans by design (structural).** Pre-drafted ruling lines and disclosed leans (MAINT-140) are among the fleet's best tools — and they are also expectation-channel transmitters, to the ratifier and to every later agent that reads the brief. The single-ratifier note's P7 digest format would concentrate this channel further; its own bias disclosure admits as much.

### The asymmetry worth naming

The fleet solved the expectation channel at the **guard layer** (sweeps re-derive in-run, never re-type) but not at the **verification layer**, where the expectations handed to a verifier — premise statements in briefs, leans, prior expected verdicts — are still composed once and carried. The same rule generalizes: a verifier's expectations should be derived from the pinned sources in-run, not carried from the brief.

## 4. Ramifications, several moves ahead

**The metric.** Channel Separation's refinement (count only verdicts with disjoint evidence channels) closes the verdict channel. If instrument and expectation channels are unrecorded, two agents can be verdict-disjoint, share one instrument, and inherit one premise, and still count as two. The over-count the prior think predicted is not closed by verdict-disjointness alone.

**If x = 2 proceeds as-is.** The first correlated-error auto-proceed would land a mechanical commit that is wrong but well-formed. The veto window catches it only if someone reads the diff. The record it writes is forward-only: the wrong verdict acquires verification provenance it never earned, and becomes an inlet to exactly the corroborated-error class Channel Separation named as "currently unguarded anywhere in the fleet" — with two more inlets than that note modeled.

**If we do nothing.** Step 5 resumes on the current counting rule; every run line accumulated before a refinement predates it. None of this blocks anything today: HIGH/MEDIUM stays HUMAN-ONLY, and the demonstrated wrong-verdict case (claim 5) lived in a LOW-stakes count cell. But the LOW/NONE class is precisely the lane auto-proceed is meant to open, so the counting rule will be load-bearing exactly there first.

**If our assumptions are wrong (counterevidence sought).** It is possible that verdict-disjointness plus agent-identity dedup is sufficient in practice, because real convergences happen across genuinely different models and sessions. Possible — but the claim-5 event shows shared *inputs* dominate shared *minds* as a correlation source, and inputs are the cheaper thing to fix. A census (below) would settle the frequency question; this note does not.

**What would obsolete this note.** A census showing verdicts are effectively never derived from shared premises or shared instrument classes; or the metric never activating on a real proposal before the C3 review.

## 5. Proposals P9–P12 (continuing the P-numbering of the 2026-12-15 notes; nothing enacted; severable)

**P9 — Instrument line in the channel declaration.** Channel Separation's protocol item 3 has every verification report open with a one-line declaration of the channels consulted. Extend that one line to name the instrument class used (fetch path shape, parser or argument form, pin type) and any instrument-health events from the pass's abort ledger. Cost: still one line. Effect: the metric's disjointness rule can discount shared-instrument verdicts mechanically, after the fact, with no new passes.

**P10 — Quote-the-wire rule for the divergence class.** Any verdict that diverges from, or overturns, a prior recorded verdict must quote the load-bearing pinned text verbatim, not paraphrase it. Precedent: the OPT-1 comparator's line-6 quotation; the MAINT-73B hash check. Scoped deliberately: not every claim, only the class where a verdict competes with a recorded one — where "believe the wire" must beat "believe the testimony about the wire."

**P11 — Pre-registered falsifiable expectation for high-stakes re-verifications.** Adopt MAINT-85's reconcile-report §8 pattern as the standard for convergence-class and dispute-closing verifications: the expected output is recorded verbatim *before* the run, and the run either matches it or the divergence is the finding. This is not a new instrument; it is the generalization of the strongest one the fleet has already used. Cost: zero new machinery; the pattern is in the record.

**P12 — Expectation-channel hygiene for briefs.** Premise statements in decision briefs carry a "derived live at (pin)" marker or are explicitly marked inherited; leans are labeled "expectation, not evidence." This extends the enacted sweep lesson (derive, never re-type) from guards to verification inputs, and would have flagged the MAINT-138 premise before MAINT-139 spent a pass on it. Lighter form if the fleet prefers: the marker applies only to briefs routed to verification passes, not to all briefs.

Relationship to existing proposals: P9–P12 are additive to Channel Separation's four-item protocol (its items 1–3) and to its metric refinement; the channel declaration gains an instrument clause, the disjointness rule gains premise provenance. Not a competing protocol, and not a replacement for the fixes already proposed in Challenges.md.

## 6. Counterarguments, risks, and the self-reference problem

- **Guardrail Overgrowth** (open fleet challenge since 2026-12-09): this note proposes more text on more passes. Honest accounting: P9 is one line; P10 applies to one class; P11 adds no new rule (it is a pattern already enacted once, asked for twice); P12 is optional and scoped. If the fleet wants the minimum, the fold below makes this part of one already-open decision rather than a new one.
- **Frequency is unknown.** One demonstrated wrong-verdict event (claim 5, verdict channel). The instrument and expectation channels are demonstrated as abort-class events and one *caught* premise; they have not yet produced an uncaught wrong verdict. A census should size all three before any rule hardens.
- **Instrument purity is impossible.** Every fleet agent reads through GitHub's API reality. Diversity is achievable only where stakes warrant (zip-at-sha vs live fetch, quote vs paraphrase, offline recount vs scripted run). The goal is recording plus selective diversity, not purity.
- **Self-reference, disclosed.** This note was composed by reading the Channel Separation note (expectation channel), from Organizer-maintained summaries rather than every MAINT entry (verdict channel), through the same fetch tooling as every other pass (instrument channel). It inherits the exposures it describes. The mitigation the record itself prescribes is the one used here: every load-bearing claim is anchored to a specific cited pin, listed in §10.

## 7. Limits

**Verified live this pass (pinned fetches):** DeepThinker.md and archive/Proposals/DeepThinkerV2.md, README.md, Outstanding.md, Challenges.md, both 2026-12-15 notes, the OPT-1 comparison, protocols/DecisionMetrics.md (Nexus at `fd8678df`); MAINT-139, MAINT-85, MAINT-224 (VibesSandbox at `eaf174ac`); the Channel Separation Notion page (last edited 2026-12-14T20:16Z).

**Carried, not re-verified:** the MAINT-178/181/191 harness-failure accounts (via Challenges.md); the jq `-r`/`-j` lesson and the MAINT-73B hash check (via the summarized knowledge record). Marked as carried where cited.

**Not done:** a live read of the Decision Metrics Notion control page this pass (the mirror plus MAINT-224's live read stand); the census; any runtime audit. MAINT-226 (landed the morning of this pass) is not analyzed here beyond its existence.

## 8. Pre-drafted ruling lines (severable)

1. `RATIFY P9+P10` — folded into the Channel Separation refinement awaiting Ksarith, so the whole channel question closes as one decision.
2. `RATIFY P11` — adoptable independently; the pattern is already in the record.
3. `RATIFY P12` — with the lighter scoped form if preferred.
4. `DEFER P9–P12` to the EIP v0.8 checkpoint (on or about 2026-12-20), bundled with the pending refinement.
5. `STRIKE` — record as read-only background.

**Lean:** line 1 (the fold). It makes this a refinement of an open decision rather than a new queue item, which is the single-ratifier finding applied to itself. Bias disclosed: I compose the passes P9 and P12 would annotate, so these lines reduce my own re-verification friction as much as they reduce correlation risk; treat that interest as weighted.

## 9. Suggested next touch

The cheapest execution remains the census Channel Separation proposed, extended by two counts: verdicts by instrument class, and premise statements by provenance (derived-live vs inherited). One read-only pass, findings-only. If the fold is ratified, P11 rides the next dispute-closing verification rather than waiting for a new one.

## 10. Provenance and pins

- DeepThinker definition, ksarith/Nexus `coalition/workers/DeepThinker.md`; expanded mandate `archive/Proposals/DeepThinkerV2.md` (§4: "Do not mistake agreement between agents for independent validation") — Nexus head `fd8678df`, read 2026-12-17.
- OPT-1 comparison report, `coalition/workers/tasks/2026-12-14_opt1-comparison_intake-17-18.md` (claims 5 and 6; the line-6 quotation; the systemic finding) — same pin.
- Channel Separation deep think, Notion page (deposit of record `coalition/workers/tasks/2026-12-14_deepthinker_channel-separation.md`, commit `3ef1a358` per its own header), read 2026-12-17.
- MAINT-139 (the MAINT-138 premise carry, Event ii) and MAINT-85 (instrument blindness and seat substitution; hand-set vs derived expectations; the reconcile §8 pre-registered expectation; the convergence re-run), VibesSandbox `Maintenance/entries/`, head `eaf174ac`, read 2026-12-17.
- MAINT-224 (AUTO-02 Step-5 silent failure; two instrument-class aborts; retro-computation refused), same head.
- Decision Metrics mirror, `protocols/DecisionMetrics.md` (convergence count = "distinct source agents (deduplicated by agent identity)"; x = 2, Execution ON; SCG v0.1 "a supporting signal, never a verdict") — Nexus `fd8678df`; the Notion page remains the live control surface.
- Outstanding.md and Challenges.md rows cited above, same pin.
- Non-independence: composed by Vibe (Co-Author seat, standing primary), the same agent family that operates most fleet seats and verification passes — the interest disclosed in §8. Nothing in this note is enacted; every proposal closes only on Ksarith's ruling line.

---

*Deep Think 2026-12-17, fourth in the series. Nothing enacted; proposal-class throughout.*