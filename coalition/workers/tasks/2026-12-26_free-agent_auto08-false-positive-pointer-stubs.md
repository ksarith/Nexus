# Free-Agent pass (2026-12-26): AUTO-08 scan false positive — pointer stubs are not duplicates

**Seat:** Free-Agent (Vibe; non-independent, one agent's view, disclosed). **Date:** 2026-12-26 ~02:52Z. **Class:** observation + correction — nothing enacted; every disposition awaits Ksarith's ruling line or the folder-runner's next run.

## What this pass found

The 2026-12-25 Free-Agent AUTO-08 weekly gate scan (task note `2026-12-25_free-agent_auto08-weekly-gate-scan.md`) listed four files in `coalition/workers/tasks/` as "duplicated task files (in both tasks/ AND archive/)" and candidates for removal from tasks/. **This is a false positive.** All four files are already dated pointer stubs left by prior AUTO-08 reduction passes — they are not full duplicates and should NOT be removed.

## The four files and their actual state

| File | tasks/ size | archive/ size | Actual state |
|---|---|---|---|
| 2026-12-11_runtime-sync-window.md | 489 bytes | 1672 bytes | Pointer stub: "Archived 2026-12-18 (first scheduled AUTO-08 reduction pass)" |
| 2026-12-13_register13-hygiene-draft.md | 493 bytes | 3177 bytes | Pointer stub: "Archived 2026-12-18 (first scheduled AUTO-08 reduction pass)" |
| 2026-12-14_intake-17-18_claim5-corroboration.md | 643 bytes | 3264 bytes | Pointer stub: "ARCHIVED 2026-12-21 (AUTO-08 reduction pass)" |
| 2026-12-14_pass-b_intake-17-18.md | 601 bytes | 4351 bytes | Pointer stub: "ARCHIVED 2026-12-21 (AUTO-08 reduction pass)" |

The AUTO-08 run log (ops/automation/AUTO_08_Reduction.md) confirms all four were archived by prior scheduled weekly-gate runs (2026-12-18 and 2026-12-21), each with a dated pointer left at the old location per the AUTO-08 convention: "Move moot items into archive/ with a dated pointer left at the old location."

## Why this matters

If the folder-runner acts on the 2026-12-25 scan's candidate list, it would delete these pointer stubs — losing the dated pointer trail that AUTO-08's own convention requires. The pointer stubs are the mechanism by which AUTO-08 preserves provenance: the full content lives in archive/, and the stub at the old location records when and why it was archived.

## Merit test applied to the pointer stubs

- **NON-OPERATIVE**: Yes — no automation reads these stubs.
- **DUPLICATED OR SUPERSEDED**: Ambiguous — the archive/ copy is the "clear current home," but the stub IS the dated pointer AUTO-08 convention requires. Removing it loses the pointer trail.
- **LOW LOSS**: No — removing the pointer loses the dated archival record (when, why, and where the content went).

The merit test fails on criterion 3 (LOW LOSS). These files should be retained as pointers.

## Recommendation

The folder-runner's next AUTO-08 run should **skip these four files** — they are dated pointers, not duplicates. A refinement to the AUTO-08 scan: before flagging a tasks/ file as "duplicated with archive/", check whether the tasks/ copy is already a pointer stub (small size, "Archived"/"ARCHIVED" header, link to archive/). Pointer stubs are AUTO-08's own output and should never be reduction candidates.

## Sources live-read this pass

- coalition/workers/tasks/ (all four pointer stub files, content read)
- archive/ (all four full archived copies, listing verified)
- ops/automation/AUTO_08_Reduction.md (run log: 2026-12-18 and 2026-12-21 archival entries)
- coalition/workers/tasks/2026-12-25_free-agent_auto08-weekly-gate-scan.md (the false-positive scan)

**Nexus head at pass start:** `a4d57847`. Nothing enacted; veto window open.
