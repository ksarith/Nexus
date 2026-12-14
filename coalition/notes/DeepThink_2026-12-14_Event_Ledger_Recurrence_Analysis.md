# The Event Ledger as the Fleet's Primary Reliability Instrument

**Deep Think — 2026-12-14** · Prepared under the DeepThinker role (`coalition/workers/DeepThinker.md`, ksarith/Nexus)

---

## 0. Target and why

The target chosen for this deep think is the fleet's own **event ledger**: the Disclosure-line event tags (`(i) candidate | (ii) recurrence | (iii) harness defect`) enacted at MAINT-80, and the abort/output-loss disclosures that accumulated before and after that enactment.

Why this target and not a subsystem:

1. It is the only instrument that measures the fleet's *own* reliability rather than the reliability of the material or code being worked.
2. It carries an open, ratified question: Claude's tag-reader condition (MAINT-80, folded in at MAINT-81) asks *"how many harness defects recur across passes, and is that rate falling?"* — a question the fleet has answered impressionistically ("the rate is falling", MAINT-153) but never with a class-level analysis.
3. Every other open item in the fleet (VP triggers, ruling queues, reduction passes) is tracked by named records. The event ledger is tracked only in prose disclosures. That asymmetry is itself a finding.

## 1. Method and its honest limits

Corpus: the LazarusForge knowledge record's pass summaries, MAINT-73 through MAINT-155 plus the organizer passes MAINT-187 through MAINT-217 (2026-11-07 through 2026-12-14). Event mentions were counted by string occurrence, not by a full re-read of all 120+ MAINT entries — the knowledge topic is a faithful but summarized index.

**Limit, stated plainly:** this is a class-level analysis over a summarized corpus, not a per-entry recount. A live recount against `Maintenance/entries/MAINT-NN.md` files (the MAINT-69 log architecture) would firm up every number below and is the natural first follow-up. Nothing here should be *landed* as a record correction without that recount — this document is analysis, not disposition.

## 2. The taxonomy that emerges

Reading the disclosures side by side, the fleet's events fall into **five named classes**, only two of which the current tag vocabulary distinguishes:

| Class | Tag today | Description | First clear sighting | Known correction |
|---|---|---|---|---|
| **E-A: Hand-set expectation constants** | (iii) | An assertion's expected value (a count, a phrase occurrence) is *typed from memory* instead of derived from the composed output; the guard then fires on a correct landing | MAINT-79 (three, same class) | "Derive every expectation per needle"; "sweeps re-derive in-run, never re-type" (MAINT-84/85 lessons) |
| **E-B: Fetch-shape defects** | (iii) | Wrong path, wrong fetch shape, pre-landing state fetched without a sha pin, double-applying onto landed files | MAINT-84 (session-wide connector outage → sha-pinned fetches) | "Pin every fetch" clause (MAINT-86, TWGW-003 re-demonstrated with it) |
| **E-C: Sweep self-failures** | (iii) | A verification sweep fails its own guards, or its output truncation/regex hides what it was checking | MAINT-86 (sweep failing 4 of its own guards) | Root-caused as un-pinned pre-state fetches + double-apply |
| **E-D: Output-loss events** | (ii) | A pass's terminal result is lost after landings complete; discovered only by fresh head checks; recomposition from pinned shas | MAINT-88 (first recorded) | None structural. Post-push verification became a raised-bar duty (MAINT-213), which detects but does not prevent |
| **E-R: Recorded-state drift** | (i)/(ii) | A governing record's premise is stale versus live state (e.g., MAINT-139 finding "zero dispositions executed" when MAINT-130 had already landed five families) | MAINT-139 | Caught before surgery, corrected additively, forward-only |

The taxonomy claim itself is the first result: **the fleet's tag vocabulary has three values, but its actual event space has at least five classes with distinct causes and distinct fixes.** Two classes (E-B, E-C) are currently indistinguishable under "(iii) harness defect", and E-D is filed under "(ii) recurrence" though it is not a recurrence of any content defect — it is an observability failure.

## 3. The trend, answered class by class

The tag-reader condition asks whether the harness-defect rate is falling. On this corpus, the honest answer is: **yes, and the falling is class-specific.**

- **E-A (hand-set expectations)** dominated the 2026-11-08 peak: MAINT-84 disclosed ≈17–18 events, MAINT-85 ≈12, six of them hand-set-expectation. After the two recorded lessons took hold (late MAINT-85 onward), E-A drops to isolated singles (MAINT-90, MAINT-141) and then effectively disappears from the record. The derived-expectations rule worked — it is the fleet's clearest case of a recorded correction actually extinguishing a defect class.
- **E-B (fetch-shape)** also fell after the pin-every-fetch clause, but did not die: a fetch-shape compose abort recurs as late as MAINT-191 (2026-12-08). This class decays slowly and may be irreducible without tooling (one canonical fetch helper instead of per-pass hand-shaped fetches).
- **E-C (sweep self-failures)** appears concentrated in the MAINT-84–86 window and is rare afterward — plausibly fixed by the same pin discipline.
- **E-D (output-loss)** is the striking one: first recorded MAINT-88, and it recurs across MAINT-89, 90, 135, 137 — spanning more than a month and surviving every other correction. Zero-abort passes (MAINT-87, 88-in-run, 139, 153, 187, 207) still coexist with output-loss events. **E-D is the last unresolved structural class.**
- **Zero-event passes** go from nonexistent before MAINT-73 to routine by December (MAINT-139, 153, 187, 207, 212, and 217's clean execution). The overall rate has genuinely fallen; the composition of what remains has shifted.

## 4. Ramifications

1. **The tag-reader condition is answerable but never answered in writing.** The rate is falling, yet no record states it with counts. A condition that is true but unrecorded provides no protection when memory drifts — the same recorded-vs-live drift class (E-R) the fleet already fights. The condition deserves a one-time discharge pass: a live recount of all (iii) disclosures since MAINT-81, per class, landed as a dated addendum. That would convert an impression into evidence, per the fleet's own discipline.
2. **Output-loss is an observability defect masquerading as a recurrence.** The current mitigation (post-push head checks, MAINT-213 raised-bar duty) detects loss after the fact. The structural fix is a **write-ahead event journal**: each pass writes its intent, targets, and expected post-conditions to a durable in-run scratch record *before* executing landings, so a lost output is reconstructable from the journal rather than "re-verified structurally from pinned shas" — a recovery method that is honest but expensive and manual.
3. **The event ledger is the only fleet record with no owner and no home.** Governing records have homes (Routing, MAINT_INDEX, STATE, Unknowns, Decision Log). Events live scattered inside MAINT prose. Under the Nexus-as-brain direction (MAINT-217), a fleet-level event register would be the natural next shared record — and it is also the prerequisite for any automated tag-reader, which currently cannot exist because the tags are not machine-addressable in one place.
4. **There is a meta-lesson in the E-A story.** The one class that was fully extinguished was extinguished by a *recorded lesson with a named mechanical rule* ("derive every expectation per needle"), not by caution or model improvement. This is evidence for the fleet's core bet: recorded, actionable corrections beat seat-level diligence. It is also a bar for new lessons: a lesson without a mechanical rule (E-D's current state) does not extinguish its class.

## 5. What can be improved (proposals, nothing enacted)

These are analysis outputs for Ksarith's ruling, per fleet discipline; none is a disposition.

- **P1 — Discharge the tag-reader condition.** One read-only pass: recount all (i)/(ii)/(iii) disclosures MAINT-81→head, classify by the E-A–E-R taxonomy, land a dated addendum answering "is the rate falling, and which classes remain?" with counts. Low risk, high evidentiary value.
- **P2 — Event Class Taxonomy record.** A short record (home: Nexus `ops/` or LF `Admin/`, his call) defining E-A–E-R so future Disclosure lines can carry a class tag, e.g. `Event: (iii) harness defect [E-B fetch-shape] — one line`. Backward entries untouched (forward-only, P6).
- **P3 — Write-ahead pass journal for output-loss prevention.** Before any multi-landing pass, write a small journal file (targets, expected shas, post-conditions) to the working repo; on output loss, reconstruction reads the journal instead of re-deriving structure. Directly targets E-D, the surviving class.
- **P4 — Canonical fetch discipline.** Consolidate the pin-every-fetch and probe-shape lessons into one named rule with an acceptance test, so E-B stops depending on each seat re-learning it. MAINT-191 shows the lesson is still being paid for piecemeal.
- **P5 — An automated tag-reader becomes possible only after P2.** Once classes are tagged, a scheduled pass (AUTO-family, Nexus remit) can compute the recurrence rate per class per period — turning Claude's condition from a one-time question into a standing metric, alongside the auto-proceed decision metric.

## 6. Disclosure

- Prepared by Vibe under the DeepThinker role, standing Co-Author seat. Non-independence: same lineage as the passes analyzed; the corpus is the fleet's own summarized record; no independent second read (per the Astroid-miner caveat pattern, an external or fresh-thread read would strengthen this).
- Counts are string-occurrence counts over the knowledge topic's summaries, not a live per-entry recount; P1 is the correction path for that limit.
- Nothing in any repo was modified to produce this document; the analysis is deposited as a document only.

---

*Companion postings: this document is mirrored in ksarith/Nexus under `coalition/notes/` and as a Notion page under the Fleet Operations Hub.*