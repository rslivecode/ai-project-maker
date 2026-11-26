# Changelog

All notable changes to this project are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses [Semantic Versioning](https://semver.org/).

## [2.0.0] - 2026-11-26

### Breaking

- Runtime rules moved from `AGENTS.md` to `agent/RULES.md`. The root `AGENTS.md` is now the maintainer guide, so working on this repository is no longer blocked by the runtime rules.
- `IDEA.md` moved to `prompts/1-DOCUMENTS.md`; `BRAND-DESIGN-TECH.md` moved to `prompts/2-BRAND-DESIGN-TECH.md`. Users no longer edit files inside the tool folder: the idea form and custom details are filled in inside the prompt (or in a file in the project folder).
- Tool steps are now called **Stages** (1A–1F, 2, 3); **Phase** is used only for build phases in `WORKFLOW.md`.

### Added

- Stage 1 split into six sub-stages (1A–1F), each with its own prompt, so each fits in one agent session.
- `docs/STATUS.md` progress tracker and lifecycle prompts: `prompts/RESUME.md`, `prompts/CHANGE-REQUEST.md`, `prompts/NEW-FEATURE.md`.
- Profiles (Lean, Standard, Enterprise) in `agent/PROFILES.md`, with a profile column in `agent/DOCUMENTS.md`.
- Owner and sub-stage columns in `agent/DOCUMENTS.md`; requirement ID scheme (`BR-`, `FEAT-`, `US-`, `FR-`, `NFR-`, `TC-`, ...) for traceability.
- Templates: document header, INDEX, STATUS, DECISIONS, ASSUMPTIONS, OPEN_QUESTIONS, CHANGELOG, LAUNCH_REPORT, PROJECT_AGENTS; placeholder glossary in the workflow template.
- Build Phase 0 now creates `PROJECT_ROOT/AGENTS.md`, `CLAUDE.md` and `GEMINI.md` so new sessions load the project rules automatically, and adds the tool folder to the project's `.gitignore`.
- Safety rules: approval gates for costly or irreversible actions, never asking for secrets in chat, branch-per-phase and commit-per-step, citation format, wider professional-review disclaimer (HR, Telecall, Billing).
- Measurable quality bar (coverage, vulnerabilities, accessibility, Lighthouse, Core Web Vitals, API latency) with evidence required.
- Industry add-ons (`agent/addons/`: fintech, healthtech), an example output (`examples/sample-lean-saas/`), `TESTING.md`.
- CI: markdownlint and `scripts/check.py` consistency checks; `.gitattributes`; YAML issue forms.
- README: requirements, ZIP rename step, git guidance, what to expect, limitations, troubleshooting and FAQ.

### Changed

- Every document now has exactly one owner team (D04, D30, D46, D47 and D48 were unowned; D14 Brand moved to Marketer).
- Team order fixed: Billing Operations is included, and the customer voice (D44) now feeds the PRD instead of coming last.
- Build phases: a staging pipeline from Phase 0, staging deploy and smoke test in every phase, each phase checks the previous one first, and Phase 9 ships real go-to-market assets instead of rewriting documents.
- Intake asks all blocking questions in one numbered list with defaults.
- Prompts are thin and point to `agent/PLAYBOOK.md`; handoff messages are defined in one table.

### Fixed

- ZIP downloads (`ai-project-maker-main/`) now work: rename step in the README plus a folder-name fallback in the rules.
- Removed stale references to "step pages" and to a missing `agent/addons/` folder.

## [1.0.0] - 2026-11-25

### Added

- Initial release: idea prompt, 30 teams, 48 documents, phase-wise workflow template.
