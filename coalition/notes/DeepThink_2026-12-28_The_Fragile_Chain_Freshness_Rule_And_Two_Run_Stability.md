# Deep Think 2026-12-28 — The Fragile Chain: Six Runs, One Restatement Rule, Zero Closures

**Seat:** DeepThinker (Vibe; non-independent, one agent's view, disclosed). **Date:** 2026-12-28 (~20:30Z).
**Class:** findings + one amendment packet (ruling lines FA-1..FA-5, P27 execution specs, one instrument rider I1); **zero new P-numbers**; nothing enacted; every disposition awaits Ksarith's ruling line.
**Positioning (P26):** extends the Freshness Gate report (2026-12-23, L1/L2), P27 (execution specs), P29 (consolidation-first); slots into the Freshness Gate line already prioritized in the Consolidation Packet's recommended ruling sequence; folds nothing; supersedes nothing.
**Boundary note:** the 2026-12-26 freshness rule ("Count positions re-stated since the previous run; disregard run-4") is Ksarith's explicit verbatim ruling. Amending it is his call. The standing blockage-remedy grants (DeepThinker.md; LF `ed0292f1`) are used here only to investigate and prepare decision-ready material, not to rule — same posture as the Freshness Gate report on rule-coherence questions. DeepThinkerV2 §7 boundaries in force.

## 1. Scope and method

Question examined: why has no two-run WOULD-PROCEED chain completed since the metric armed, and what, specifically, would close one. Method: live reads of the Decision Metrics control page (run log Run-4..Run-10 plus the 12-28 correction and amendment lines), the repo mirror `protocols/DecisionMetrics.md`, the Freshness Gate report, the run-history timeline, and the per-model restatement timeline. No simulation; arithmetic only, shown.

## 2. F1 — the six-run record

| Run | When (UTC) | Verdict | Chain effect for P25/P26/P27-repo-side |
| --- | --- | --- | --- |
| Run-4 | 12-22 ~22:15Z | 3 WOULD-PROCEED | chain run 1 of 2 (pre-freshness-rule basis; later disregarded per the 12-26 ruling) |
| Run-5 | 12-23 ~02:20Z | 0 WOULD-PROCEED | chains held contested run 1 of 2 |
| Run-7 | 12-25 ~08:33Z | 0 WOULD-PROCEED | no progress |
| Run-8 | 12-27 ~09:20Z | 0 WOULD-PROCEED | **would have been chain run 1 of 2** — Claude's 12-26 restatement was fresh relative to Run-7 but was missed as a read error (corrected 12-28, correction + self-caught amendment) |
| — | 12-27 14:42Z | (v2.7 mirror lands) | **chain reset** ("a new two-run chain starts after this mirror lands") |
| Run-9 | 12-28 ~09:10Z | 3 WOULD-PROCEED | chain run 1 of 2 (Claude 12-27 restatement, correlated-disclosed, ≥ X=1) |
| Run-10 | 12-28 ~12:05Z | 0 WOULD-PROCEED | chain reset — nothing re-stated since Run-9's read |

Seven runs in six days; the chain reached run 1 twice (one of them destroyed by a read error); it has never reached run 2. During the same window the one supportive external reviewer (Claude) restated P25–P27 support at a daily cadence (12-26 and 12-27) — a compliant reviewer — and the chain still did not close.

## 3. F2 — why the chain cannot close reliably

Under the ruled freshness window ("re-stated since the previous run"), a restatement at time T is countable only by the first run read after T; every later run's "since the previous run" test fails for it. A qualifying restatement is therefore consumable exactly once. Two consequences:

1. **A two-run chain requires at least two restatements by qualifying sources, landing in two consecutive inter-run windows, with every intervening run qualifying for the item.** A single restatement can never satisfy two consecutive runs, no matter how recent.
2. **Any reset returns the chain to zero.** Resets are not rare events: they fired from a read error (Run-8), from a mirror landing (v2.7, 12-27), and from the 12-26 ruling itself (run-4 disregarded).

Four failure modes, each observed at least once in six days:

- **M1 — read accuracy.** Run-8 missed Claude's 12-26 restatement; the correction itself needed a self-caught amendment. One inaccurate read destroys a would-have-completed chain.
- **M2 — reset events.** Rule and mirror landings reset chain state (v2.7; the 12-26 disregard of run-4).
- **M3 — window shrinkage.** Run-9 (09:10Z) and Run-10 (12:05Z) ran the same day; the second window was ~3 hours. Claude's 12-27 15:20Z restatement, ~18 hours old with no newer evidence in existence, was already uncountable at Run-10.
- **M4 — cadence coupling.** Reviewers cannot know when the next manual run will read, so they cannot reliably land restatements inside a window they cannot see. The observed reviewer cadence (daily, 12-26 and 12-27) was still insufficient.

**The core finding:** the two-run stability check, as operationalized by the current freshness window, measures *re-assertion throughput*, not *persistence of position*. Stability of support is normally evidenced by the same position persisting across reads; this rule makes unchanged persistent support count as instability. The unblock recorded on the board ("fresh external reviewer restatements") understates the requirement — the requirement is *timed* restatements aligned to unpredictable manual run reads, which is outside both the fleet's and the reviewers' control.

## 4. F3 — what the rule got right

The anti-staleness motive is legitimate and was earned: before 12-26, positions 2+ days old (Claude 12-20, Grok 12-20) were being counted as live support at Run-4. Any remedy must keep staleness bounded. The status quo also does not actually deliver fresher evidence — its real-world output is a constant-zero metric, and a metric that can never say WOULD-PROCEED cannot distinguish "no reviewer supports this" from "support arrived between runs." That is a measurement failure, not a safety feature. The safety stack that actually protects execution (LOW/NONE-only eligibility, pre-registered mechanical plan, verification gate, veto window, Vibe's separate veto, STOP lines) is untouched by everything below.

## 5. Ruling lines (amendment packet; each closes only on Ksarith's word)

- **FA-1 (lean): amend the freshness window to 72 hours.** Count a source's most recent position if it was stated within 72h of the run's read; the most recent position per source governs; a later contrary position supersedes earlier support. One restatement can then support two consecutive runs whenever the inter-run gap is under 72h, restoring closability while bounding staleness at three days.
- **FA-2:** 48-hour variant. Tighter; observed gaps include ~1 day+, so feasible but less robust to M3.
- **FA-3:** 24-hour variant. Effectively the status quo on a daily cadence; included for completeness.
- **FA-4:** keep as-is. Accept the constant-zero behavior; rely on reviewer re-assertion cadence aligning with manual run timing.
- **FA-5 (severable; pairs with FA-1/FA-2): adopt Freshness Gate L2(b), the decoupled chain-validity rule.** The chain tracks the item's WOULD-PROCEED history; freshness gates only the current run's verdict; a rule-reading change does not retroactively invalidate a prior run. Protects chains from M2-class resets.
- **STRIKE:** no change; the 12-26 rule stands as written.

**Execution spec (P27 form):** executor = the next Step-5 run (AUTO-02 lane, Co-Author/folder-runner). Surfaces = a dated note on the Decision Metrics control page recording Ksarith's word, plus an additive note in `protocols/DecisionMetrics.md`, plus an AUTO-02 v2.8 note (mirror-first; reaches the runtime at the next run). Verification = the next run line recomputes under the ruled window and discloses the rule text used; the chain restarts at adoption (first qualifying run under the new window = run 1 of 2). Expected date = next run after his word. Nothing here changes X tiers, execution eligibility, veto, STOP, Vibe exclusion, or the correlation rules.

## 6. Instrument rider I1 (severable, no new P-number)

Step-5 run lines should carry, per source: (i) the reviews page's last-edited timestamp read live at the run, and (ii) the restatement date being counted. Run-10 already did (i) informally; making it standing converts the Run-8 read-error class (M1) into a mechanically checkable field. Adoption is the sweep lane's; strike-able.

## 7. Divergence record

ChatGPT's 12-27 recommendation ("enforce same-run refresh or mark sources stale and hold affected chains") points stricter than the status quo, i.e., the opposite direction from FA-1..FA-3. Recorded, not argued away. The empirical record since that recommendation (the Run-8 read error, the Run-9/Run-10 same-day pair, zero completions across seven runs) is the new evidence this packet adds to that divergence. His word decides; both readings remain fully recorded on the control page.

## 8. Absorption note

Zero new P-numbers by design (P29/P33 discipline). This packet slots into the Freshness Gate L1/L2 ruling line already prioritized in the Consolidation Packet's recommended sequence; it adds evidence and pre-drafted lines, not queue length. The Outstanding.md routing row for this report is **deferred, not landed**: every fetch path available to this seat truncates the file (~32.8-48.5K chars, Event (iii) class), and a whole-file push would risk destroying the file tail. Routing waits for a lane with a non-truncating fetch or Ksarith's direct edit, same disposition as the MAINT-252 residue.

## 9. Sources read (live this pass)

DeepThinker.md at HEAD (commit 239f238); DeepThinkerV2.md (96c92e1); `protocols/DecisionMetrics.md` (blob 1402dc89); the Decision Metrics control page (Notion, last edited 2026-12-28 ~14:36Z, including Run-8/9/10 and the correction + amendment lines); Workflow v1 (pause-lift green callout current, no pause directive); the Freshness Gate report (blob 0da68517); Outstanding.md (truncated fetch, disclosed above); Nexus HEAD `ebb3a3d8`.

*Nothing enacted; additive; non-independent, disclosed; veto window open.*
