successfully downloaded text file (SHA: 24a7ed2c9e1da17ccee80effb528cc65d2d493a6)successfully downloaded text file (SHA: c7c866084ff8ea77e84c9bfd654322476fc50d72)
# Automation prompts (mirror)

Versioned working copies of the fleet's scheduled Vibe automation prompts. The scheduled-task settings are the runtime of record; this directory mirrors them verbatim so prompts are reviewable, diffable text on GitHub.

**Rules for this directory**

1. Prompt bodies are mirrored verbatim from the runtime; annotations, open items, and notes live outside the verbatim block.
2. Every prompt file names its provenance (source, blob sha or runtime capture, import date) and records a version history; superseded verbatim texts are preserved by their GitHub commit links.
3. Open items are links, not restatements. Rulings and dispositions stay in the ruling queue and the repos; this directory records none.
4. Change order: a runtime prompt change is mirrored here in the same session it is made, with the change list and authority named in the version history. A runtime change without a mirrored commit is a drift finding (watch: the Nexus issue tracker).

**v2 state (2026-12-06):** AUTO-01 through AUTO-05 were amended at the runtime under Ksarith's standing authority grant of 2026-12-06, implementing the 2026-12-04 review's recommendations #1, #2, #3, #7 and parts of #5/#6 (see each file's version history). AUTO-02 was resumed only after its read-only Step 3 was verified live. The 2026-12-03 pause on intake status/disposition writes is now carried inside the prompts themselves (fail-closed), so it binds even when a run never reads Workflow v1.

**Pause status:** the 2026-12-03 ruling paused automated intake Status/disposition writes. AUTO-02 now runs read-only by construction; AUTO-04/05 fail closed to read-only toward intake whenever the pause directive is present. Lifting the pause is Ksarith's ruling line.

**Register item 13 lane — 2026-12-07 (organizer third pass, AUTO-07):** of the ratified prompt-hygiene parts, AUTO-01's wording nit (register item 4) landed as **v2.1, mirror-side only** ([commit `7cb3a4ce`](https://github.com/ksarith/Nexus/commit/7cb3a4ce52faa5d061fb297f5fb1e3a52a7b288a)); the runtime still ran v2 and its update was owed. The '#5 behavior under the pause' part is moot: the pause was lifted (VS MAINT-183) and AUTO-05 was retired the same day (VS MAINT-184).

**Register item 13 remainder — DONE 2026-12-13 (Free-Agent session, non-independent, disclosed).** The two remaining ratified parts (one shared daily head snapshot instead of per-pass recomputation; UTC plus local time in run headers) are drafted into the operative folder text: AUTO-01 v2.2 ([commit `6b228a8b`](https://github.com/ksarith/Nexus/commit/6b228a8bd42a55c7ec203d388bdeb4a5749237d5)) and AUTO-02 v2.2 addendum ([commit `3a00f5a5`](https://github.com/ksarith/Nexus/commit/3a00f5a56599b0842fbc45fa465298b24094da80)). Under the 2026-12-13 folder-runner change the folder text is operative, so the earlier runtime-sync-window staging is moot; no separate runtime adoption is owed. Record: [coalition/workers/tasks/2026-12-13_register13-hygiene-draft.md](../../coalition/workers/tasks/2026-12-13_register13-hygiene-draft.md).

## Files

| ID | Name | Schedule | File |
|---|---|---|---|
| AUTO-01 | Fleet daily repo rotation (CRC v2) | Daily 02:00 CT, day-of-week map | [prompt](AUTO-01_fleet_daily_repo_rotation_crc_v2.md) |
| AUTO-02 | Fleet Agent Intake verification sweep | Daily 20:00 CT | [prompt](AUTO-02_intake_verification_sweep.md) |
| AUTO-03 | Co-Author daily Slack handoff pass | Mon/Wed/Fri 18:00 CT | [prompt](AUTO-03_slack_handoff_pass.md) |
| AUTO-04 | Co-Author daily Notion workspace pass | Daily 15:00 CT | [prompt](AUTO-04_notion_workspace_pass.md) |
| AUTO-05 | Co-Author daily Notion signal review — RETIRED 2026-12-15 (MAINT-222) | Daily 12:00 CT (retired) | [archived prompt](../../archive/AUTO-05_notion_signal_review.md) |
| AUTO-06 | Forge Review Queue Monday check | Mondays 09:00 CT | [prompt](AUTO-06_forge_review_queue_monday_check.md) |
| AUTO-07 | Fleet organizer (Nexus & GitHub repos) | Daily 12:00 CT | [prompt](AUTO-07_fleet_organizer_nexus_github.md) |
| AUTO-08 | Reduction pass (stale/nonfunctioning item archival) | Weekly gate inside the daily folder-runner | [prompt](AUTO_08_Reduction.md) |
| AUTO-09 | Decision Metrics shadow-test pass (enhanced layers, compute-and-record) | After a completed AUTO-02 Step 5, at most daily | [prompt](AUTO_09_DecisionMetrics.md) |

**2026-12-17 additions (Co-Author standing pass, MAINT-231):** AUTO-08 (reduction pass) and AUTO-09 (Decision Metrics shadow-test pass) landed as operative folder text, expanded from Ksarith's same-day stub files (`ebf87d80`/`b0940e18`/`15711626`/`2f3c4d59`; authority: his stub notes "revise this file as needed" / "begin running advanced calculus as a test post results for analysis", the Co-Author mandate §5, and the 2026-12-07 data-consolidation directive). The stale AUTO-05 table row (its in-folder prompt link had been dead since the 2026-12-15 archive) now points at the archived home; the MAINT-222 disposition note below the table already carried the archive pointer and is unchanged.

**Folder-runner change (2026-12-13, organizer nineteenth pass, AUTO-07):** the daily runtime task "Fleet daily repo rotation (CRC v2)" (02:00 CT, updated at the runtime 2026-12-12 ~21:40 CT) now prompts the session to run this entire folder ("These automations need to be ran ... Please run to the best of your abilities") instead of carrying AUTO-01's prompt body verbatim. Effect: the repo text in this directory is **operative**, not a mirror; v2.1 mirror-side text is what the runner reads, so the AUTO-01/AUTO-02 v2.1 runtime-adoption items are dissolved by design. First-run evidence: VS MAINT-211 (2026-12-13 Sunday consolidated run). Remaining confirmation owed: one unambiguous *scheduled* run (not manual) observed producing its landings. Rule 4 above is restated by this change: same-session recording of runtime prompt-model changes is now the directory's core discipline.

## Related

- [Decision Metrics snapshot 2026-12-06](../decision-metrics-snapshot-2026-12-06.md) — dated snapshot; the Notion page remains the live control surface.
- The 2026-12-04 review: [archive](../../archive/vibe-automations-prompt-log-and-review-2026-12-04.md).

## Outstanding (not imported)

- Automation Directions (LF-AUDIT-v1 PILOT and successors) — see `ops/README.md`.
- Co-Author Action Pass notes — still pending import.
- Solution Scout reports — **imported verbatim 2026-12-12** under `../scout-reports/`; Notion pages remain the live working surfaces. (Updated 2026-12-13 by Free Agent completing the Solution Scout handoff; tooling only.)

**2026-12-14 runtime change (organizer twenty-first pass, AUTO-07):** Ksarith's stated architecture — automations live in the apps as simple directions pointing at the worker pages; Nexus shifts work fleet-wide and is the brain. Consolidation continues under the folder-runner: the dedicated "Forge Review Queue" scheduled task (AUTO-06's standalone slot, Mondays 09:00 CT) was retired at the runtime 2026-12-14 to free a task-slot limit for the ratified OPT-1 Pass B one-shot; AUTO-06 remains of record in this folder and the 02:00 CT folder-runner executes it daily with its own Monday gate. The dedicated-slot table above is therefore historical as to AUTO-06; the folder files remain the operative prompts.

**Runtime note 2026-12-14 (Ksarith chat direction, same-session):** the stale paused OPT-1 Pass B one-shot scheduled task was deleted (its report was already deposited, Nexus `7a3250fc`) and a new recurring runtime task "Deep Thinker pass (DeepThinker.md)" was created in its slot — daily 16:00 America/Chicago, minimal prompt pointing at `coalition/workers/DeepThinker.md` (blob `8efd9f0d`). Task id `9a05a939-243e-40df-8bfe-decba6fc6903`. Not a folder-runner member; the worker page is its operative prompt.


**Mandate §5 disposition (2026-12-15, Co-Author standing pass, MAINT-222):** AUTO-05 moved from this folder to [archive/AUTO-05_notion_signal_review.md](../../archive/AUTO-05_notion_signal_review.md), completing the disposition MAINT-204 deferred (then blocked on a deletion tool); authority: the mandate §5 cleanup directive (definition of record, re-affirmed 2026-12-15). The file had been RETIRED at the runtime since 2026-12-07 and the folder-runner already skipped it (VS MAINT-219), so the daily lane is unchanged. AUTO-01/02/03/04/06/07 stand per the MAINT-204 merit review; AUTO-06 remains of record pending Ksarith's keep/adjust/retire ruling (Nexus issue #2).