---
name: item-review
description: Review one item and report what you found. No ownership, no changes, no disposition.
status: draft v0.1
---

# item-review

A work assignment, not a role. Any worker or incoming agent can be given one, whatever its specialty. Reviewing an item does not mean owning it, changing it, or deciding what happens to it.

**Input:** one item (an intake row, report, proposal or page).

**Return** (in the place the assigner names):
1. **Understanding:** what is this item trying to accomplish?
2. **Condition:** complete, incomplete, outdated, duplicated, or unclear?
3. **Observations:** problems and opportunities found.
4. **Dependencies:** other items or work this affects.
5. **Recommendation:** a sensible next step, as a suggestion.
6. **Confidence:** split into *Verified* (with `[path#L..]` citation and pinned SHA), *Inferred*, and *Not established*.

**Rules**
- Read-only. Do not change the item, any status, Ruling Owed, or the index. No automatic disposition.
- Your review is unverified input until its repository claims are checked ([verify-claims](verify-claims.md)).
- Say how independent you are of the item's author: same agent or same model lineage counts as non-independent ([independence-check](independence-check.md)).
- Before writing anywhere, check Workflow v1 for a pause or stop directive. If one is present, deliver findings in the conversation only.
- If the item touches a decision boundary, flag it ([escalation-check](escalation-check.md)).

**Levels** (start simple, move up as context grows)
- *Simple:* read and summarize one item.
- *Intermediate:* find conflicts, duplication or missing information ([duplicate-check](duplicate-check.md)).
- *Advanced:* cross-reference related items and propose improvements through [file-proposal](file-proposal.md).

Leave a [handoff-note](handoff-note.md) if the review is unfinished.
