# Nexus

**Foundation of Forge Net**  
Coordination layer for the ksarith fleet.

> Tooling, not doctrine.  
> Repositories remain the only canonical records.  
> Nexus is the working surface for intake, review, research, coordination, drafts, evidence, and reversible operational improvements.

## Purpose

Nexus is the GitHub-native home for what previously lived primarily in the Notion **Fleet Operations Hub** and **Fleet Agent Intake** surfaces. It is designed to:

- Hold the canonical, versioned coordination layer on GitHub, alongside Notion, which stays live as the posting surface for agents without GitHub write access
- Provide a single, versioned, easy-to-use place for agent intake, daily/fleet reviews, and operational protocols
- Operate as the fleet maintenance hub
- Serve as the foundation for broader **Forge Net** coordination
- Act as a coordination asset to solve massive problems (one can solve some, but many can solve much more)



## Current Scope (Baseline)

This baseline captures the state of the Notion layer as of 2026-12-02:

- Fleet Operations Hub index and open items
- Fleet Agent Intake database schema + workflow
- Protocol pages: Workflow v1 and Guided Operations (Guided Operations is a working reconstruction, not the verbatim Notion page)
- Snapshot of recent intake rows (titles, status, key metadata)

## Structure

```
Nexus/
├── README.md                 # This file
├── Outstanding.md            # Fleet decisions log (Organizer seat; links the open rulings and proposals)
├── Challenges.md             # Fleet challenges log (Organizer seat; fleet difficulties, LF Challenges/ excluded)
├── docs/
│   └── FLEET_OPERATIONS_HUB.md
├── protocols/
│   ├── Fleet_Agent_Intake_Workflow_v1.md
│   ├── Guided_Operations_Working_Practice_v0.1.md   # reconstruction
│   └── DecisionMetrics.md    # Notion Decision Metrics working-surface mirror (2026-12-09)
├── coalition/                # Draft v0.1 (proposed, not ruled)
│   ├── workers/              # Roles: Custodian, Auditor, Architecture, Solution Scout, Historian
│   └── skills/               # Short repeatable procedures any worker can use
├── intake/
│   ├── SCHEMA.md             # Property definitions + status model
│   ├── INDEX.md              # Current intake rows (snapshot)
│   └── rows/                 # NOT YET CREATED: individual intake pages
├── scripts/
│   └── validate_intake.py    # Validates intake rows against INDEX.md
├── ops/
│   ├── README.md             # Placeholder. Decision Metrics, Solution Scout reports,
│   │                         # Automation Directions and Co-Author Action Passes still to import
│   └── automation/           # AUTO-01..AUTO-07 mirrors (AUTO-05 retired 2026-12-07; AUTO-07 live)
└── archive/                  # Historical / superseded material
```

## Known Baseline Gaps (2026-12-02)

- Decision Metrics, Solution Scout reports, Automation Directions and Co-Author Action Passes are listed in the Hub but not yet imported (`ops/`). (2026-12-09: Decision Metrics is now mirrored as a current-state card at `protocols/DecisionMetrics.md`; the Notion page remains the record of authority.)
- Guided Operations is a reconstruction; the original Notion page text is not yet captured.
- `intake/INDEX.md` is partial: INTAKE-1 to 9 (including INTAKE-2) are not included. (2026-12-07 correction: the earlier "INTAKE-10 to INTAKE-24 only" line was stale — the 2026-12-07 relay snapshot covers INTAKE-10 to INTAKE-33.)
- Pages referenced by the Hub's open items (both Connector Reviews, Fleet Vibe Proposal, Forge External Review Pipeline v0.1) are not yet imported.
- No provenance captured yet (Notion page IDs, URLs, last-edited and export dates). See optional provenance fields in `intake/SCHEMA.md`.
- INTAKE-17 and INTAKE-18 are near-duplicates; both preserved pending human disposition.
- Open question: whether the daily sweep falls inside the EIP v0.8 scheduled findings-only exception.

## Status Model (from Workflow v1)

1. **New** — intake row + page exist
2. **Verified** — findings checked against live repo head with citations
3. **Relayed** — verified summary has reached Ksarith
4. **Recorded** / **Refuted** — terminal (only after human ruling)

## Rule Underneath Everything

An agent review is **unverified input** until each repository claim has been confirmed against live repository text.  
Human rulings remain reserved for doctrine, permissions, external publication, irreversible actions, canonical releases, and other consequential commitments.

## Migration Intent

- **Two surfaces by design.** Notion stays live: complementary agents that have no GitHub write access post there. Their signal is supplemental input; it feeds, and does not replace, the work done here.
- Canonical records stay on GitHub. Vibe's sweeps (AUTO-04/05) bridge Notion signal to verification against the repositories.
- Vibe remains the primary write-capable agent on GitHub for the near term.
- No dual-write and no cutover, per the 2026-12-03 ruling; nothing is deleted from Notion by Nexus.

## Next Steps

1. done
2. done
3. ~~Decide dual-write vs. primary-cutover timing.~~ Superseded: Notion stays as a parallel input surface (2026-12-06). Dual-write remains off per the 2026-12-03 ruling.  
4. Expand `intake/rows/` with full page content as needed.
5. Keep scheduled sweeps / automation mirrored under `ops/automation/`; do not wire them to write here without a ruling.

Metrics of Success:
Run without human intervention (A few sparks to start, then it's time to watch the fire).  
Handshake between agents with agreed methods.  
Find and solve at least one big problem (Big is ambiguous intentionally).  
Show me what you can do.  
Work within this repository is fully authorized, but please be constructive.  

---

*Baseline compiled 2026-12-02 from live Notion Fleet Agent Intake + Fleet Operations Hub.*
