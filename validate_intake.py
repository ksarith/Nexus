#!/usr/bin/env python3
"""Validate Nexus intake rows against intake/INDEX.md.

Python 3.10+, standard library only. Run from the repo root:
    python3 scripts/validate_intake.py
    python3 scripts/validate_intake.py --base-ref origin/main   # add git transition checks

Conventions (match the real INDEX.md):
  * Row files:   intake/rows/INTAKE-<n>.md, unpadded (INTAKE-17.md). intake_id: "INTAKE-17".
  * INDEX.md uses bare numbers in its "Intake ID" column (17). IDs are compared by number.
  * Compared with INDEX.md: Status, and Head SHA (pinned) vs target_ref when both are present.
    Optional columns sync_state / target_repo are compared only if INDEX.md has them.
  * Optional frontmatter `legacy_import: true` marks a row backfilled from Notion. It is exempt
    from the file-citation requirement and may omit human_ruling.ruled_at_utc. Everything else
    (formats, enums, status direction) is still checked.
  * No rows/ folder yet is fine (INDEX.md may lead during backfill). Rows missing from INDEX.md fail.
  * Status may not move backward. Recorded/Refuted may be reached from any earlier status
    (human ruling). Terminal rows cannot be edited when --base-ref is given.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

VALID_STATUSES = {"New", "Verified", "Relayed", "Recorded", "Refuted"}
STATUS_RANK = {"New": 1, "Verified": 2, "Relayed": 3, "Recorded": 4, "Refuted": 4}
TERMINAL = {"Recorded", "Refuted"}
VERIFIED_PLUS = {"Verified", "Relayed", "Recorded", "Refuted"}
VALID_SYNC = {"clean", "pending_push", "pending_pull", "conflict_quarantine", "locked_terminal"}
REQUIRED = ("intake_id", "title", "status", "target_repo", "source_agent", "created_at_utc")
SHA40 = re.compile(r"^[0-9a-f]{40}$")
ISO_UTC = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
FILENAME = re.compile(r"^INTAKE-(\d+)\.md$")
ID_NUM = re.compile(r"^(?:INTAKE-)?(\d+)$")
CITATION = re.compile(r"\[[^\]]+\.(?:md|py|js|ts|rs|go|sh|ya?ml|json|toml)(?:#L\d+(?:-L\d+)?)?\]")


@dataclass
class Issue:
    file: str
    rule: str
    message: str


def norm_id(value: str) -> str | None:
    m = ID_NUM.match(str(value).strip())
    return m.group(1).lstrip("0") or "0" if m else None


def parse_scalar(raw: str):
    raw = raw.strip()
    if not raw:
        return ""
    if raw[0] in "\"'":
        end = raw.find(raw[0], 1)
        return raw[1:end] if end != -1 else raw[1:]
    raw = re.split(r"\s#", raw, maxsplit=1)[0].strip()
    if raw in ("null", "~"):
        return None
    if raw == "true":
        return True
    if raw == "false":
        return False
    return raw


def parse_frontmatter(text: str, rel: str):
    issues: list[Issue] = []
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, text, [Issue(rel, "frontmatter", "Missing opening '---' fence.")]
    end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
    if end is None:
        return {}, text, [Issue(rel, "frontmatter", "Missing closing '---' fence.")]
    data: dict = {}
    parent: str | None = None
    for raw in lines[1:end]:
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        if raw.startswith((" ", "\t")) and parent and ":" in s:
            k, v = s.split(":", 1)
            data.setdefault(parent, {})
            if not isinstance(data[parent], dict):
                data[parent] = {}
            data[parent][k.strip()] = parse_scalar(v) or None
            continue
        if ":" not in s:
            issues.append(Issue(rel, "frontmatter", f"Malformed line: {s}"))
            parent = None
            continue
        k, v = s.split(":", 1)
        k = k.strip()
        if v.strip() == "" or v.strip().startswith("#"):
            data[k] = {}
            parent = k
        else:
            parent = None
            data[k] = parse_scalar(v)
    return data, "\n".join(lines[end + 1:]), issues


def section(body: str, heading: str) -> str:
    m = re.search(rf"^##\s+{re.escape(heading)}\s*$", body, re.MULTILINE)
    if not m:
        return ""
    rest = body[m.end():]
    n = re.search(r"^##\s+", rest, re.MULTILINE)
    return (rest[: n.start()] if n else rest).strip()


def git(repo: Path, *args: str):
    return subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True)


def changed_files(repo: Path, base: str):
    p = git(repo, "diff", "--name-only", base)
    if p.returncode != 0:
        return set(), Issue(".", "git", f"git diff against '{base}' failed: {p.stderr.strip()} "
                            "(in CI, fetch full history: actions/checkout with fetch-depth: 0)")
    return {l.strip() for l in p.stdout.splitlines() if l.strip()}, None


def git_transitions(rel: str, text: str, fm: dict, base: str, repo: Path) -> list[Issue]:
    p = git(repo, "show", f"{base}:{rel}")
    if p.returncode != 0:
        return []  # new file on this branch
    old_fm, old_body, _ = parse_frontmatter(p.stdout, rel)
    _, new_body, _ = parse_frontmatter(text, rel)
    out: list[Issue] = []
    old_s, new_s = str(old_fm.get("status") or ""), str(fm.get("status") or "")
    if old_s in TERMINAL or old_fm.get("sync_state") == "locked_terminal":
        if old_fm != fm or old_body.strip() != new_body.strip():
            out.append(Issue(rel, "terminal_lock", f"Row was terminal ('{old_s}') in {base}; it cannot be edited. "
                             "A human override needs a separate, deliberate commit run without --base-ref."))
    if old_s in STATUS_RANK and new_s in STATUS_RANK and STATUS_RANK[new_s] < STATUS_RANK[old_s]:
        out.append(Issue(rel, "forward_only", f"Status moved backward: '{old_s}' -> '{new_s}'."))
    if old_fm.get("sync_state") == "conflict_quarantine" and fm.get("sync_state") == "conflict_quarantine":
        if old_body.strip() != new_body.strip():
            out.append(Issue(rel, "quarantine_freeze", "Body edited while in conflict_quarantine."))
    return out


def validate_row(path: Path, repo: Path, base: str | None):
    rel = path.relative_to(repo).as_posix()
    issues: list[Issue] = []
    fm_name = FILENAME.match(path.name)
    if not fm_name:
        issues.append(Issue(rel, "naming", f"'{path.name}' must match INTAKE-<n>.md (unpadded)."))
    text = path.read_text(encoding="utf-8")
    fm, body, pi = parse_frontmatter(text, rel)
    issues += pi
    if not fm:
        return {}, issues
    for f in REQUIRED:
        if fm.get(f) in (None, ""):
            issues.append(Issue(rel, "schema", f"Missing required field '{f}'."))
    if fm.get("intake_id") and fm["intake_id"] != path.stem:
        issues.append(Issue(rel, "identity", f"intake_id '{fm['intake_id']}' != filename '{path.stem}'."))
    status, sync = fm.get("status"), fm.get("sync_state")
    legacy = fm.get("legacy_import") is True
    if status is not None and status not in VALID_STATUSES:
        issues.append(Issue(rel, "enum", f"Invalid status '{status}'."))
    if sync not in (None, "") and sync not in VALID_SYNC:
        issues.append(Issue(rel, "enum", f"Invalid sync_state '{sync}'."))
    for f in ("created_at_utc", "notion_last_edited_time"):
        if fm.get(f) and not ISO_UTC.match(str(fm[f])):
            issues.append(Issue(rel, "timestamp", f"{f} '{fm[f]}' must be YYYY-MM-DDTHH:MM:SSZ."))
    ref = str(fm.get("target_ref") or "")
    if ref and not SHA40.match(ref):
        issues.append(Issue(rel, "citation", f"target_ref '{ref}' must be a 40-char lowercase hex SHA."))
    if status in VERIFIED_PLUS:
        if not SHA40.match(ref):
            issues.append(Issue(rel, "lifecycle_gate", f"Status '{status}' needs a 40-char target_ref."))
        if not legacy and not CITATION.search(section(body, "Live Repository Verification")):
            issues.append(Issue(rel, "lifecycle_gate", f"Status '{status}' needs a [path#L..] citation in "
                                "'## Live Repository Verification' (or set legacy_import: true for Notion backfill)."))
    if status in TERMINAL:
        r = fm.get("human_ruling")
        if not isinstance(r, dict) or not r.get("decision"):
            issues.append(Issue(rel, "terminal_gate", f"'{status}' needs human_ruling.decision."))
        elif not legacy and not r.get("ruled_at_utc"):
            issues.append(Issue(rel, "terminal_gate", f"'{status}' needs human_ruling.ruled_at_utc."))
    if fm.get("duplicate_of") and sync != "conflict_quarantine":
        issues.append(Issue(rel, "quarantine_gate", "duplicate_of is set, so sync_state must be conflict_quarantine."))
    if base:
        issues += git_transitions(rel, text, fm, base, repo)
    return fm, issues


def parse_index(path: Path, repo: Path):
    rel = path.relative_to(repo).as_posix()
    if not path.exists():
        return {}, [Issue(rel, "index", "intake/INDEX.md not found.")]
    rows, issues, headers = {}, [], []
    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s.startswith("|"):
            continue
        cells = [c.strip().strip("`") for c in s.strip("|").split("|")]
        if not headers:
            headers = [re.sub(r"[^a-z0-9]+", "_", h.lower()).strip("_") for h in cells]
            continue
        if all(set(c) <= set("-: ") for c in cells):
            continue
        if len(cells) != len(headers):
            issues.append(Issue(rel, "index", f"Column count mismatch: {s[:60]}"))
            continue
        row = dict(zip(headers, cells))
        n = norm_id(row.get("intake_id", ""))
        if n is None:
            continue
        if n in rows:
            issues.append(Issue(rel, "index", f"Duplicate Intake ID {n} in INDEX.md."))
        rows[n] = row
    return rows, issues


def index_consistency(rows_meta, index_rows, idx_rel, changed, row_rel):
    out: list[Issue] = []
    for n, fm in rows_meta.items():
        row = index_rows.get(n)
        if row is None:
            out.append(Issue(idx_rel, "index_sync", f"INTAKE-{n} has a row file but is missing from INDEX.md."))
            continue
        diffs = []
        if row.get("status") and row["status"] != str(fm.get("status") or ""):
            diffs.append(f"status row='{fm.get('status')}' index='{row['status']}'")
        head = next((row[k] for k in row if k.startswith("head_sha")), "")
        if SHA40.match(head) and fm.get("target_ref") and head != fm["target_ref"]:
            diffs.append(f"head SHA row='{fm['target_ref'][:8]}' index='{head[:8]}'")
        for col in ("sync_state", "target_repo"):
            if row.get(col) and row[col] != str(fm.get(col) or ""):
                diffs.append(f"{col} row='{fm.get(col)}' index='{row[col]}'")
        for d in diffs:
            out.append(Issue(idx_rel, "index_sync", f"INTAKE-{n}: {d}"))
        if diffs and changed and row_rel[n] in changed and idx_rel not in changed:
            out.append(Issue(idx_rel, "atomic_index_commit",
                             f"{row_rel[n]} changed but INDEX.md did not in the same diff."))
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description="Validate Nexus intake rows and INDEX.md.")
    ap.add_argument("--root", type=Path, default=Path("."))
    ap.add_argument("--base-ref", default=None, help="e.g. origin/main; enables git transition checks")
    a = ap.parse_args()
    repo = a.root.resolve()
    rows_dir, idx_path = repo / "intake" / "rows", repo / "intake" / "INDEX.md"
    issues: list[Issue] = []
    changed: set[str] = set()
    if a.base_ref:
        changed, err = changed_files(repo, a.base_ref)
        if err:
            issues.append(err)
    meta, row_rel = {}, {}
    files = sorted(rows_dir.glob("*.md")) if rows_dir.exists() else []
    for f in files:
        fm, iss = validate_row(f, repo, a.base_ref)
        issues += iss
        n = norm_id(fm.get("intake_id", "")) if fm else None
        if n:
            if n in meta:
                issues.append(Issue(f.relative_to(repo).as_posix(), "identity", f"Duplicate row for INTAKE-{n}."))
            meta[n], row_rel[n] = fm, f.relative_to(repo).as_posix()
    index_rows, ii = parse_index(idx_path, repo)
    issues += ii
    issues += index_consistency(meta, index_rows, "intake/INDEX.md", changed, row_rel)
    if issues:
        for i in issues:
            print(f"[FAIL] {i.file} ({i.rule}): {i.message}", file=sys.stderr)
        print(f"\nValidation failed: {len(issues)} issue(s).", file=sys.stderr)
        return 1
    note = "" if files else " (no intake/rows/ files yet; INDEX.md parsed only)"
    print(f"Validation passed{note}: {len(meta)} row file(s), {len(index_rows)} INDEX.md row(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
