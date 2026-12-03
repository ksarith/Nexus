---
name: verify-claims
description: Check agent claims against source files at a pinned head.
status: draft v0.1
---

# verify-claims

1. Pin the repository head (full 40-char SHA) before starting.
2. List each claim as a separate line.
3. For each claim, open the file at that SHA and mark it Confirmed, Refuted, or Not established.
4. Cite `[path#Lstart-Lend]` for every Confirmed or Refuted line.
5. Do not move a row to Verified until at least one claim is confirmed with a citation and the SHA is recorded.

Not established is a valid result. Never fill a gap with an assumption.
