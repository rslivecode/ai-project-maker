# PROJECT_AGENTS Template

In build Phase 0 the agent creates `PROJECT_ROOT/AGENTS.md` from this template, plus `PROJECT_ROOT/CLAUDE.md` and `PROJECT_ROOT/GEMINI.md` that each contain only: `Read and follow [AGENTS.md](AGENTS.md).` Most AI agents load these files automatically from the folder you open, so every new session starts with the project rules.

---

````markdown
# AGENTS.md: {{PROJECT_NAME}}

This project is built with AI Project Maker. Before any work:

1. Read `{{TOOL_DIR}}/agent/RULES.md` and follow it strictly. Never create or change files inside `{{TOOL_DIR}}/`.
2. Read `docs/INDEX.md`, `docs/DECISIONS.md` and `docs/workflow/WORKFLOW.md`.
3. Do only the stage or phase whose prompt the user pasted. If unsure where we are, follow `{{TOOL_DIR}}/prompts/RESUME.md`.

## Project facts

- Product: {{ONE_LINE_DESCRIPTION}}
- Stack: {{TECH_STACK}}
- Code layout: {{CODE_LAYOUT}}

## Commands

| Task | Command |
|---|---|
| Install | {{INSTALL_CMD}} |
| Dev server | {{DEV_CMD}} |
| Lint / format / type check | {{LINT_CMD}} |
| Test | {{TEST_CMD}} |
| Build | {{BUILD_CMD}} |
| Deploy to staging | {{STAGING_CMD}} |

## Conventions

- Branch per phase: `phase/NN-short-name`; Conventional Commits; commit after every step.
- Secrets only in `.env` (never committed); keep `.env.example` current.
- {{PROJECT_SPECIFIC_CONVENTIONS}}
````
