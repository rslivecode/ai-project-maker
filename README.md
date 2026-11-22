# AI Project Maker

> Turn a **software business idea** into a **complete business plan** and then a **production-ready product** (SaaS, web app, mobile app, website, API), built by an AI coding agent that works like a full company.

No install. No server. No code to run. Just Markdown files and an AI agent (Claude Code, Antigravity, Cursor, Gemini CLI, Codex, Copilot Agent, etc.).

## Folder rule

This repository contains **only the tool**: instructions, prompts and templates. Everything created for your business lives **outside** it, in your own project folder:

```text
my-project/                     <- PROJECT_ROOT (open this folder in your AI agent)
├── ai-project-maker/           <- this repository (never modified by the agent)
├── docs/                       <- all business documents and workflow/WORKFLOW.md (generated)
├── app/, web/, api/, mobile/   <- your product code (generated)
└── ...                         <- all your other project files
```

## How it works

```mermaid
flowchart LR
  A[Write idea in IDEA.md] --> B[Agent acts as every team and writes all documents]
  B --> C[Agent tells you to open BRAND-DESIGN-TECH.md]
  C --> D[Give Prompt A or Prompt B]
  D --> E[Agent creates WORKFLOW.md with one prompt per phase]
  E --> F[Give Phase 0 prompt, then Phase 1, and so on]
  F --> G[Production-ready product]
```

## Quick start

1. **Download** this repository (Code → Download ZIP, or `git clone`).
2. **Place** the folder inside your project directory: `my-project/ai-project-maker/`. Open `my-project/` in your AI agent.
3. **Idea:** open [`IDEA.md`](IDEA.md), fill in your idea, and give the ready-made prompt in it to your agent.
4. The agent asks questions where a real decision is needed and writes professional documents for every team into `my-project/docs/`. When done, it tells you to open `BRAND-DESIGN-TECH.md`.
5. **Brand, design, tech stack, skills:** open [`BRAND-DESIGN-TECH.md`](BRAND-DESIGN-TECH.md) and give the agent **one** of the two prompts:
   - **Prompt A:** you have your own brand, design, tech stack, skills, etc. Fill in the details and the agent updates them everywhere.
   - **Prompt B:** you have none. The agent's suggestions become final.
6. The agent creates a phase-wise workflow (`docs/workflow/WORKFLOW.md`) in your project folder. Every phase in it has its own ready-to-copy prompt.
7. **Build, one phase at a time:** open `docs/workflow/WORKFLOW.md`, copy the Phase 0 prompt and paste it to the agent. When it finishes, copy the Phase 1 prompt, and so on. After the last phase the product is production-ready.

## What the agent produces

- **30 teams:** Owner, MD, CEO, CTO, Project Manager, Product Manager, Business Analyst, UI/UX, Frontend, Backend, DevOps, Security, QA, CA, Accountant, Finance, Legal, Compliance, HR, Admin, Procurement, Marketing, Sales, Telecaller, Service, Support, Customer Success, Customer, Data & Analytics, Billing Operations. See [`agent/TEAMS.md`](agent/TEAMS.md).
- **48 documents:** business case, financial plan, legal plan, BRD, PRD, SRS, UX/UI, architecture, database, API, security, DevOps, test plan, backlog, marketing, sales and telecall scripts, support, billing operations, and more. See [`agent/DOCUMENTS.md`](agent/DOCUMENTS.md).
- **Working product:** code, tests, CI/CD, deployment, monitoring and a launch checklist.

## Repository contents

| Path | Purpose |
|---|---|
| `IDEA.md` | Idea form with the ready prompt |
| `BRAND-DESIGN-TECH.md` | Two ready prompts to customize or confirm brand, design, tech stack, skills |
| `AGENTS.md`, `CLAUDE.md`, `GEMINI.md` | Entry points that AI agents read automatically |
| `agent/` | The agent's operating manual: playbook, teams, documents, quality bar |
| `templates/` | Workflow template (phase-wise prompts) |

## Tips

- Answer the agent's questions briefly. It recommends a default for each, so you can just accept.
- `docs/` in your project is the single source of truth. Run `BRAND-DESIGN-TECH.md` again any time to change brand or tech; the agent updates every affected file.
- Review legal, tax and financial documents with a licensed professional before launch. The agent drafts; it is not a lawyer or accountant.

## Contributing

PRs welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). Licensed under [MIT](LICENSE).
