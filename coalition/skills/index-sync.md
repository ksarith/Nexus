---
name: index-sync
description: Keep INDEX.md consistent with row files.
status: draft v0.1
---

# index-sync

- When a row file changes, update its line in `intake/INDEX.md` in the same commit (status, pinned SHA).
- INDEX.md uses bare numbers in the Intake ID column (22, not INTAKE-22).
- Run `python3 scripts/validate_intake.py` before committing. Fix mechanical failures; report the rest.
