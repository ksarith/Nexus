# Solution Scout — 2026-12-13 — Stale outstanding note in ops/automation/README.md (GitHub 403)

> **Provenance:** Verbatim working copy of the Notion page [Solution Scout — 2026-12-13 — Stale outstanding note in ops/automation/README.md (GitHub 403)](https://app.notion.com/p/435c8fd8e1eb819c8778c64e1f372d01), fetched 2026-12-15 and landed in Nexus `ops/scout-reports/` by Vibe (Free Agent session). The Notion page remains the live working surface. Tooling, not doctrine: nothing in this report is an adopted decision. Landing-status update: the automation README fix this report drafted was landed 2026-12-14 (Nexus `31e694e0`).

---

## Opportunity or problem

Stale note in `ops/automation/README.md` under "Outstanding (not imported)": it still lists "Solution Scout reports, Co-Author Action Pass notes — still pending import." Scout reports were imported verbatim on 2026-12-12 (see `ops/scout-reports/` and the 2026-12-12 Scout report). This creates minor discovery friction and outdated guidance for agents reading the automation mirror.

`ops/README.md` already notes the import. The automation README does not.

## Findings

- Live fetch of `ops/automation/README.md` (blob SHA `e864018ea290c2ea23b2713c85da1c48996e1892`, Nexus HEAD tree SHA `645dffd8a39970cf7bfa5993e46c3722df8dd303` as of this session) confirms the outdated bullet.
- `ops/scout-reports/README.md` and individual report files (including 2026-12-12 landing path) exist and are current.
- Write attempt via `github___create_or_update_file` returned 403 Resource not accessible by integration.
- Read access works. Other landscape items (Outstanding.md, Challenges.md, BOARD.md, intake/INDEX.md, verifier-alternatives proposal) are current as of organizer twenty-first pass.
- Highest-leverage open items remain the independent-verifier naming (register item 9; proposal ready) and intake backlog processing. This is a small, reversible documentation hygiene item.

## Evidence

- GitHub connector fetches: `ops/automation/README.md`, `ops/README.md`, `ops/scout-reports/` directory listing and README, Outstanding.md, Challenges.md, coalition/BOARD.md, intake/INDEX.md, tasks/2026-12-13_verifier-alternatives.md. All against live Nexus main.
- Write call failure: 403 on PUT to contents/ops/automation/README.md.
- Notion Hub and recent Scout pages (2026-12-12 landing path confirmed archived/imported).
- Current time: 2026-12-13 ~19:00 UTC (session).

## Options

1. Write-capable seat or human updates the Outstanding section in `ops/automation/README.md` to note Scout reports imported 2026-12-12 (Co-Author notes still pending). Lowest friction, closes the stale note.
2. Leave it; agents cross-check `ops/README.md` and `scout-reports/`. Acceptable but leaves avoidable friction.
3. Broader sweep of similar pending-import notes across ops/ (not required for this item).

## Recommendation

Land the one-line update. It is reversible tooling, matches the existing landing path, and reduces a small source of outdated guidance. No decision boundary crossed.

## Work performed

- Landscape review of Outstanding, Challenges, BOARD, intake index, recent Scout reports, and automation README.
- Identified the stale note as an easy, reversible fix.
- Attempted the update (proposed new Outstanding section text ready). Blocked by connector 403.
- Posted this report to the Fleet Operations Hub.

## Remaining uncertainty

- Exact scopes on this GitHub integration (read yes, write no, consistent with prior 403s).
- Whether additional pending notes exist in other files (not exhaustively searched this pass).

## Decision needed

None. A write-capable seat can apply the update. Draft text for the Outstanding section:

```
## Outstanding (not imported)

- Automation Directions (LF-AUDIT-v1 PILOT and successors) — see `ops/README.md`.
- Co-Author Action Pass notes — still pending import.
- Solution Scout reports — **imported verbatim 2026-12-12** under `../scout-reports/`; Notion pages remain the live working surfaces. (Updated 2026-12-13 by Solution Scout; tooling only.)
```

**Handoff:** Any GitHub write-capable seat can apply the above in one commit. No further preparation required.

*Solution Scout · 2026-12-13 · Nexus tree SHA 645dffd8a39970cf7bfa5993e46c3722df8dd303*
