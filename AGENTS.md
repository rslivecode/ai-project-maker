# AGENTS.md: Maintainer Guide for the `ai-project-maker` Repository

> [!IMPORTANT]
> **Running the tool for a project?** Do not follow this file. Read [`agent/RULES.md`](agent/RULES.md) instead. This file is for people and AI agents **maintaining this repository itself**. In this mode you may edit files here.

## What this repository is

A Markdown-only framework: prompts and an operating manual that make any AI coding agent act as a full company. It turns an idea into business documents (Stage 1), a locked brand, design and tech plan with a phase-wise build workflow (Stage 2), and a production-ready product (Stage 3). Nothing here is executed except `scripts/check.py` (CI consistency checks).

## File map

| Path | Role | Read by |
|---|---|---|
| `README.md` | User guide | Users |
| `prompts/` | Copy-ready prompts the user pastes (thin; logic lives in `agent/`) | Users |
| `agent/RULES.md` | Runtime rules for the agent (entry point) | Agent at runtime |
| `agent/PLAYBOOK.md` | Stages, sub-stages, build phases, lifecycle procedures, handoff messages | Agent |
| `agent/PROFILES.md`, `TEAMS.md`, `DOCUMENTS.md`, `QUALITY_BAR.md` | Sizing, roles, document catalogue and ID scheme, definition of done | Agent |
| `agent/addons/` | Industry add-ons | Agent |
| `templates/` | Structures for every generated shared file | Agent |
| `examples/` | Abridged reference output | Users, maintainers |
| `scripts/check.py` | Consistency checker run in CI | Maintainers, CI |

## Rules for changes

1. **One source of truth.** Rules live in `agent/`. Prompts only point to them; never copy rule text into prompts or the README.
2. **Keep the catalogue consistent.** Every `D##` in `agent/DOCUMENTS.md` has exactly one owner in `agent/TEAMS.md` and a sub-stage in `agent/PLAYBOOK.md`. The team and document counts in `README.md` and the profile counts in `agent/PROFILES.md` must match the tables.
3. **Terminology.** "Stage" = tool step (1A–1F, 2, 3). "Phase" = build phase in a generated `WORKFLOW.md`. Never mix them.
4. **Handoff messages** are defined only in the `agent/PLAYBOOK.md` table; prompts say "give the exact handoff message".
5. **Tool-agnostic.** Instructions must work in any agent (Claude Code, Antigravity, Gemini CLI, Codex, Cursor, Copilot). No vendor-only features.
6. **Beginner-friendly** wording in `README.md` and `prompts/`; professional, precise wording in `agent/`.
7. **Versioning.** Bump `VERSION` (SemVer) and add an entry to `CHANGELOG.md` for every user-visible change. Renaming or moving a file a prompt references is a major change.
8. **Verify before committing:** `python scripts/check.py` and `npx markdownlint-cli2 "**/*.md"` must pass. For behavior changes, run the flow on a sample idea as described in `TESTING.md`.
