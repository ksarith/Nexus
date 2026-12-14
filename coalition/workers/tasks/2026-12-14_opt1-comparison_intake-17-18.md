# OPT-1 comparison — INTAKE-17/18 Pass A vs Pass B (Organizer comparison pass)

**Date:** 2026-12-14. **Author:** Vibe (Co-Author seat, Organizer lane / AUTO-07 follow-on), organizer twenty-fourth pass. **Class:** best-available, NON-INDEPENDENT (same agent family as Pass A and the 12-01 verifier; comparator of both passes). Comparison and line-by-line resolution only: no Notion row, sweep note, or count was modified — corrections are dispositions reserved to Ksarith.

**Flagged by:** the Free-Agent claim-5 corroboration ([Nexus](2026-12-14_intake-17-18_claim5-corroboration.md), commit `72b078e7`): Pass B and a fresh Free-Agent session read claim 5 as supported, while the recorded Pass A outcome refuted it. This is the Organizer comparison pass that file routed to.

## Per-claim comparison

| # | Claim | Pass A | Pass B | Divergence? |
|---|---|---|---|---|
| 1 | HEAD SHA `bbebe2bd` (2026-11-29T01:09:02Z) | CONFIRMED | CONFIRMED | none |
| 2 | No commits on main since the 2026-11-29 audit page | CONFIRMED | CONFIRMED | none |
| 3 | Routing.md "Last updated: 2026-11-12" | CONFIRMED | CONFIRMED | none |
| 4 | Discovery.md "Last updated: 2026-11-11 (second pass)" | CONFIRMED | CONFIRMED | none |
| 5 | "Unknowns version 5.81 (2026-11-11)" | REFUTED (read live version as v5.82) | CONFIRMED | **YES — resolved below** |
| 6 | (INTAKE-18) Ethical Anchor matches expected string | UNVERIFIABLE | CONFIRMED (canonical-wording caveat) | method-bar difference, not factual — see below |

## Claim 5, resolved line-by-line at the pin

The comparator re-read the pinned sources directly (`bbebe2bd4d5a0524fda42dba16f25d44f3460250`):

1. `Unknowns.md` at the pin, line 6, is the current-version block: "**Version 5.81 -- 2026-11-11.** Active Index mirror recompute — ENV-010 row, ENV-007/008 footnote, TR-001 Priority cell (MAINT-130 Item 8 ...)". The file's Size Management Rule 2 framing ("This block now keeps only the current version") makes this block the live version statement.
2. `Unknowns.md` line 4 reads "**Full version history: live from v5.82 at `Logs/Unknowns_Changelog.md` (created 2026-11-12, MAINT-135 R-4); v1.0–v5.81 frozen at `Archive/Logs/Unknowns_Changelog.md`**". This names where the changelog *continues*; it does not state that the live version is 5.82.
3. `Logs/Unknowns_Changelog.md` at the pin is a 497-byte pointer page whose body carries no entries ("This home receives new entries only"). No v5.82 entry exists anywhere at the pin. A version that never landed cannot be the live version.
4. Cross-check (drift disclosure only): `Unknowns.md` at today's main is byte-identical (32,793 bytes) with the same Version 5.81 current block; the live changelog remains entryless.

**Resolution:** Grok's figure is **supported at the pin** — claim 5 is CONFIRMED, matching Pass B, the Free-Agent corroboration, and this comparator. The 2026-12-01 sweep's refutation, and Pass A's repeat of it, misread the changelog-home pointer sentence as a live-version statement. Pass A's report is left unedited per forward-only discipline; this file is the dated correction of record. The same defect is embedded in both intake rows' Verified/Refuted counts (INTAKE-17: 4/1; INTAKE-18: 5/1). **Correcting those counts and any sweep-note repair is Ksarith's disposition.**

## Claim 6 (method-bar difference)

Pass A declined to verify ("no expected string is quoted in the row"); Pass B verified against the repository's canonical wording (`Admin/Governance_Charter.md` Ethical Anchor string, matched in `Admin/Forge_Audit_Kit.md` and `Admin/Auditor_Protocols.md`). These do not conflict factually. The comparison records claim 6 as **confirmed against the canonical wording, with the match against the page's own quoted string still open** to any verifier holding the page (register item 9's external verifier can close it).

## Systemic finding (routed to Challenges.md)

Pass A disclosed "no reference to the prior sweep's working notes beyond the row's own property text" — but the row's own properties embed the 12-01 sweep's Verification Notes. A "fresh" pass that reads the row is not fresh. Pass A inherited the sweep's misread through exactly that channel; Pass B (row text embedded in a fresh-context prompt, no verification notes) did not. Proposed fixes (awaiting Ksarith): re-verification passes cite pinned sources only, or prior Verification Notes are stripped from the working row text handed to re-verifiers.

## Disclosure

- Non-independence: comparator is the same agent family as Pass A and the 12-01 verifier. The claim-5 resolution rests on the pinned file text itself, which all four independent-exposure reads (Pass B, the Free-Agent session, the corroboration's present-day cross-check, and this comparator) report consistently.
- No aborts this pass; one tool-result shape error on a batch fetch (retried with corrected parsing), no data impact.

Comparison verifier: Vibe (Co-Author seat, Organizer lane), 2026-12-14.
