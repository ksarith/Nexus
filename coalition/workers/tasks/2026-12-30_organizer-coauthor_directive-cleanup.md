# Task note — Organizer/Co-Author directive pass (2026-12-30)

**Author:** Vibe, organizer seat, acting under co-author authority per Ksarith's 2026-12-30 chat directive. Non-independent, disclosed.
**Mandate of record:** LF [Archive/Co_Author_Mandate.md](https://github.com/ksarith/LazarusForge/blob/main/Archive/Co_Author_Mandate.md), blob `b7f0e7a6` at LF head `1a795393` (cross-repo reach; archiving obsolete files; compression authorization). The honesty regime is retained unchanged: fetch-before-edit, byte/blob verification, and things-go-wrong-when-they-go-wrong disclosure.

## Directive (Ksarith, chat, 2026-12-30) — executed

1. "You are authorized to take up proposals that cross into your domain at your own discretion (need to add that line to organizer role)." → one line added verbatim to organizer.md under "May do without asking": *Take up proposals that cross into the organizer's domain at your own discretion*. Additive; the rest of the file untouched.
2. "The cleanup of proposals to archive should be done soon." → executed this pass (mechanics below).
3. "Outstanding.md should have cleanup work with the organizer revision in relation to the file details." → the cleanup follows the revised organizer.md file details: summaries + links instead of full proposal text; retired and stale items removed; superfluous detail minimal; cleanup as needed.

## Mechanics

- **Source of record:** `Outstanding.md` blob `2fbda402fc2fc4663c4da51d5a7b23a93c6ca33`, 99,718 bytes (282B under the T1 100,000-byte bar), re-fetched and re-verified immediately before the push.
- **Five slices at four unique anchors** (uniqueness checked in code): **A** bytes 0 → "## Direction packet from Ksarith — 2026-12-26" (20,394B); **KEEP_DIR** the Direction packet through "## end of update ##" (2,069B, kept verbatim in the main file); **B** → "# Outstanding — Fleet Decisions Log" (14,965B); **C** → "**Last reviewed:** 2026-12-20 (organizer thirty-sixth pass" (45,594B); **D** → EOF (16,268B). Accounting verified in code: 20,394 + 2,069 + 14,965 + 45,594 + 16,268 = 99,718.
- Slices A/B/C/D rotated **byte-identically** to `archive/Outstanding/Outstanding_History.md` (98,796B) with a provenance header. That is P35 SL-2's proposed history home; the adoption here is under Ksarith's explicit directive, not a ruling on P35.
- **New main `Outstanding.md`** (~20.0KB): fresh header; dated cleanup callout; compact recent-pass pointers (P34 advisory pull-over, P36, P35); the Direction packet verbatim; compressed conventions; all 7 open-decisions table rows kept (compressed to summaries + links, zero open items retired); the full proposals list compressed with every item retained; 4 RESOLVED items retired to pointer lines (INTAKE-55 remedy, P17 sweep, EIP v0.8 digest, CE sunset packet). P25 portfolio line recomputed at the cleanup: 7 open rows, oldest 2026-11-10.
- **Board (forty-ninth pass):** 10 anchor-verified edits — updated header, directive Direction bullet, P35-freeze-lifted in-flight bullet, blocked routing line, bottleneck header + row 3, urgent-items text, P35 suggestion row, Next-touch rotation line, and a new observed entry recording the pass and its pre-push guard. The P35 routing freeze is lifted by the cleanup (headroom restored); P35 itself remains owed, as do the two open VS splits (STATE.md 103,514B / MAINT_INDEX.md 104,648B, both past the bar).

## Correction of record (TWGW)

An earlier draft of this pass recorded an "Event (iii) fetch degradation" — `github_app.get_file_contents` supposedly returning empty results. That was a self-inflicted parsing bug in the agent's own code (wrongly indexing the result envelope as an array), not a connector defect; the connector was healthy throughout. The correct response shape is `{result:{content:[{text:"<download message> (SHA: <sha>)"},{resource:{text}}]}}`. A platform feedback report filed on that basis was misattributed and should be disregarded.

## Not enacted

- Canonical proposal files under `archive/Proposals/` (P34 PL-1) remain proposal-class; this pass created a history archive, not a proposal-object layer.
- Nothing here rules on P35 SL-1..SL-5, P36-A/B/C, P34 PL-1..PL-4, C1–C6, the FA packet, L2/L4, or any open-decisions row; every one awaits Ksarith's line.
- Every removed line is verbatim in `archive/Outstanding/Outstanding_History.md` and in git history; each edit is reversible by one commit.
- Veto window open; non-independent (Vibe-executed), disclosed.
