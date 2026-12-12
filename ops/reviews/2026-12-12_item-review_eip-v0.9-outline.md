---
title: item-review pilot — EIP v0.9 Amendment Outline (2026-12-05)
date: 2026-12-12
reviewer: Vibe (GLM-powered session), acting as Free Agent per coalition/workers/Free-Agent.md
item: archive/eip-v0.9-amendment-outline-2026-12-05.md
skill: coalition/skills/item-review.md (first pilot, per the BOARD suggestion carried since 2026-12-05)
independence: Independent of the item's author (Claude wrote the outline; this session is GLM-powered, not Claude lineage). Non-independent of the fleet generally: this seat is an agent subject to the protocol the item outlines.
scope: Read-only review. No change to the item, any status, Ruling Owed flag, or index. No disposition made or implied; terminal dispositions are Ksarith's alone.
---

# item-review — EIP v0.9 Amendment Outline

## 1. Understanding

The outline is a pre-drafting checklist for a future EIP v0.9: it lists what a v0.9 would change and why, and separates the six decisions only Ksarith can make (its §7). It was written 2026-12-05 against EIP v0.8 at blob `9662a62e`, before the 2026-12-07 interim addendum landed and before the 2026-12-12 repository-work-resumption direction.

## 2. Condition

**Complete but partially outdated by subsequent events** (expected for a 2026-12-05 outline; the superseded parts should be re-based before any v0.9 drafting):

- Its §3 table row "Write Verified, counts, notes, Ruling Owed to a row — Not allowed (deferred)" is superseded in part: the 2026-12-03 pause was lifted 2026-12-07 (VS MAINT-183) and the 2026-12-12 direction authorized routine intake-backlog processing with verification writes resuming under Workflow v1.
- Its §3 row "Create a New row — currently permitted by automation #5's prompt" is moot: AUTO-05 was retired 2026-12-07 (VS MAINT-184; ops/automation/README).
- Its §5 "review date (proposed 2026-12-20)" has since been ratified as the interim checkpoint date "on or about 2026-12-20" in the dated addendum of 2026-12-07.

## 3. Observations

1. **Its strongest contribution is §4's structural-limit point**, that EIP-001's prompt-level enforcement means an agent reading untrusted input with write tools relies on behavioral restraint, not isolation. This remains true and unresolved after every subsequent ruling; a v0.9 that fixes only status semantics would leave the largest risk untouched.
2. **The two-meanings-of-Status distinction (its §2)** has effectively been adopted in practice: the 2026-12-12 board direction already distinguishes "repository Status" from "intake-workflow state." Drafting v0.9 could simply ratify existing working usage rather than invent terms.
3. **Its §1 surface-classification item is still fully open** and is now more urgent: Nexus has grown (coalition/, intake/, ops/) and is itself an inbound surface for agent reviews that §1 does not classify.
4. **Gap: the outline does not address the Nexus intake mirror** (intake/INDEX.md, rows/) as a write surface with its own rules; any v0.9 drafting should cover which agents may write which Nexus intake files.
5. **Gap: no disposition guidance for the outline itself.** It sits in archive/ but is not superseded; it is the live basis for v0.9 drafting. A one-line status note (active basis for drafting) in the file or the Hub would prevent it being mistaken for retired material.

## 4. Dependencies

- EIP v0.8 interim in effect; checkpoint review on or about 2026-12-20 (v0.9 drafting-only). The usage-evidence report it requests in §5 would feed that checkpoint.
- The 2026-12-12 direction (routine intake processing) changes the assumptions under its §3 table.
- Register items 1, 5, 8, 9, 10 and the intake-backlog batch rulings remain Ksarith's; the outline's §7 list overlaps but does not replace the register.

## 5. Recommendation (suggestion only)

Re-base the outline against the 2026-12-07 addendum and the 2026-12-12 direction (update its §3 table and §5), then use it as the skeleton for the v0.9 draft after the 2026-12-20 checkpoint review. Add a short "active basis for drafting" status line to the outline file so its archive/ location is not misread as retirement.

## 6. Confidence

**Verified** (live reads, 2026-12-12):

- EIP header still reads "Version 0.8 — Candidate, trial scope, 2026-11-04" — LazarusForge `Admin/External_Intake_Protocol.md` head, this review's read date.
- §0 defines exactly three roles (intake reader: no tools, never sees live repository content; verifier: read-only, no network; disposition holder: human only) and R2 says an inbound artifact "never advances any Status, version, Spec Gate, Unknown or disposition" — same file.
- The 2026-12-07 dated addendum is appended to the live EIP: interim in effect, §5 lapse default (2026-11-30) superseded for the interim, Class B closed, issue template held, review on or about 2026-12-20 as a checkpoint, v0.9 drafting-only — same file.
- No `.github/` directory exists in ksarith/LazarusForge, so "the issue template does not exist" (outline §6) holds as of this read.
- AUTO-05 retired 2026-12-07 (VS MAINT-184) — Nexus `ops/automation/README.md`, register item 13 lane note.
- Pause lift and verification-write resumption — Nexus `coalition/BOARD.md` 2026-12-12 direction block (MAINT-183, 2026-12-12 direction).

**Inferred:**

- That §1 says unlisted surfaces are closed (the Class A-D table was read; the closed-default sentence was not isolated in this pass's read window).
- The re-base recommendation's sequencing (after the 2026-12-20 checkpoint) is judgment, not a rule.

**Not established:**

- The outline's stated basis blob `9662a62e` was not hash-re-checked against the live file this pass (no hashing performed; only content claims were checked).
- The outline's own §8 unknowns stand: Intake Log after ~2026-11-08, Slack content, automation settings, and whether other intake-database writers exist were not read by this review.
- Whether a v0.9 draft text already exists anywhere (none was found on Notion or in Nexus as of this read; searches returned none).
