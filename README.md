# AI Project Maker

[![CI](https://github.com/rslivecode/ai-project-maker/actions/workflows/ci.yml/badge.svg)](https://github.com/rslivecode/ai-project-maker/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

> Turn a **software business idea** into a **complete business plan** and then a **production-ready product** (SaaS, web app, mobile app, website, API), built by an AI coding agent that works like a full company.

No install. No server. Just Markdown files and an AI coding agent (Claude Code, Antigravity, Cursor, Gemini CLI, Codex, Copilot Agent, etc.).

## Requirements

- An AI coding agent that can **read and write files** in a folder and **run terminal commands**. **Web search** is strongly recommended (without it, market facts are marked as unverified assumptions).
- For Stage 3 (build): `git`, and the runtimes your chosen stack needs (for example Node.js or Python). The agent tells you what to install in build Phase 0.
- Accounts you will need at launch (hosting, domain, payments, email) are listed by the agent; it never creates paid resources without asking.

## Setup (2 minutes)

1. Create a folder for your project, for example `my-project/`.
2. Put this repository inside it as `my-project/ai-project-maker/`:
   - **git:** `cd my-project && git clone https://github.com/rslivecode/ai-project-maker.git`
   - **ZIP:** Code → Download ZIP, unzip into `my-project/`, then **rename `ai-project-maker-main` to `ai-project-maker`**.
3. Open **`my-project/`** (not `ai-project-maker/`) in your AI agent.

```text
my-project/                     <- PROJECT_ROOT (open this folder in your AI agent)
├── ai-project-maker/           <- this tool (read-only; never modified, never committed)
├── docs/                       <- all business documents + workflow/WORKFLOW.md (generated)
├── AGENTS.md                   <- project rules for future agent sessions (generated)
├── app/, web/, api/, mobile/   <- your product code (generated)
└── ...
```

> [!NOTE]
> **Git:** your project gets its own git repository in build Phase 0, and `ai-project-maker/` is added to its `.gitignore`, so the two repositories never mix. Update the tool any time with `git pull` inside `ai-project-maker/`.

## How it works

```mermaid
flowchart LR
  A["Stage 1A-1F: paste prompts from prompts/1-DOCUMENTS.md"] --> B["Agent acts as every team and writes the documents"]
  B --> C["Stage 2: Prompt A or B from prompts/2-BRAND-DESIGN-TECH.md"]
  C --> D["Agent creates docs/workflow/WORKFLOW.md with one prompt per phase"]
  D --> E["Stage 3: paste Phase 0, then Phase 1, and so on"]
  E --> F["Production-ready product"]
```

| Stage | You do | The agent does |
|---|---|---|
| **1 Documents** (1A–1F) | Paste the Stage 1A prompt with your idea filled in, answer a few questions, then paste 1B…1F when told | Acts as each team and writes the documents for your profile into `docs/` |
| **2 Customize** | Paste **Prompt A** (you have your own brand, design or tech) or **Prompt B** (use the agent's suggestions) | Locks brand, design and stack; writes `docs/workflow/WORKFLOW.md` with one copy-ready prompt per build phase |
| **3 Build** | Paste one phase prompt at a time from `docs/workflow/WORKFLOW.md` | Builds, tests and deploys to staging each phase; asks before anything costly or irreversible; ends with a launch report |

The agent always tells you exactly which prompt to paste next.

## Prompts for any time

| Prompt | Use when |
|---|---|
| [`prompts/RESUME.md`](prompts/RESUME.md) | The agent stopped halfway, or you're not sure where you left off |
| [`prompts/CHANGE-REQUEST.md`](prompts/CHANGE-REQUEST.md) | You want to change scope, pricing, brand, tech stack or profile; build progress is kept |
| [`prompts/NEW-FEATURE.md`](prompts/NEW-FEATURE.md) | You want to add a feature during or after the build |

## What you get

- **Profiles:** Lean (22 documents, solo/MVP), Standard (43), Enterprise (48). The agent recommends one; see [`agent/PROFILES.md`](agent/PROFILES.md).
- **30 teams:** Owner, MD, CEO, CTO, Project Manager, Product Manager, Business Analyst, UI/UX, Frontend, Backend, DevOps, Security, QA, CA, Accountant, Finance, Legal, Compliance, HR, Admin, Procurement, Marketing, Sales, Telecaller, Service, Support, Customer Success, Customer, Data & Analytics, Billing Operations. See [`agent/TEAMS.md`](agent/TEAMS.md).
- **48 documents:** business case, financial plan, legal plan, BRD, PRD, SRS, UX/UI, architecture, database, API, security, DevOps, test plan, backlog, marketing, sales, support, billing operations, launch plan and more, with traceable requirement IDs. See [`agent/DOCUMENTS.md`](agent/DOCUMENTS.md).
- **Working product:** code, tests, CI/CD, staging and production deployment, monitoring, and a launch report with evidence, checked against a measurable [quality bar](agent/QUALITY_BAR.md).
- **Example output:** see [`examples/sample-lean-saas/`](examples/sample-lean-saas/README.md).

## What to expect

- **Sessions:** about 6 sessions for Stage 1, 1 for Stage 2, and roughly 11–20 for Stage 3 depending on product size.
- **Cost:** you pay only for your AI agent usage and any services you approve (hosting, domain, etc.). Larger profiles and products use more tokens.
- **Your time:** answering questions, reviewing documents, providing accounts and approving deploys.

## Limitations

- Legal, tax, financial, HR and telecalling documents are **drafts**. Review them with licensed professionals before use.
- Output quality depends on the AI model and its tools. Without web search, market data is unverified.
- The agent cannot sign contracts, register companies, pay for services or verify your identity; those steps are listed for you in the launch report.

## Troubleshooting

| Problem | Fix |
|---|---|
| Agent says it is inside the tool folder | You opened `ai-project-maker/`. Open its parent (`my-project/`) instead. |
| Agent cannot find `ai-project-maker/agent/RULES.md` | The folder name is different (ZIP downloads are named `ai-project-maker-main`). Rename it to `ai-project-maker`. |
| Agent stopped halfway or the session closed | Paste [`prompts/RESUME.md`](prompts/RESUME.md). |
| Agent tried to do several stages at once | Stop it and paste only the prompt it should be on; `docs/STATUS.md` shows where you are. |
| Git warns about an "embedded repository" | Add `/ai-project-maker/` to `my-project/.gitignore` and run `git rm --cached ai-project-maker`. |
| Want to change brand or stack after Stage 2 | Use [`prompts/CHANGE-REQUEST.md`](prompts/CHANGE-REQUEST.md), not Stage 2 again. |

## FAQ

**Can I use it for several projects?** Yes. Put a copy (or clone) inside each project folder.

**Do I need to know how to code?** No, but being able to follow terminal instructions helps in Stage 3.

**Who owns the output?** You do. The MIT license covers this tool, not the documents and code it generates for you.

**Does it work with my agent?** Any agent that can read and write files and run commands. Build Phase 0 creates `AGENTS.md`, `CLAUDE.md` and `GEMINI.md` in your project so most agents load the rules automatically in new sessions.

## Repository contents

| Path | Purpose |
|---|---|
| `prompts/` | Everything you copy and paste: Stage 1, Stage 2, resume, change request, new feature |
| `agent/` | The agent's operating manual: rules, playbook, profiles, teams, documents, quality bar, industry add-ons |
| `templates/` | Structures for generated files: workflow, document header, index, status, decisions, launch report, etc. |
| `examples/` | Abridged sample output |
| `AGENTS.md`, `CLAUDE.md`, `GEMINI.md` | Guide for maintainers and AI agents editing this repository |
| `scripts/`, `.github/` | Consistency checks and CI |

## Contributing

PRs welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) and [TESTING.md](TESTING.md). Changes are listed in [CHANGELOG.md](CHANGELOG.md). Licensed under [MIT](LICENSE).
