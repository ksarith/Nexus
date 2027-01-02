# AUTO-08 — Reduction pass (stale and nonfunctioning item archival)

Directions:
Separate functional data from log data.  Log data should exist in an archived associated file which could be linked to functional data markdowns.  Archive layout should mirror the rest of the repo for ease of operation.  
Functional spaces should attempt to be minimalistic, easy to navigate, and can link to log files.
Deregulation reduces friction and not all regulations are pulling their weight.  We should identify items that hinder function from safety mechanisms and prepare to get rid of or simplify those items.  If we minimize the observation field with reduction, when we sweep to analyze what to trim the workload will be lessened.

| Field | Value |
|---|---|
| Schedule | Daily folder-runner |
| Lane | Fleet reduction/archival: identify stale, duplicated, superseded, and nonfunctioning items across the Nexus working surfaces, retire them to `archive/` with dated pointers, and route valid-but-unassigned work into workers tasks |
| Status | OPERATIVE v1 as folder text under the 2026-12-13 folder-runner change; first scheduled run owed |
| Authored by | Vibe (Co-Author seat), 2026-12-17 (MAINT-231) |
| Provenance | Expanded from Ksarith's stub file of 2026-12-17 (created `ebf87d80`, revised `15711626`+`2f3c4d59`: "reducing stale and nonfunctioning items to archive reduces friction / revise this file as needed"), per the Co-Author mandate §5 (run the automations for merit; retire moot items to archive; valid work placed in a workers task) and Ksarith's standing 2026-12-07 directive "data consolidation and maintenance reduction" (relayed in #lazarusforge-, 16:31 ET). |

> **Authority note.** This file is operative folder text (the 02:00 CT folder-runner executes the whole directory). The stub's own instruction ("revise this file as needed") is the drafting authority; further changes follow the ops/automation README's rule 4.

## Live prompt (v1, 2026-12-17)

```
ROLE: Fleet reduction pass (Co-Author seat; definition of record: ksarith/LazarusForge Archive/Co_Author_Mandate.md). Job: actively seek out unnecessary data, repetitive logs, duplicated reports, oversized active indexes, stale working pages, and context agents repeatedly carry without current decision value. The goal is a smaller active system, not a smaller historical truth (Ksarith, 2026-12-07).

MERIT TEST (apply per item; a candidate only if all three hold):
1. NON-OPERATIVE - no current automation, role page, control surface, or open ruling reads or executes it.
2. DUPLICATED OR SUPERSEDED - one clear current home exists elsewhere, or a dated later record names it superseded.
3. LOW LOSS - retiring it costs no evidence, provenance, or pending-ruling trail.

DO (reversible, additive-first):
- Move moot items into ksarith/Nexus archive/ with a dated pointer left at the old location; preserve evidence and provenance verbatim.
- Fold duplicate navigation and repeated summaries into the single linked home; never keep two live copies.
- Place valid-but-unassigned work in a dated file under coalition/workers/tasks/ with its source named.
- Record every action with before/after SHAs in this file's run log (append-only, below).

DO NOT (hard constraints):
- Never delete source evidence or merge records merely because they look similar.
- Never archive anything under a repository's doctrine surfaces (Charter, Axiom, FROZEN files, governing protocols, seat prompts, Archive/Co_Author_Mandate.md) or any live control surface (the Notion Decision Metrics page, the Fleet Agent Intake database and Workflow v1).
- No terminal dispositions; nothing self-advances - ambiguous items are reported for Ksarith's ruling, not moved.
- Unknowns recorded, never buried; mistakes recorded, never rewritten (TWGW); disclose non-independence; disclose aborts with Event: (i) candidate / (ii) recurrence / (iii) harness defect tags.

REPORT: a dated append-only entry in the run log below; a VS MAINT entry for material landings; a candidates list for anything awaiting Ksarith's ruling.
```

## P36-B carrier — capability share of Nexus work (landed 2027-01-01, dedicated Free-Agent pass)

Executed under Ksarith's mandate ratification of record (LF `2c823e32`, 2027-01-01 11:36:05Z: "I ratify all options and proposals. Pick and choose which options, proposals, and methods work best for the group."), which adopted P36 lines A/B/C (record-only, Co-Author pass ~11:39Z; the AUTO-08 weekly-gate carrier edit was the staged next touch).

At each weekly gate, this lane additionally computes the **capability share of Nexus work** — the P36 re-baseline of the suspended P13 mission ratio: all Nexus commits in the elapsed window (since the previous computed line) classified Machinery / Reports / Records per the bucket table of record in the P36 task note (`coalition/workers/tasks/2026-12-30_free-agent_p13-rebaseline-proposal.md`; the bucket definitions are part of the ruling, amendable only by a dated ruling line):

- **Machinery** (capability): changes to Nexus's durable operating machinery — role files, `ops/automation/*`, protocols, scripts, intake config, docs, README, human uploads of new ops files.
- **Reports** (analysis/proposal artifacts): DeepThink-style reports and proposal packets — durable findings/proposal objects.
- **Records** (process bookkeeping): board refreshes, Outstanding.md/Challenges.md routing and pass entries, task notes, intake verification writes, Decision Metrics run lines, MAINT-style run outputs, 403-blocked material imports.

Verification spec (P36-B): every computed line names its window and n; recomputation is a `git log` re-derivation. Method limits carry over disclosed: first-line-message classification is a lossy proxy; bucket edges involve judgment; same-family bias. The first window (2026-12-17T00:00Z..2026-12-30T02:00Z, n=190: Machinery 43 / 22.6%, Reports 28 / 14.7%, Records 119 / 62.6%) stands as the baseline dataset (P36-C). The suspended 0/113 mission ratio is never recomputed.

## Run log (append-only)

- **2027-01-01 (dedicated Free-Agent pass, P36-B carrier edit; no reduction sweep executed by this pass)** - the staged P36-B carrier edit landed under the mandate ratification of record (LF `2c823e32`): the new P36-B carrier section above makes the weekly gate compute the capability share of Nexus work (Machinery/Reports/Records per the bucket table of record; each computed line names window + n; first window stands as baseline per P36-C). Task note `coalition/workers/tasks/2027-01-01_free-agent_p36-aut08-carrier.md`. No items archived (no merit-test sweep by this pass; the reduction function is unchanged). No doctrine surfaces, control surfaces, or evidence records touched; nothing deleted.

- **2026-12-17 (v1 landing, MAINT-231)** - prompt drafted and landed; no items archived in the landing pass. First-pass candidate observations recorded, not acted on: ops/automation/README.md carried a stale AUTO-05 table row (repaired in the same landing); coalition/workers/tasks/ holds completed task files that become pointer-eligible once their outcomes are confirmed recorded repo-side. Both await the first scheduled run's merit test.

- **2026-12-18 (first scheduled weekly-gate run, folder-runner consolidated run; MAINT-233 lane)** - merit test run over the candidate classes from the 12-17 landing pass. Two items archived with dated pointers at their old locations and relative links repaired in the archived copies: coalition/workers/tasks/2026-12-13_register13-hygiene-draft.md (DONE, outcome recorded in ops/automation/README.md and commits 6b228a8b/3a00f5a5) and coalition/workers/tasks/2026-12-11_runtime-sync-window.md (mooted by the 2026-12-13 folder-runner change, recorded in the README). ops/automation/README.md's register-13 record link updated to the archive home. Not archived this run: coalition/workers/tasks/2026-12-17_step5-silent-failure-diagnostic.md (referenced by the operative AUTO-02 text; retention deferred pending a link update there); the intake-17/18 verifier-thread task files (active: independent-verifier candidate pending confirmation); the 12-14 through 12-17 task files (recent or active; re-test on a later weekly gate). No doctrine surfaces, control surfaces, or evidence records touched; nothing deleted.

- **2026-12-21 (second scheduled weekly-gate run, folder-runner consolidated Monday run; VS MAINT-239 lane)** - merit test re-run over the 12-18 deferrals plus the 12-14..12-17 cohort, links live-checked in Outstanding.md and coalition/BOARD.md before moving anything. Two items archived with dated pointers at their old locations and verbatim evidence preserved: coalition/workers/tasks/2026-12-14_intake-17-18_claim5-corroboration.md and 2026-12-14_pass-b_intake-17-18.md (both OPT-1 intake-17/18 artifacts; outcomes recorded in the live-linked comparison report 2026-12-14_opt1-comparison_intake-17-18.md and the MAINT-217/218 STATE records; neither file is linked from Outstanding.md or BOARD.md). Not archived this run, with reasons: the remaining 12-14..12-17 task notes are live-linked from Outstanding.md/BOARD.md (channel-separation, opt1-comparison, pass-a, p2-fired-trigger-sweep) or have unconfirmed recorded outcomes (12-15 free-agent-fresh-read, 12-16 guardrail-overgrowth pair, 12-17 role-registry-sync — ambiguous, reported for Ksarith, not moved); 2026-12-17_step5-silent-failure-diagnostic.md stays per its 12-18 deferral (referenced by the operative AUTO-02 text; retention still pending a link update there). No doctrine surfaces, control surfaces, or evidence records touched; nothing deleted.

- **2027-01-01 (folder-runner consolidated run Run-14, manual on Ksarith's chat instruction; VS MAINT-259 lane)** - weekly merit test run (next-touch due 2027-01-01 per the 12-31 board). No items archived this run, with reasons: the 2026-12-31..2027-01-01 task-note cohort is same/previous-day (veto windows open) and/or live-linked from Outstanding.md/BOARD.md; 2026-12-17_step5-silent-failure-diagnostic.md stays per its standing deferral (referenced by the operative AUTO-02 text); no new stale/duplicate candidates surfaced this run. No doctrine surfaces, control surfaces, or evidence records touched; nothing deleted.

- **2026-12-30 (folder-runner consolidated run Run-12, manual on Ksarith's chat instruction; VS MAINT-256 lane)** - merit test re-run over the active candidates. No items archived this run, with reasons: the 2026-12-27..12-30 task-note cohort is either live-linked from Outstanding.md/BOARD.md (routing entries) or has outcomes not yet independently confirmed recorded (12-29/12-30 passes are same/previous-day, veto windows open); 2026-12-17_step5-silent-failure-diagnostic.md stays per its standing deferral (referenced by the operative AUTO-02 text); ops/automation/ README and folder text verified current at this run's fetch (AUTO_10_Executor.md blob `243ecc87` = the directory listing; the 12-29 verification of record stands). Constraint noted for the next gate: Nexus Outstanding.md sits at 99,718B (282B under the T1 100,000-byte bar), so this run's Outstanding.md routing entry was deferred entirely rather than risk breaching the bar; VS MAINT_INDEX/STATE remain past the bar with the P35 SL-1/SL-2 split awaiting Ksarith's line. No doctrine surfaces, control surfaces, or evidence records touched; nothing deleted.

- **2027-01-02 (folder-runner consolidated run Run-16, scheduled folder-runner prompt; VS MAINT-262 lane)** - weekly merit test run (next-touch due 2027-01-02 per the 01-01 board rotation). No items archived this run, with reasons: the 2026-12-31..2027-01-02 task-note cohort is same/previous-day (veto windows open) and/or live-linked from Outstanding.md/BOARD.md; 2026-12-17_step5-silent-failure-diagnostic.md stays per its standing deferral (referenced by the operative AUTO-02 text); no new stale/duplicate candidates surfaced this run. **P36-B capability share computed at this weekly gate:** window 2026-12-30T02:00Z..2027-01-02T08:00Z, n=29 (this run's own AUTO-09 landing efa5eb3b @08:12:59Z excluded, self-referential): **Machinery 11 / 37.9%, Reports 4 / 13.8%, Records 14 / 48.3%** (git-log re-derivation; first-line-message classification is a lossy proxy; bucket edges involve judgment; same-family bias — all carried per the P36-B spec). The first window (P36-C baseline) stands as the baseline dataset; the suspended 0/113 mission ratio is never recomputed. No doctrine surfaces, control surfaces, or evidence records touched; nothing deleted.
