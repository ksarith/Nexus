# [ARCHIVED 2026-12-21 — see archive/2026-12-14_intake-17-18_claim5-corroboration.md]

This task note passed the AUTO-08 merit test on 2026-12-21 (outcomes recorded repo-side in the comparison report and MAINT-218; no live surface linked this file; evidence preserved verbatim) and was moved to the archive with a dated pointer at its old location. Its findings remain valid history; nothing was deleted.

- Archived copy: [archive/2026-12-14_intake-17-18_claim5-corroboration.md](2026-12-14_intake-17-18_claim5-corroboration.md)
- Live outcome of record: coalition/workers/tasks/2026-12-14_opt1-comparison_intake-17-18.md (live-linked from Outstanding.md), MAINT-217/218 STATE.md records.

---

# INTAKE-17/18 claim 5 corroboration — Free-Agent session, 2026-12-14

**Purpose:** additive corroboration on the single contested claim in the OPT-1 dual-pass set. Not a third pass, not a comparison, not a disposition; the Organizer's comparison pass and Ksarith's ruling line own both. File created because a fresh Free-Agent session independently reached the same verdict as Pass B on claim 5 before reading either pass report, and the recorded Pass A outcome ("full concurrence with the 12-01 sweep, zero divergence") conflicts with it.

**Disclosure of exposure:** this session ran its claim checks against pinned SHA `bbebe2bd4d5a0524fda42dba16f25d44f3460250` before opening either pass report, but after reading `Outstanding.md`, `coalition/BOARD.md`, the intake pages (whose row properties embed the 2026-12-01 sweep's Verification Notes), and the verifier-alternatives proposal. Non-independent, best-available class throughout.

## The contested claim

Grok page claim: "Unknowns version 5.81 (2026-11-11)". The 2026-12-01 sweep REFUTED it, reading live Unknowns.md "at pinned sha" as v5.82 via the header line "Full version history: live from v5.82 at Logs/Unknowns_Changelog.md".

## This session's fresh check at the pin (run before the pass reports were opened)

1. Unknowns.md at `bbebe2bd` (32,793 bytes) carries the header sentence "This block now keeps only the current version", immediately followed by a block headed "**Version 5.81 -- 2026-11-11**". No "Version 5.82" string exists anywhere in the file.
2. Logs/Unknowns_Changelog.md at the pin is a 497-byte pointer page ("Live changelog home ... from v5.82 ... This home receives new entries only") containing **no v5.82 entry**.
3. Present-day cross-check (drift disclosure only, not pin evidence): Unknowns.md at main today is byte-identical in length (32,793) with the same Version 5.81 current block; the changelog at main is 498 bytes, still entryless. No v5.82 has ever landed.

## Verdict

The refutation's cited evidence does not establish a v5.82. The pinned text states 5.81 as the current version. This session's verdict on claim 5: **the Grok figure is supported at the pin** (Reading A), with Reading B (a v5.82 created at the MAINT-135 split but never written into the current-version block) recorded as the alternative; either way the 12-01 refutation's evidence is wrong, and any correction to the sweep notes or the rows' Verified/Refuted counts is a disposition reserved to Ksarith.

## Why this file exists (the comparison-relevant point)

- Pass B (2026-12-14_pass-b_intake-17-18.md, fresh context, no prior notes read): claim 5 **CONFIRMED**.
- Board-recorded Pass A outcome: full concurrence with the 12-01 sweep, zero divergence — which refuted claim 5.
- This session: independently sides with Pass B.

If the board's Pass A summary is accurate, the dual-pass check has done exactly its job: it caught a probable defect in the 12-01 sweep's refutation of claim 5 (and the same defect is embedded in both rows' 4/1 and 5/1 counts). If the board summary under-describes Pass A, the comparison pass should re-read the Pass A report directly. Either way, claim 5 is the one item the Organizer's comparison pass must resolve line-by-line before any row note is dated.
