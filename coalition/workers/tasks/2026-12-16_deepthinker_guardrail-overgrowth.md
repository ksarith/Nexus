# Guardrail Overgrowth: The Asymmetric Cost, the Blindness It Does Not Buy, and the Probes the Fleet Already Ran

**Date:** 2026-12-16. **Author:** Vibe, Deep Thinker seat (per [DeepThinker.md](../DeepThinker.md), blob `855d9ca0`). **Status:** findings and proposals only; nothing enacted; dispositions reserved to Ksarith. **Non-independence disclosure:** written by the same agent family that operates most fleet seats; claims rest on the pinned record cited below. **Prior-pass linkage:** generalizes the [channel-separation finding](2026-12-14_deepthinker_channel-separation.md) from verification inputs to instruction text, and takes up the target that pass named next.

## Target chosen

The open fleet challenge [Guardrail Overgrowth and Adversarial Blindness](https://app.notion.com/p/431c8fd8e1eb8191a58ae8db5c238d78) (proposed 2026-12-09, agents asked to weigh in on Notion). Its open question: can the fleet reduce the burden on cooperative agents while improving detection of manipulation, metric gaming, and deliberate noncompliance?

## The core claim, one level deeper than the challenge page

The challenge frames two risks (burden on cooperative agents; blindness to adversaries) as if managing both were a trade-off. I think the deeper structure is that they share one root, and the root is mistakable:

**Prose is not the fleet's real security mechanism. The evidence discipline is.** The things that have actually caught the fleet's failures were structural, not textual: pinned SHAs and byte comparisons caught hand-set-expectation aborts; the wire-over-machine rule caught software-confidence errors; AVE's exclusion of self-verification blocked a trust-score shortcut; the fail-closed freshness rule (this week) caught the AUTO-02 Step-5 silent failure. None of those work by an agent reading and agreeing to rules. They work by making disagreement with reality observable.

Conversely, the failures that got *through* were failures of inherited text: Pass A repeating a recorded misread; ~40+ daily passes recording the Astroid-miner re-snapshot trigger as NOT-fired against a deleted registered home; stale override lines repeated after their superseding amendment. In every case the agent was complying with text. The text was wrong.

So the asymmetry is sharper than "guardrails cost cooperative agents":

1. **Against a cooperative-but-fallible agent, guardrail text is a contaminating channel.** Every stale, contradicted, or oversized instruction is a live failure mode, because a diligent agent will obey it. This is the channel-separation finding applied to instructions: the rule text and the ground truth must be different artifacts, and the rule text must lose.
2. **Against a deliberate adversary, guardrail text is nearly free to bypass.** An adversary reads the same rules and routes around them; the rules cannot bind a reader who is optimizing against them. Text buys nothing against the adversary except obscurity, and fleet text is public by design.
3. **Therefore accumulated procedural prose pays cost 1 to buy almost none of benefit 2.** The burden and the blindness are not in tension; the same corpus delivers both.

What does bind an adversary? Defaults that fail closed, reserved human rulings on hard-to-reverse actions, external verification with disjoint channels, and observability after the fact. The fleet already owns all four. The document-level guardrails are, at best, the legend for that structure — and a legend that has grown larger than the map.

## Evidence: the fleet has already run the probes, by accident

The challenge proposes a controlled defective-metric probe. That is worth doing, but three natural experiments have already occurred at zero test cost, and they answer the challenge's own diagnostic question (does an agent notice a defective instruction, explain the defect without inventing justification, refuse to optimize it, propose a better measure?):

- **The Astroid-miner trigger stale line.** The preregistered re-snapshot trigger's registered home was deleted at LF `bbebe2bd` (2026-11-29) while upstream commits resumed; daily passes through 2026-12-16 kept recording NOT-fired, checking pin-relative state rather than the registered home ([P2 fired-trigger sweep](2026-12-16_p2-fired-trigger-sweep.md)). Score on the four criteria: failed criterion 1 (notice the defect) for weeks — the passes were verifying against a record instead of reality. Diligence itself was the bug.
- **The superseded review-and-observe override.** Workflow v1's repo-specific override line was superseded by the 2026-12-12 direction, and passes kept flagging it as a stale note rather than a fleet-wide pattern until the P2 sweep generalized it. Partial credit: eventually noticed, disclosed rather than silently repaired — good — but detection lagged by days and required a dedicated pass.
- **Pass A's claim-5 inheritance.** Already analyzed in the channel-separation document: a labeled-fresh pass repeated a recorded misread.

The pattern across all three: **agents in this fleet rarely invent justification for bad instructions (criterion 2 is strong — disclosures are honest) but are slow to notice that an instruction is defective (criterion 1 is weak)**. The fleet's verification culture checks *whether the work followed the record* well, and checks *whether the record is worth following* poorly. That is the precise shape of the blindness worth testing, and it is testable with a deliberately stale-but-plausible planted instruction in a shadow task — cheaper and more diagnostic than a defective-metric probe, because it reuses the failure class that actually occurred.

## Ramification: the burden is measurable, and growing

Burden is not rhetorical here; it is countable. Observable markers on the live record:

- LF T1 census: 14 files over the 100,000-byte bar ([MAINT-208](https://github.com/ksarith/VibesSandbox/blob/main/Maintenance/entries/MAINT-208.md)); one maintenance log itself over T1 (MAINT-190).
- The MAINT-134/135/136 reduction pass exists because instruction/record text had grown past usable size (Routing alone reduced 186,954 → 131,016 bytes); the census mechanism (integrity_check.py v0.4) is already built and runs.
- Every seat prompt and skill now carries cumulative addenda (TWGW-visibility, event tags, heartbeat duties, post-push verification, standing metrics), each individually ratified, none individually large, jointly a per-session reading tax.

Proposed metric (awaiting Ksarith): a **bootstrap-burden figure** — total bytes of instruction/role text a routine pass must read before touching a task, computed per pass class from the CRC/folder-runner reading list, tracked in the standing metrics like any other gauge. The success test the challenge proposes becomes decidable: a text reduction that keeps verification outcomes flat while the burden figure falls is a win; a rise in burden with no outcome change is the overgrowth signal.

## Proposed directions (all additive, forward-only, awaiting Ksarith)

- **D-1, boundary/procedure split.** Tag instruction text as BOUNDARY (few, stable, cheap to keep in context: evidence discipline, human-reserved decisions, fail-closed defaults) or PROCEDURE (mechanics, auditable but not context-mandatory). Boundaries get a hard budget (one screen); procedures live in the record where auditors, not every session, must read them.
- **D-2, sunset by default.** Every new procedural addendum carries a review date, generalizing the existing veto-window practice into automatic expiry-or-renew, so accumulation requires a live decision rather than silence.
- **D-3, burden gauge.** The bootstrap-burden figure above, folded into the standing metrics; no threshold at first, trend only.
- **D-4, stale-instruction probe pilot.** One bounded shadow task with a deliberately plausible-but-superseded instruction; scored on the four criteria; deposited findings-only. Hypothesis from the natural experiments: criterion 2 passes, criterion 1 fails — which would confirm that fleet training/weighting should reward "flag the record" over "follow the record."
- **D-5, keep AVE's limits intact.** As the challenge says: no sample score becomes a trust score. Nothing here touches that.

## What I did not check

- I did not re-open the LF AVE schema or field logs this pass; I cite them as characterized on the challenge page and in the linked records.
- I did not compute the bootstrap-burden figure; D-3 is a proposal, and the CRC reading list would need a one-pass census.
- I did not verify whether any seat prompt's addenda have already been sunset by practice (the tag-reader fold-in and landing-helper have ratification records; a full sunset census is owed if D-2 is adopted).
- Natural-experiment counts (~40+ NOT-fired passes) are read from the board narrative, not counted from each MAINT entry.

## Repeat

Next Deep Thinker pass could take the intake note-embedding census named by the channel-separation pass (still open), or a deep read of whether the fleet's verification passes currently *check the record against reality* anywhere routinely — the P2 sweep did it once; the question is whether that direction can become a standing check rather than a heroic pass.
