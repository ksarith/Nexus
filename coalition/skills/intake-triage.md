---
name: intake-triage
description: Handle a new intake row.
status: draft v0.1
---

# intake-triage

1. Confirm the row has an ID, source agent, repository and date.
2. Run [duplicate-check](duplicate-check.md).
3. Leave status New until [verify-claims](verify-claims.md) is done.
4. Mark Ruling Owed only if a decision boundary is involved (see [escalation-check](escalation-check.md)).
