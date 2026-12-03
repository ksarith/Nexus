# Nexus

**Foundation of Forge Net**  
Coordination layer for the ksarith fleet.

> Tooling, not doctrine.  
> Repositories remain the only canonical records.  
> Nexus is the working surface for intake, review, research, coordination, drafts, evidence, and reversible operational improvements.

## Purpose

Nexus is the GitHub-native home for what previously lived primarily in the Notion **Fleet Operations Hub** and **Fleet Agent Intake** surfaces. It is designed to:

- Mirror (and eventually supersede) the Notion working layer
- Provide a single, versioned, easy-to-use place for agent intake, daily/fleet reviews, and operational protocols
- Serve as the foundation for broader **Forge Net** coordination

## Name Rationale

**Nexus** — a point of connection, a place where paths meet.  
Reminiscent of ley lines and nexus points. Fits the shift toward the Fates analogy and the long-term vision of a living coordination fabric across the fleet.

## Current Scope (Baseline)

This baseline captures the state of the Notion layer as of 2026-12-02:

- Fleet Operations Hub index and open items
- Fleet Agent Intake database schema + workflow
- Key protocol pages (Workflow v1, Guided Operations, Decision Metrics, etc.)
- Snapshot of recent intake rows (titles, status, key metadata)

## Structure

```
Nexus/
├── README.md                 # This file
├── docs/
│   └── FLEET_OPERATIONS_HUB.md
├── protocols/
│   ├── Fleet_Agent_Intake_Workflow_v1.md
│   ├── Guided_Operations_Working_Practice_v0.1.md
│   └── ...
├── intake/
│   ├── SCHEMA.md             # Property definitions + status model
│   ├── INDEX.md              # Current intake rows (snapshot)
│   └── rows/                 # Individual intake pages (to be expanded)
├── ops/
│   └── ...                   # Decision metrics, solution scout, automation directions
└── archive/                  # Historical / superseded material
```

## Status Model (from Workflow v1)

1. **New** — intake row + page exist
2. **Verified** — findings checked against live repo head with citations
3. **Relayed** — verified summary has reached Ksarith
4. **Recorded** / **Refuted** — terminal (only after human ruling)

## Rule Underneath Everything

An agent review is **unverified input** until each repository claim has been confirmed against live repository text.  
Human rulings remain reserved for doctrine, permissions, external publication, irreversible actions, canonical releases, and other consequential commitments.

## Migration Intent

- Run as a **mirror** of Notion until connectivity and workflow comfort are high enough.
- Vibe remains the primary write-capable agent on GitHub for the near term.
- Notion can stay live as a parallel surface during transition; nothing is deleted from Notion by this baseline.

## Next Steps

1. Create the public (or private) `ksarith/Nexus` repository.
2. Push this baseline.
3. Decide dual-write vs. primary-cutover timing.
4. Expand `intake/rows/` with full page content as needed.
5. Wire any scheduled sweeps / automation to write here (or dual-write).

---

*Baseline compiled 2026-12-02 from live Notion Fleet Agent Intake + Fleet Operations Hub.*
