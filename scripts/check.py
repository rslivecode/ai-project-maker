#!/usr/bin/env python3
"""Consistency checks for the ai-project-maker repository.

Run from the repository root:  python scripts/check.py
Exits with code 1 and prints every problem if a check fails.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOL = "ai-project-maker"
SKIP_DIRS = {".git", "node_modules", "sandbox"}
errors: list[str] = []


def err(msg: str) -> None:
    errors.append(msg)


def md_files() -> list[Path]:
    return sorted(
        p for p in ROOT.rglob("*.md")
        if not any(part in SKIP_DIRS for part in p.relative_to(ROOT).parts)
    )


def read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def strip_fences(text: str) -> str:
    """Remove fenced code blocks (``` or ````), handling nesting by fence length."""
    out, fence = [], None
    for line in text.splitlines():
        m = re.match(r"^\s*(`{3,}|~{3,})", line)
        if m:
            marker = m.group(1)
            if fence is None:
                fence = marker
                continue
            if marker[0] == fence[0] and len(marker) >= len(fence) and line.strip() == marker:
                fence = None
                continue
        if fence is None:
            out.append(line)
    return "\n".join(out)


def table_rows(text: str, first_col: str) -> list[list[str]]:
    rows = []
    for line in text.splitlines():
        if line.startswith("|") and re.match(rf"^\|\s*{first_col}\s*\|", line):
            rows.append([c.strip() for c in line.strip().strip("|").split("|")])
    return rows


# 1. Relative links resolve -------------------------------------------------
LINK = re.compile(r"\]\(([^)\s]+)\)")
for f in md_files():
    body = strip_fences(f.read_text(encoding="utf-8"))
    body = re.sub(r"`[^`\n]*`", "", body)  # ignore inline code
    for target in LINK.findall(body):
        if re.match(r"^(https?:|mailto:|#|file:)", target):
            continue
        path = target.split("#", 1)[0]
        if path and not (f.parent / path).resolve().exists():
            err(f"{f.relative_to(ROOT)}: broken link -> {target}")

# 2. Every `ai-project-maker/...` path mentioned anywhere exists -------------
PATH_REF = re.compile(rf"{TOOL}/([A-Za-z0-9_./-]+)")
for f in md_files():
    if f.name == "CHANGELOG.md" and f.parent == ROOT:
        continue
    for ref in PATH_REF.findall(f.read_text(encoding="utf-8")):
        ref = ref.rstrip(".,:;)")
        if ref.endswith(".git") or ref.startswith("actions/") or "{{" in ref:
            continue
        if ref and not (ROOT / ref).exists():
            err(f"{f.relative_to(ROOT)}: missing referenced path {TOOL}/{ref}")

# 3. Document catalogue consistency -----------------------------------------
docs_text = read("agent/DOCUMENTS.md")
doc_rows = table_rows(docs_text, r"D\d\d")
doc_ids = [r[0] for r in doc_rows]
if len(doc_ids) != len(set(doc_ids)):
    err("agent/DOCUMENTS.md: duplicate document IDs")
expected = [f"D{i:02d}" for i in range(1, len(doc_ids) + 1)]
if doc_ids != expected:
    err("agent/DOCUMENTS.md: document IDs are not sequential D01..Dnn")

teams_rows = [r for r in table_rows(read("agent/TEAMS.md"), r"[^|-][^|]*")
              if r[0] != "Team"]
owner_of: dict[str, list[str]] = {}
for r in teams_rows:
    for d in re.findall(r"D\d\d", r[2] if len(r) > 2 else ""):
        owner_of.setdefault(d, []).append(r[0])
for d in doc_ids:
    owners = owner_of.get(d, [])
    if len(owners) != 1:
        err(f"agent/TEAMS.md: {d} must have exactly one owner team, found {owners or 'none'}")
for d in owner_of:
    if d not in doc_ids:
        err(f"agent/TEAMS.md: {d} is not defined in agent/DOCUMENTS.md")

team_names = {r[0] for r in teams_rows}
for r in doc_rows:
    if len(r) < 7:
        err(f"agent/DOCUMENTS.md: row {r[0]} has too few columns")
        continue
    if r[3] not in team_names:
        err(f"agent/DOCUMENTS.md: {r[0]} owner '{r[3]}' is not a team in agent/TEAMS.md")
    elif owner_of.get(r[0]) != [r[3]]:
        err(f"agent/DOCUMENTS.md: {r[0]} owner '{r[3]}' does not match agent/TEAMS.md")
    if r[5] not in {"L", "S", "E"}:
        err(f"agent/DOCUMENTS.md: {r[0]} has invalid profile '{r[5]}'")

playbook = read("agent/PLAYBOOK.md")
substage_section = playbook.split("### Sub-stages and team order", 1)[-1].split("###", 1)[0]
in_playbook = set(re.findall(r"D\d\d", substage_section))
for d in doc_ids:
    if d != "D48" and d not in in_playbook:
        err(f"agent/PLAYBOOK.md: {d} is not assigned to any Stage 1 sub-stage")

# 4. Counts in README and PROFILES match the tables --------------------------
readme = read("README.md")
m = re.search(r"\*\*(\d+) teams", readme)
if not m or int(m.group(1)) != len(teams_rows):
    err(f"README.md: team count should be {len(teams_rows)}")
m = re.search(r"\*\*(\d+) documents", readme)
if not m or int(m.group(1)) != len(doc_ids):
    err(f"README.md: document count should be {len(doc_ids)}")

profiles = {"L": 0, "S": 0, "E": 0}
for r in doc_rows:
    if len(r) >= 6 and r[5] in profiles:
        profiles[r[5]] += 1
counts = {
    "Lean": profiles["L"],
    "Standard": profiles["L"] + profiles["S"],
    "Enterprise": profiles["L"] + profiles["S"] + profiles["E"],
}
prof_text = read("agent/PROFILES.md")
for name, n in counts.items():
    if not re.search(rf"\*\*{name}\*\*\s*\|[^|]*\|\s*{n}\s*\|", prof_text):
        err(f"agent/PROFILES.md: {name} document count should be {n}")
    if not re.search(rf"{name} \({n}", readme):
        err(f"README.md: {name} document count should be {n}")

# 5. Stale terms ------------------------------------------------------------
STALE = [
    "step pages",
    f"{TOOL}/AGENTS.md",
    f"{TOOL}/IDEA.md",
    f"{TOOL}/BRAND-DESIGN-TECH.md",
]
for f in md_files():
    if f.name == "CHANGELOG.md" and f.parent == ROOT:
        continue
    text = f.read_text(encoding="utf-8")
    for term in STALE:
        if term in text:
            err(f"{f.relative_to(ROOT)}: stale term '{term}'")

# 6. VERSION matches latest CHANGELOG release --------------------------------
version = read("VERSION").strip()
m = re.search(r"^## \[(\d+\.\d+\.\d+)\]", read("CHANGELOG.md"), re.M)
if not m or m.group(1) != version:
    err(f"CHANGELOG.md: latest release should be [{version}] to match VERSION")

# ---------------------------------------------------------------------------
if errors:
    print(f"check.py: {len(errors)} problem(s) found")
    for e in errors:
        print(f"  - {e}")
    sys.exit(1)
print(f"check.py: OK ({len(md_files())} Markdown files, {len(doc_ids)} documents, {len(teams_rows)} teams)")
