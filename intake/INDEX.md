# Fleet Agent Intake — Index (Snapshot 2026-12-03)

Snapshot of rows present in the live Notion Fleet Agent Intake database as of the baseline compilation.  
Full page bodies are not yet expanded into `rows/`; this is the metadata index for orientation and migration planning.

**Snapshot metadata**

- Exported on: 2026-12-02; rows 21–24 refreshed from Notion on 2026-12-03 (21 and 22 changed New → Verified; 23 and 24 added)
- Completeness: **Partial**. Contains INTAKE-10 to INTAKE-24 only; INTAKE-1 to 9 are not included.
- Provenance: Notion page IDs, URLs and last-edited dates were not captured in this snapshot.

| Intake ID | Title | Date | Source | Repository | Status | Verified | Refuted | Ruling Owed | Head SHA (pinned) |
|-----------|-------|------|--------|------------|--------|----------|---------|-------------|-------------------|
| 24 | LazarusForge Integrity Audit — 2026-12-03 | 2026-12-03 | Grok | LazarusForge | New | — | — | No | bbebe2bd4d5a0524fda42dba16f25d44f3460250 |
| 23 | Fleet Daily Review — 2026-12-03 | 2026-12-03 | Grok | Fleet-wide | New | — | — | No | 7c0fd8782daf31fb4e2251f5f8ee634c7242362a |
| 22 | LazarusForge Integrity Audit — 2026-12-02 | 2026-12-02 | Grok | LazarusForge | Verified | 6 | 0 | Yes | bbebe2bd4d5a0524fda42dba16f25d44f3460250 |
| 21 | Fleet Daily Review — 2026-12-02 | 2026-12-02 | Grok | Fleet-wide | Verified | 13 | 0 | Yes | 7d85421ff1bd56c39cd4cfa2262f866f76c177e9 |
| 20 | LazarusForge Integrity Audit — 2026-12-01 | 2026-12-01 | Grok | LazarusForge | Verified | 8 | 0 | Yes | bbebe2bd4d5a0524fda42dba16f25d44f3460250 |
| 19 | Fleet Daily Review — 2026-12-01 | 2026-12-01 | Grok | Fleet-wide | Verified | 14 | 0 | Yes | 45b4cba529b8b81c0cd47b99411c50d8546af57d |
| 18 | LazarusForge Integrity Audit — 2026-11-30 | 2026-11-30 | Grok | LazarusForge | Verified | 5 | 1 | Yes | bbebe2bd4d5a0524fda42dba16f25d44f3460250 |
| 17 | LazarusForge Integrity Audit — 2026-11-30 | 2026-11-30 | Grok | LazarusForge | Verified | 4 | 1 | Yes | bbebe2bd4d5a0524fda42dba16f25d44f3460250 |
| 16 | Section 0 Permissions Investigation — Initial Inventory — 2026-11-30 | 2026-11-30 | ChatGPT | Fleet-wide | New | 0 | 0 | No | (blank) |
| 15 | Fleet Daily Review — 2026-11-30 | 2026-11-30 | Grok | Fleet-wide | Verified | 10 | 0 | Yes | 2d30b2363f6eac187a09eeb5cc6d19ee2d12a80d |
| 14 | Blocked: directions unavailable | 2026-11-29 | Grok | Fleet-wide | New | — | — | Yes | (blank) |
| 13 | Directions Proposal — Notion-Hosted Automation Directions (Outline Draft 3) | 2026-11-29 | Claude | Fleet-wide | Verified | 4 | 0 | Yes | (blank by design) |
| 12 | LazarusForge Integrity Audit — 2026-11-29 | 2026-11-29 | Grok | LazarusForge | Verified | 10 | 0 | Yes | bbebe2bd4d5a0524fda42dba16f25d44f3460250 |
| 11 | Fleet Daily Review — 2026-11-29 | 2026-11-29 | Grok | Fleet-wide | Verified | 10 | 0 | Yes | bbebe2bd4d5a0524fda42dba16f25d44f3460250 |
| 10 | Fleet Daily Review — 2026-11-28 | 2026-11-28 | Grok | Fleet-wide | Verified | (see notes) | 3 | — | (unstated) |

*Note: The query returned additional earlier rows that were truncated in the tool response. The full historical set remains in Notion; this index prioritizes the most recent and actively referenced rows for the baseline.*

## Notes on near-duplicates

- INTAKE-17 and INTAKE-18 are near-duplicates of the same 2026-11-30 LazarusForge Integrity Audit (identical title + pinned SHA). Both carry verified findings and Ruling Owed = Yes. Disposition is reserved for Ksarith.

## How to expand

When ready, individual intake pages can be exported into `intake/rows/INTAKE-NN-slug.md` with front-matter matching the schema above and the full review body underneath.
