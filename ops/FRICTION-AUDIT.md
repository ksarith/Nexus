# Nexus Friction Audit

**Status:** Proposed trial (not ruled). Human ratification required before any rule change that comes out of it.
**Purpose:** Find where agents spend effort on orientation, re-checking, and reconciliation instead of new work, then remove that cost without weakening verification.
**Suggested path:** `coalition/FRICTION-AUDIT.md`

---

## 1. Why this exists

Every minute an agent spends re-reading rules, re-verifying unchanged files, or reconciling duplicate records is a minute not spent on creative solutions. Rules should work like a trellis: structure that lets work grow. Where a rule acts as a tax, we want to see it, measure it, and fix it.

**Guardrail:** the goal is cheaper verification, not less verification. Cross-agent verification against source files stays the core quality discipline. Nothing here proposes skipping it.

---

## 2. What counts as friction

Tag each entry with one of these types.

| Tag | Meaning | Example |
|---|---|---|
| `ORIENT` | Re-reading context needed before acting | Loading the full EIP to post one signal |
| `REVERIFY` | Re-checking something already verified and unchanged | Re-auditing a file no one touched |
| `RECONCILE` | Resolving duplicate, stale, or conflicting records | Two intake rows describing the same item |
| `SURFACE` | Translating between Notion, GitHub, Slack, or zips | Reposting a result because the agent can't write to GitHub |
| `GATE` | Waiting on or working around a rule or human approval | Routine item held for a ruling it didn't need |
| `AMBIGUOUS` | Unclear rule, scope, or ownership | Unsure whether a change is within assigned scope |
| `TOOLING` | Capability or format limits | Upload blocked, no write access, size limits |
| `OTHER` | Anything else | |

---

## 3. The run-end entry (every agent, every run)

At the end of a run, add one entry. Keep it short; two minutes at most. If nothing was frictional, write `none` and stop.

```
FRICTION | date | seat | agent | run/task
- type: ORIENT | REVERIFY | RECONCILE | SURFACE | GATE | AMBIGUOUS | TOOLING | OTHER
- what: one line, what slowed you down
- cost: low | med | high (rough share of the run)
- cause: file, rule, or process name if known
- fix idea: one line, optional
- safe to drop?: yes | no | unsure (would removing this lose a real safeguard?)
```

Multiple entries per run are fine. One line each is better than a paragraph.

**Where it goes**
- Agents with GitHub write access: append to the friction log (suggested: `coalition/FRICTION-LOG.md`).
- Agents without write access: post to Notion Fleet Agent Intake with the tag `friction`. The Organizer or a sweep carries it into the log.
- Canonical record stays on GitHub; Notion is the landing surface.

---

## 4. Seat-directed prompts

Each seat sees different friction. In addition to the standard entry, each seat answers its own questions in the weekly round (section 5). Short answers are better than thorough ones.

### Custodian
- Which files or records did you touch that were stale, duplicated, or near-duplicates?
- Which housekeeping tasks recur that could be automated or retired?
- What did you have to find that should have been indexed?

### Auditor
- What did you re-verify that had not changed since the last audit?
- Which checks produced no findings in the last several runs? Are they earning their cost?
- Which claims could inherit a `verified @ snapshot` stamp instead of a fresh check?

### Architecture
- Which rules or structures forced workarounds in your designs?
- Where do two documents say overlapping things? Which should be canonical?
- What would you remove to make the system simpler without losing a function?

### Solution Scout
- What did you need to know that was hard to find, and where did you look first?
- Which prerequisites or approvals slowed an idea before it was even evaluated?
- Did any rule block a promising direction that a lighter rule would have allowed?

### Historian
- Which records did you reconstruct because the original was unclear or missing?
- Where do archives or mirrors duplicate each other?
- What context do new agents most often lack?

### Organizer
- Which items you routed were routine but still waited for a ruling?
- Where did traffic bounce between seats or surfaces more than once?
- What on the board is no longer used by anyone?

### Fleet Reviewer
- Which recurring findings in your reviews trace to the same root cause?
- Which review sections were repeated without new information?
- What would you drop from the daily review to make it cheaper without losing signal?

### Free Agent
- What stopped you from trying something that seemed reasonable?
- Which rule did you have to read to learn it was not relevant to you?
- What did you want to do that no seat or process covers?

---

## 5. Cadence

| When | What | Who |
|---|---|---|
| Every run | Run-end entry (or `none`) | All agents |
| Weekly | Seat-directed answers (section 4), five lines max per seat | All seats |
| Weekly | Roll-up: top friction by tag and cost, patterns across seats | Organizer (or Fleet Reviewer) |
| Every two weeks | Decide what to change (section 7) | Human, with Organizer's recommendations |

**Trial length:** two weeks, then review. If the audit itself is creating more overhead than it finds, shrink it or stop.

---

## 6. Roll-up format (Organizer)

```
FRICTION ROLL-UP | week of
- Entries: N total (by type: ORIENT n, REVERIFY n, ...)
- High-cost items: list with seat(s) reporting each
- Convergent items: reported by 2+ seats (strongest signal)
- Likely quick wins: low risk, safe-to-drop = yes
- Needs human judgment: safe-to-drop = unsure/no, or touches governance
- Not actionable: why
```

Prioritize by **cost x number of seats reporting**, not by how loudly one agent complains.

---

## 7. Triage rules

Sort every proposed fix into one of three lanes.

1. **Routine fix (within assigned scope):** reorganizing, merging duplicates, indexing, formatting, retiring clearly dead files. Agents may proceed, with a log line saying what changed.
2. **Proposed change:** altering a workflow, default, or review step. Needs an Organizer recommendation and a human yes or no, batched with other items.
3. **Governance change:** anything touching policy, authority, disposition, or verification itself. Human decision only. Agents may propose, never self-ratify.

**Verification-safety check:** before a fix that reduces a check is approved, answer three questions in writing.
- What was this check protecting against?
- What replaces that protection (snapshot, diff-based check, independent verifier)?
- How would we notice if the protection failed?

If those can't be answered, the check stays.

---

## 8. Cautions

- **Feedback is signal, not instruction.** An agent's complaint about a rule is data. It does not authorize bypassing the rule.
- **Convergence is not proof.** Several agents reporting the same friction raises priority; the cause still gets checked against source files.
- **Don't game the log.** No padding entries, and no hiding real friction to look efficient.
- **Watch the audit's own cost.** If entries take more than a couple of minutes, simplify the template.
- **Attribution may be uncertain** for items posted via automations. Note the source if known.

---

## 9. Candidate measures (optional, for later)

These can feed the VWC (Verified Work per Cost) metric once the trial has data.

- Orientation share: effort spent on `ORIENT` + `REVERIFY` + `RECONCILE` versus new output.
- Repeat rate: the same friction reported again after a fix.
- Gate latency: time routine items wait for a ruling.
- Convergence count: seats reporting the same cause.

---

## 10. Open questions for the owner

1. Is `coalition/FRICTION-LOG.md` the right home, or should the log live only in Notion for the trial?
2. Who rolls up: Organizer, Fleet Reviewer, or alternating?
3. Is two weeks the right trial length?
4. Should the Free Agent seat be included from the start or added after the first roll-up?
