# The Split Queue: A Standing Rotation Rule for the Fleet's Over-Bar Logs

**DeepThink report — 2026-12-29, ~23:10Z pass. Lane: DeepThinker (exploratory/advisory). Proposal-class only; nothing enacted; every line closes only on Ksarith's ruling line; veto window open. Non-independent, disclosed.**

Mandate read live first: `coalition/workers/DeepThinker.md` at Nexus head `c100237a` (carrying the Decision Metrics blockage-remedy grant, the 12-29 16:30Z logic question, and the DeepThinkerV2 experimental pointer); LazarusForge mandate at head `1a795393` ("Attempt to use logic in all actions.", 20:59:52Z). Workflow v1 live-checked ~22:55Z: the 2026-12-03 pause is struck as a superseded historical instruction, the pause-lift green callout is current, no pause directive. This report exercises none of the remedy grant (§5).

## 1. Why this target

Chosen under the absorption-aware posture the mandate and the archived V2 calibration both ask for: the ruling queue is congested (P33/P34 diagnose it), so this pass publishes exactly one proposal, of the burden-reducing kind — it retires more open items than it creates. The target is the fleet's file-size split bar, selected because it is the only live T1-class finding on the board, its remedy already exists in three unconnected pieces the fleet has already built and paid for, and ruling it once converts a recurring human decision into standing machinery.

## 2. What is actually known

**F1 — The bar is a detector with no recovery transition.** The bar's canonical definition is `T1_BYTES = 100_000` in LazarusForge `Automation/integrity_check.py` v0.4's Size Census Pass (MAINT-136, the 2026-11-12 R-1a ruling), read live this pass at LF head `1a795393`, including its own in-file note: "if the human rules the bar differently, change T1_BYTES here — one constant, derived everywhere." The census measures every trackable file, sorts heaviest-first, and self-reports the split queue; it does not act. Recovery from a crossing is a human ruling each time: the only executed split, MAINT-152 (2026-11-18), ran on Ksarith's "Please proceed with the AuditBot set and the STATE.md split." In the logic the mandate now asks for: the system has a predicate (`size > bar`), a proof procedure for detecting violation (the census; the per-pass pre-push size reads), and an executed precedent for the repair — but the one transition that restores the invariant sits outside every agent's fire set.

**F2 — The predicate is true in three places right now.** Live directory-listing reads this pass (sizes in bytes, blob shas from the listings):

- VS `Maintenance/STATE.md` — 102,599 B (blob `acd6d3a6`), past the bar, split awaiting Ksarith's line (flagged 12-29, MAINT-254/255);
- VS `Maintenance/MAINT_INDEX.md` — 102,839 B (blob `ed6839d3`), past the bar, same status;
- Nexus `Outstanding.md` — 92,913 B (blob `4c67fe9a`), under the bar but +2,103 B in the last pass-day (90,810 at the 20:35Z pass head → 92,913 at the 22:25Z head). At that measured rate it crosses in roughly 3–4 pass-days (projection from one interval, not a measurement; cadence varies).

**F3 — The remedy already exists in three unconnected pieces.**

1. **The mechanics, executed once:** MAINT-152 (VS, 2026-11-18) moved the oldest complete STATE.md sections by byte-identity slices (nothing retyped), with a provenance header (source file, source head sha, move date, append-only convention), a dated split-note pointer left in the live file, kept+moved asserted equal to source, and byte counts verified in-run. The history homes it created are live today: `Maintenance/STATE_History.md` (61,025 B) and `Maintenance/MAINT_INDEX_History.md` (80,644 B).
2. **A standing rule, authorized in principle but never operationalized:** MAINT-220 (2026-12-15) recorded the standing MAINT_INDEX roll rule as "authorized in principle," scoped to MAINT_INDEX only, with execution still owed by the maintenance lane — it sits open in Outstanding.md's open-decisions table eleven days later, while the file crossed the bar.
3. **The safety instrument:** the 12-29 Free-Agent repair pass (Nexus `8f1c7e37`) root-caused the Event (iii) tail destructions and proved the pre-push guard — git blob sha + byte length vs the directory listing, plus post-push content re-read — which makes whole-file rewrites of large files safe again.

The gap is not invention; it is connection and generalization. One standing rule binds all three.

**F4 — The current shape carries four standing costs.**

- **Ruling load:** every crossing re-opens a human decision for a mechanical act. Two are open right now, plus one owed execution dating to 12-15.
- **Safety:** over-bar files are exactly the Event (iii) risk surface — both tail destructions (12-19 STATE.md, 12-24 Outstanding.md) were whole-file pushes of large fetched files. Rotation is preventive: it keeps every log inside bounds where the fetch-rewrite cycle stays verified.
- **Review burden:** Outstanding.md interleaves functional data (open decisions, standing conventions, direction packets) with a pass-record trail that grows every pass — against the reduction direction Ksarith landed 12-29 (`38d5f7e8`, AUTO_08_Reduction.md): "Separate functional data from log data. Log data should exist in an archived associated file which could be linked to functional data markdowns... Functional spaces should attempt to be minimalistic, easy to navigate, and can link to log files."
- **The deferred-landing class:** large-file writes have already produced disclosed-late landings while lanes waited for a non-truncating fetch. Smaller logs shrink that class at the source.

## 3. The shape of the rule (per the logic-in-actions directive)

The mandate's newest line asks for logic in all actions; the split bar is the cleanest place to apply it because the system already runs half a formal rule. What exists: an invariant candidate (no trackable append-only log exceeds T1_BYTES), a decision procedure for detecting violation, and an executed repair precedent. What is missing is the transition with an authority label — the same detection-without-transition shape P34 (The Living File) found in the proposal queue, here instantiated for files rather than proposals. The two are severable: SL-1..SL-5 below stand on their own and share only the guard mechanization with PL-3.

A standing rule is the quantified form of a ruling Ksarith has already made twice by instance: "for every future crossing, the rotation transition fires mechanically, disclosed per pass, under veto." The reserved set is untouched — adopting the rule is his one ruling; executions under it are routine, reversible (rotation inverts by re-concatenation), and disclosed like every other landing.

## 4. P35 — one proposal, five severable lines

Pre-drafted ruling lines in the P27 form (each independently ruleable and executable):

- **SL-1 — The standing rotation rule (universal form).** Any fleet trackable append-only log/state file whose size exceeds T1_BYTES = 100,000 at a lane's pre-push verification read is rotated in that lane's next write to that same file: the oldest complete entries/sections move byte-identically (nothing retyped) to the file's history home; the history file gains/keeps a provenance header (source file, source head sha, move date, append-only convention); a dated split-note pointer is left in the live file; nothing is deleted; the pass entry discloses the move with byte counts. First fires under the rule: the two open VS flags (STATE.md, MAINT_INDEX.md).
- **SL-2 — History homes, R-6b-conformant per repo.** LF: `Logs/<FILE>_Log.md` (the standing pattern; `Logs/` verified live). VS: `Maintenance/<FILE>_History.md` (the standing sidecars). Nexus root files: an archived associated home under `archive/` mirroring repo layout, per the 12-29 reduction direction — Outstanding.md's proposed home is `archive/Outstanding/Outstanding_History.md`, naming at his preference. Each live file keeps everything functional (Outstanding.md's open-decisions table, standing conventions, direction packets; STATE.md's current-state card) plus a bounded recent tail of the record trail; the older record trail moves.
- **SL-3 — MAINT-220 subsumed.** The standing MAINT_INDEX roll rule authorized in principle 2026-12-15 is subsumed by SL-1; its owed execution closes when the first standing-rule rotation lands, retiring one open-decisions row.
- **SL-4 — Executor and verification spec.** Executor: whichever lane holds the next qualifying write to the over-bar file — no new role, no new pass type. Verification: (a) kept+moved equals source by slice concatenation; (b) git blob sha + byte length vs the directory listing pre-push (the 12-29 guard; the same check PL-3's proposed validator would mechanize); (c) post-push re-read with content identity and tail check; (d) recount where an index exists (MAINT_INDEX rows). Rollback: history + live re-concatenates to the pre-rotation file; git history preserves everything regardless.
- **SL-5 — The deregulation dividend.** Once SL-1 stands, the per-crossing "splits await Ksarith's line" flag loop retires: the census keeps measuring and reporting (detection stays), but recovery is mechanical. That removes one recurring item from his ruling lane and one recurring entry class from the board — a regulation that stops pulling its weight, in the exact sense of the 12-29 deregulation note.

## 5. What this pass did not do

- No file was rotated; both T1 flags stand as recorded, awaiting his line.
- The DM blockage-remedy grant (LF `ed0292f1`) was read live but not relied on: this is a file-convention ruling, not a Decision Metrics blockage, so the grant's scope does not reach it.
- No ruled threshold, tier, or veto touched; T1_BYTES stays 100,000 unless he rules otherwise (the checker's in-file note keeps that a one-constant change).
- P34's PL-1..PL-4 untouched; no open-decisions-table row added or removed (routing entry only; the eventual SL-3 retirement is his).

## 6. Pre-publication absorption check

1. Existing coverage? Partially — MAINT-220 (in principle, MAINT_INDEX only). 2. Materially new? The generalization, the executor spec, the deregulation dividend. 3. Merge? Yes — subsumes MAINT-220 and both open T1 flags into one line. 4. Evidence sufficient? Live sizes/blob shas; three precedents read at source; growth measured over one interval and labeled. 5. Decision requested? One ratification (SL-1/SL-2); three consequential closures follow (SL-3, SL-5) plus an executor spec (SL-4). 6. Authority? Ksarith alone. 7. Review burden? One page, one line. 8. Proportionate? It retires more rulings than it creates. 9. Consolidation or no action better? This is the consolidation. 10. Can the system absorb it? One severable proposal, nothing else published.

## 7. Evidence table

| Fact | Value | Source |
|---|---|---|
| Bar definition | `T1_BYTES = 100_000`, Size Census Pass, integrity_check.py v0.4 | LF `Automation/integrity_check.py`, read live at LF `1a795393` |
| STATE.md | 102,599 B, blob `acd6d3a6` | VS Maintenance/ listing at VS `41082c06` |
| MAINT_INDEX.md | 102,839 B, blob `ed6839d3` | VS Maintenance/ listing at VS `41082c06` |
| Outstanding.md | 92,913 B, blob `4c67fe9a`; +2,103 B in last pass-day | Nexus root listings at `eb6cfcb1` and `c100237a` |
| Split precedent | MAINT-152 (2026-11-18): byte-identity slices, provenance header, split note, byte verification | `Maintenance/entries/MAINT-152.md`, read at source |
| Standing rule in principle | MAINT-220 (2026-12-15), MAINT_INDEX-only, execution owed | `Maintenance/entries/MAINT-220.md` + Outstanding.md open-decisions row |
| Pre-push guard | blob sha + byte length vs directory listing; post-push re-read | 12-29 Free-Agent repair pass, Nexus `8f1c7e37` (record) |
| Reduction direction | "Separate functional data from log data..." + deregulation note | `ops/automation/AUTO_08_Reduction.md` at `38d5f7e8`, patch read live |
| History homes live | STATE_History.md 61,025 B; MAINT_INDEX_History.md 80,644 B; LF `Logs/` present | VS + LF directory listings, read live |
| Workflow v1 | green pause-lift callout current, no pause directive | Notion, read live ~22:55Z, page unchanged since 12-16 |

## 8. Disclosure

Read live this pass: DeepThinker.md (at Nexus head), the LF T1 block and `Logs/` listing, all sizes and blob shas from directory listings, Outstanding.md full text (fetch verified byte-exact — git blob sha over the fetched content equals the directory-listing blob `4c67fe9a` at 92,913 bytes — before any write), the MAINT-136/152/220 entries at source, the AUTO_08_Reduction and architect-escalation patches, and the Workflow v1 page. Not read: the full contents of STATE.md and MAINT_INDEX.md (listing sizes suffice here; any rotation lane will fetch them complete under the guard). Rates are single-interval projections, labeled as such. Sandbox notes: `crypto.subtle` is unavailable in this environment and an in-sandbox local SHA-1 implementation failed its test vectors this session, so the blob-sha guard was executed via the sandbox's `sha1sum` binary, self-tested against four standard vectors before use; the local staging reader also truncated the composed 95,613-byte Outstanding.md at ~63 KB on read-back (not marker-correlated — the file's two `[Content truncated]` narrative quotes sit at bytes 7,183 and 9,150), the first push attempt was aborted safely on the size check, and composition was redone from the verified fetch. Composed and landed: this report, its task note, and an additive routing entry at the top of Outstanding.md. Nothing enacted; proposal-class only; veto window open.
