---
title: Compression Inventory — STATE.md and MAINT_INDEX.md (read-only)
date: 2026-12-05
prepared_by: Claude (non-independent reviewer; no file in any repository was changed)
status: Inventory and candidate plan. Not a ruling, not adopted. Candidate labels need confirmation by the owner or an independent reviewer.
---

# Compression Inventory (read-only, 2026-12-05)

Source: `ksarith/VibesSandbox` `Maintenance/STATE.md` and `Maintenance/MAINT_INDEX.md` on main, read via raw GitHub URLs on 2026-12-05 (STATE head bullet says MAINT-175; commit `7eaa5dc2`). Sizes are byte counts of the fetched files. Line classifications below are mine, from the first ~200 characters of each line plus keywords, and are not line-by-line verified.

## 1. Facts

| File | Size | T1 bar | Headroom |
|---|---|---|---|
| STATE.md | 83,995 B, 163 lines | 100,000 B | about 16 KB (about 7 entries at the recent ~2.3 KB per entry) |
| MAINT_INDEX.md | 105,292 B | 100,000 B | over the bar |

## 2. Precedent already in the repo

At MAINT-152 (2026-11-18) STATE.md had passed its T1 bar. The recorded fix moved older head bullets, the Repair/Update-note sections and pre-MAINT-148 update paragraphs verbatim to `Maintenance/STATE_History.md` (now 61,025 B, "append-only history; lineage only"). The compression proposed here is the same move repeated, not a new mechanism. Any roll for `MAINT_INDEX.md` should follow that precedent's naming and disclosure conventions rather than invent new ones (my earlier draft name `MAINT_INDEX_ARCHIVE_01.md` should be reconsidered accordingly).

## 3. STATE.md composition

| Section (line) | Bytes | Role | Candidate label |
|---|---|---|---|
| Header and "Last updated" (0) | 522 | Card definition and current MAINT pointer | Living |
| Heads at last update (5) | 8,728 | Last-recorded heads that every run compares against live | Living |
| Bootstrap-critical versions (58) | 931 | Verify-live version pins | Living |
| Held queue ("as recorded at MAINT-68") (68) | 48,528 | See breakdown below. The heading is stale: lines reference MAINT-65 to MAINT-108, none later | Mixed |
| Where things live (115) | 798 | Navigation | Living |
| Split note, MAINT-152 (124) | 384 | Explains the earlier roll | Living (pointer) |
| "Update note — 2026-11-11 (MAINT-132)" (127) | 24,105 | Actually 18 per-run update blocks, MAINT-148 to MAINT-175; the heading is stale | Mixed |

**Held-queue breakdown (39 non-blank lines):**
- Lines 70-72, about 0.7 KB: items marked "ruled and executed" 2026-11-08. Candidate: Retired (Archived).
- Lines 73-76, about 0.3 KB: short open items (AP F1/F2/F3 and three-phase disposition, checker investigation, MAINT-67 Part B mandate question) and the Astroid-miner re-snapshot trigger. Candidate: Living. The trigger is a standing constraint.
- Lines 77-89, about 11.8 KB: records of 11-07 to 11-10 intakes and rulings, many "executed" or "ruled." Some are "executed in part" (lines 78 and 79, about 1.1 KB) and need an owner check before retiring. Candidate: Retired for fully executed lines; Living for partial ones.
- Lines 90-113, about 35.5 KB (42% of the file): the Campaign 4 adversarial-sweep kickoff (MAINT-91) and per-audit progress lines MAINT-92 to MAINT-108, each about 1.2 to 2.8 KB, one per audited file. These are progress logs that duplicate the entry files and deposited audit files. Candidate: Retired, keeping the kickoff line and the latest line (MAINT-108) if the campaign's resume point is still live.

**Update-block breakdown:** 18 blocks totaling about 24 KB. The oldest 10 (MAINT-148 to roughly MAINT-160) are about 10.4 KB; the newest 8 are about 13.6 KB. Recent blocks are larger (MAINT-174 and MAINT-175 are about 2.4 KB each). Candidate: roll all but the newest ~8 to history.

## 4. Candidate roll for STATE.md

Rollable, verbatim to `STATE_History.md`, subject to confirmation:
- Campaign 4 progress lines MAINT-92 to MAINT-107: about 32 KB.
- Fully executed 11-08 to 11-10 records and the three "ruled and executed" lines: about 11 KB.
- The oldest update blocks: about 10 KB.

Total about 50 to 54 KB, leaving STATE.md at roughly 30 to 34 KB with its live card intact. Replace each rolled group with a pointer line naming the history file and the MAINT range. Also correct the two stale headings in a dated note, not by rewriting original text.

## 5. MAINT_INDEX.md composition (from the 2026-12-04 measurement; the file has since grown by about 1.5 KB)

- 85 frozen-history rows (LOG-1028, LOG-1029), about 12 KB.
- Per-entry section from MAINT-69, about 80 KB. The newest 40 rows are about 27 KB.
- The file's own convention calls the index a derived navigation map; entry files govern and counts are recounted from them.
- Candidate: roll the frozen-history rows and older per-entry rows (keeping the newest ~40) to a history file following the STATE precedent, leaving a pointer row. Expected result about 40 KB.

## 6. Verification before any landing

1. The pre-roll file must equal the retained rows plus the rolled rows, with order and bytes preserved.
2. The "no gaps" entry recount (MAINT-69 to the latest) and the parked-row recount must still pass, including any rule about where recount reads rows from.
3. Search for other files that link to a specific STATE or index line.
4. One coherent commit per file, with the existing landing guard and post-push byte-exact sweep.
5. Live constraints (for example the Astroid-miner re-snapshot trigger and any standing "owed" items) are carried, not rolled.

## 7. Authority and sequencing

- The T1 split-or-carry decision is recorded as owed to the human. Until he rules, nothing is changed.
- Suggested order: confirm the line-level labels for STATE.md (owner or independent reviewer), rule on the roll, land STATE.md first because its headroom is smaller, then the index.
- Open: whether quiet runs should write a one-line carry instead of a full entry. Measure the share of quiet runs first.

## 8. Not verified

- Line-level resolved versus open status in the held queue.
- Whether Campaign 4 is complete or still has a live resume point.
- Whether anything outside these two files depends on the exact line positions.
