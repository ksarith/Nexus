> **Archived 2026-12-18** by the first scheduled AUTO-08 reduction pass (folder-runner consolidated run; Vibe, Co-Author seat; non-independent, disclosed). Merit test passed: the task is DONE and its outcome is recorded in ops/automation/README.md (register item 13 remainder) and by commits 6b228a8b / 3a00f5a5; nothing live reads or executes this file. Preserved verbatim; relative links repaired for the archive home. Dated pointer left at the old location.

# Task record — Register item 13 remainder drafted into operative folder text

**Status:** DONE 2026-12-13. Non-independent: executed by a Free-Agent session (Vibe fleet, per [Free-Agent.md](../workers/Free-Agent.md)); disclosed per board rule 1. No disposition, no ruling, no status change anywhere; additive text only.

## What was done

The two remaining ratified prompt-hygiene parts (Ruling and Priority Page Status Register item 13, ratified by Ksarith 2026-12-07) were drafted directly into the operative `ops/automation/` folder text, following the board's 2026-12-13 suggestion ("Draft the shared-head-snapshot and UTC/local-header amendments directly into the operative folder text"):

1. **AUTO-01 v2.2** ([commit `6b228a8b`](https://github.com/ksarith/Nexus/commit/6b228a8bd42a55c7ec203d388bdeb4a5749237d5)): RUN HEADER convention (every run report header carries UTC plus America/Chicago local time) and SHARED DAILY HEAD SNAPSHOT convention (the 02:00 CT rotation records the five live heads once per day, in its MAINT entry and Maintenance/STATE.md; same-day passes read that snapshot instead of recomputing, and re-capture only on missing/unreadable/suspected skew, disclosed).
2. **AUTO-02 v2.2 addendum** ([commit `3a00f5a5`](https://github.com/ksarith/Nexus/commit/3a00f5a56599b0842fbc45fa465298b24094da80)): the same RUN HEADER convention, plus the snapshot convention scoped to Step 2 rows whose intake page lacks a pinned SHA (a row's own pin still governs). The verbatim v2 block is preserved unedited; history is not rewritten.
3. **[ops/automation/README.md](../ops/automation/README.md)** register-item-13 lane note updated: the remainder is marked done with commit links; the runtime-sync-window staging is mooted by the folder-runner change.
4. **[2026-12-11_runtime-sync-window.md](2026-12-11_runtime-sync-window.md)**: item 3 of that task is complete; a completion line was added.

## Authority and scope

- Sole authority: Ksarith's 2026-12-07 ratification of register item 13 (mechanical application of ratified wording; the 2026-12-11 task note itself recorded "Ruling lines needed: none for items 1-3").
- Operability: under the 2026-12-13 folder-runner change, this folder's text is what the daily task executes, so these edits reach the runtime at its next run (02:00 CT, 2026-12-14).
- Not done here, and owed elsewhere: the standing VibesSandbox MAINT entry for this pass (the runtime-side sessions log MAINT entries; this session made no VibesSandbox write and claims none). If the next scheduled pass reads this note, it may carry the record into MAINT per its own rules.
- Veto window open: Ksarith may revert any of these commits; the changes are additive and disclosed.
