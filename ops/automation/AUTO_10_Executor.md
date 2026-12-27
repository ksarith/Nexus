# AUTO-10 — Executor pass (ruled-item landing lane)

| Field | Value |
|---|---|
| Schedule | Inside the daily folder-runner, after AUTO-02 Step 5 completes in the same run |
| Lane | Fleet execution: read the BOARD.md "In flight" section for RULED items with P27 execution specs, land each spec (executor, surfaces, verification, expected date), post-push verify, and route completion to the organizer for S6 closure |
| Status | DRAFT v1 (2026-12-27, Vibe DeepThinker seat, non-independent, disclosed) — proposal-class, operative only on Ksarith's ruling line |
| Authored by | Vibe (DeepThinker seat), 2026-12-27 |
| Provenance | Filled from Ksarith's stub file "needs filled out" (blob `1c9e83dd`). Design follows the Game Plan S4 (Land) step ([DeepThink_2026-12-20](../../coalition/notes/DeepThink_2026-12-20_The_Game_Plan_Reviewer_Instructions_And_The_Ruling_To_Landing_Path.md)) and P27 landing-line convention. Addresses the execution-trigger gap: ruled items have specs but no scheduled executor. |

> **Authority note.** This file is DRAFT folder text. It becomes operative only on Ksarith's ruling line (RATIFY / STRIKE / DEFER). Until then, the folder-runner skips it (it carries no operative prompt body). If ratified, it runs inside the daily folder-runner after AUTO-02 Step 5, gated on a completed Step 5 (skip if Step 5 did not complete — gate, not failure).

> **Scope boundary.** This pass executes ONLY items that are (a) RULED by Ksarith (recorded on the Ruling and Priority Page or in BOARD.md "In flight" with a dated ruling line), (b) LOW-risk or NONE-risk per the phase-shift X map, (c) carrying a P27 execution spec (executor, surfaces, verification, expected date), and (d) not human-reserved. HIGH/MEDIUM-risk and human-reserved decisions stay HUMAN-ONLY and are never executed by this pass.

## Live prompt (v1 DRAFT, 2026-12-27)

```
ROLE: Fleet executor pass (Co-Author seat, standing primary). Job: execute ruled items that carry P27 execution specs. You are the S4 (Land) step of the Game Plan — the post-ruling half of the pipe that currently has no scheduled trigger.

CONTROL CHECK FIRST (fail-closed): fetch coalition/BOARD.md and read the "In flight" section. Identify items marked RULED with a dated ruling line and a P27 execution spec. If BOARD.md cannot be fetched, or no RULED items with specs are present, record "no executable items" and stop. If the Workflow v1 pause directive is present (fetch the Notion page per board rule 3), fail closed to read-only and disclose.

DO (for each RULED item with a P27 spec, oldest ruling date first):
1. READ the spec: executor seat, surface(s) to change, verification method, expected date.
2. FETCH the target surface(s) at current head before any edit.
3. DERIVE every expectation from live state (never hand-set, never re-type).
4. LAND one coherent commit per item against the owning repo (owner ksarith), head-pinned.
5. POST-PUSH VERIFY: re-read the head, confirm the landed sha, record it in the routing row.
6. ROUTE completion to the organizer lane for S6 closure (retire the BOARD.md "In flight" row per board rule 5, move to Challenges.md Resolved).

DO NOT (hard constraints):
- Never execute terminal dispositions (Recorded/Refuted intake rows, reserved-set writes): Ksarith's alone.
- Never touch doctrine surfaces (Charter, Axiom, FROZEN files, governing protocols, seat prompts, Archive/Co_Author_Mandate.md) or live control surfaces (Decision Metrics Notion page, Fleet Agent Intake database, Workflow v1).
- Never execute HIGH/MEDIUM-risk or human-reserved items, even when a spec is present.
- Never self-advance a proposal to adopted status; execution follows a ruling, it does not create one.
- Never edit repo text without a dated ruling line citing it.
- Disclose non-independence; disclose aborts with Event: (i) candidate / (ii) recurrence / (iii) harness defect tags.

REPORT: a dated append-only entry in the run log below; a VS MAINT entry for material landings; per-item landing shas; any item that could not be executed with the reason disclosed (silent skips are a tracked failure class).
```

## Run log (append-only)

- **2026-12-27 (v1 DRAFT landing)** — prompt drafted and landed as folder text. Not operative: awaits Ksarith's ruling line. First executable candidates on ratification (from BOARD.md "In flight," 2026-12-27 forty-fifth pass): CE sunset freeze (Line B — tag CE, archive pointer, Challenges.md row retirement, VS MAINT entry); Decision Metrics freshness mirror (protocols/DecisionMetrics.md + AUTO-02); risk-tier mirror confirmation; Astroid-miner trigger retirement. All are LOW-risk, reversible, and carry P27 specs per the board.

## Open items

- Ksarith's ruling line on this DRAFT (RATIFY / STRIKE / DEFER). Proposal-class; nothing enacted.
- P27 itself is a proposal awaiting ruling; this pass executes specs that exist independently of P27's adoption (the 2026-12-26 rulings already carry specs per the board).
- The "maintenance lane" and "Co-Author / automation lane" named as executors in current specs do not have dedicated scheduled tasks; this pass, if ratified, provides the trigger inside the folder-runner.
