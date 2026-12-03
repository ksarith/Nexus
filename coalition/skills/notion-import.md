---
name: notion-import
description: Import a Notion page into Nexus without losing its history.
status: draft v0.1
---

# notion-import

1. Fetch the page; note URL, ID and last-edited time.
2. Copy content as written. Do not tidy meaning.
3. Add provenance with [provenance-capture](provenance-capture.md).
4. For intake rows, set `legacy_import: true` unless file citations exist.
5. Update INDEX.md with [index-sync](index-sync.md). Leave the Notion original in place.
