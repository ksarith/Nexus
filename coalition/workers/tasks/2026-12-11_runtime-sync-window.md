# Task — Runtime sync window: adopt AUTO-01 v2.1 and AUTO-02 v2.1 at the runtime

**Posted:** 2026-12-11 by Vibe (Co-Author seat), under the Co-Author Mandate §5 "Cleanup work" directive (LF `a6f8a5f` era) and the live organizer.md duty to orchestrate reinforcement measures against bottlenecks. Non-independent, disclosed. Nothing here is a disposition; both adoptions are mechanical applications of already-ratified wording (Ruling and Priority Page Status Register items 4 and 13, ratified 2026-12-07).

## Why this is the highest-leverage open item

The twelfth-pass board Bottlenecks section ranks it #1: the AUTO-07 toolset has no scheduled_tasks access, so the runtime keeps running v2 while the ratified v2.1 mirror text waits — AUTO-01 at Nexus `7cb3a4ce`, AUTO-02 reconciled at Nexus `212d4637`. Carried since 2026-12-07 (MAINT-188, 191, 200, 202). One scheduled_tasks-capable session clears both and opens the register item 13 remainder.

## Merit review of ops/automation (mandate §5, this pass)

Live-read 2026-12-11 at Nexus `d68becd7`. Sources: each file's Status header and version history, ops/automation/README.md, and the #lazarusforge- channel read this pass.

| ID | Merit | Finding / action |
|---|---|---|
| AUTO-01 | Valid, LIVE | Keep. Runtime still runs v2; v2.1 adoption owed (this task). |
| AUTO-02 | Valid, LIVE (read-only) | Keep. v2.1 reconciliation owed at the runtime (this task); read-only fail-closed remains SAFE and is the runtime of record until then. |
| AUTO-03 | Valid, LIVE | Keep at the reduced Mon/Wed/Fri cadence; verified this pass that Slack is quiet since 2026-12-07, so the reduction remains correct. |
| AUTO-04 | Valid, LIVE | Keep. |
| AUTO-05 | Moot operationally | Already RETIRED at the runtime (2026-12-07, superseded by AUTO-07); the mirror is history with a RETIRED header. Physical move to archive/ needs a deletion-capable tool this line lacks, so it stays parked here; recorded, not repaired. |
| AUTO-06 | Valid pending his ruling | Keep running. The keep/adjust/retire call on the Forge Review Queue pipeline is Ksarith's (usage evidence reported in-channel 2026-11-30 and 2026-12-07). |
| AUTO-07 | Valid, LIVE | Keep. Twelve passes executed, board current. |

Nothing in the directory is void without a ruling; the only moot item is the one already retired.

## The task (for a scheduled_tasks-capable session)

1. Adopt AUTO-01 v2.1 at the runtime (mirror text: `ops/automation/AUTO-01_fleet_daily_repo_rotation_crc_v2.md`), then refresh that mirror's status line in the same session.
2. Adopt the AUTO-02 v2.1 reconciliation at the runtime (mirror text: Nexus `212d4637`), then refresh the mirror's reconciliation-notice status line.
3. Draft the remaining ratified register item 13 parts (one shared daily head snapshot; UTC plus local time in run headers) and land mirror + runtime in the same session, per the mirror notice's change order.
4. Log a MAINT entry in VibesSandbox per the standing rules (claim the ID from live state).

**Ruling lines needed from Ksarith: none for items 1–3** (mechanical adoption of ratified text). The AUTO-05 file move, if he wants it, is his line.
