# Workflow: Nudgely

Automatic, polite payment reminders and a "who owes me" dashboard for freelancers.

- Profile: Lean
- Product types: SaaS web app (responsive)
- Brand: Nudgely, friendly and professional (docs/brand/)
- Design system: Tailwind-based tokens, 12 core components (docs/design/)
- Tech stack: Next.js + TypeScript, PostgreSQL, Stripe or Razorpay in test mode, transactional email provider (docs/tech/)
- Code layout: `app/` (Next.js), `prisma/`, `tests/`, `infra/`
- Target market and compliance: India first; DPDP Act, GST invoicing rules (docs/legal/)
- Generated with ai-project-maker 2.0.0

## How to use this workflow

1. Copy the prompt of **Phase 0** (the code block under it) and paste it to your AI agent.
2. Wait until the agent finishes the phase and reports its results.
3. Copy the prompt of the next phase and paste it. Repeat until the last phase is done.

Never paste more than one phase at a time. Do not skip phases. If the agent stops halfway, paste the prompt in ai-project-maker/prompts/RESUME.md.

## Progress

| Phase | Name | Status |
|---|---|---|
| 0 | Project setup | [ ] |
| 1 | Foundations | [ ] |
| 2 | Core features: invoices and reminders | [ ] |
| ... | (abridged) | [ ] |

## Phase 0: Project setup

Goal: an empty but deployable project with CI, quality tooling and a staging environment.

Steps:

- [ ] **0.1 Repository**: DevOps; inputs docs/devops/27-devops.md; `git init`, `.gitignore` excluding `/ai-project-maker/`, `.env.example`; acceptance: `git status` clean, tool folder ignored.
- [ ] **0.2 Agent files**: Project Manager; inputs ai-project-maker/templates/PROJECT_AGENTS.template.md; create `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`; acceptance: commands table filled.
- [ ] **0.3 Tooling**: Frontend Developer; Next.js + TypeScript scaffold, ESLint, Prettier, Vitest, Playwright; acceptance: `npm run lint`, `npm test`, `npm run build` pass.
- [ ] **0.4 CI and staging**: DevOps; GitHub Actions running lint, test and build; staging deploy of a hello-world page; acceptance: CI green, staging URL returns 200.

**Prompt (copy and paste to your AI agent):**

```text
You are the AI Project Maker agent building Nudgely. Read ai-project-maker/agent/RULES.md first and follow it strictly (if the tool folder has another name, use that). PROJECT_ROOT is the parent folder of ai-project-maker/. Never create or change files inside ai-project-maker/.

Read docs/INDEX.md, docs/DECISIONS.md and docs/workflow/WORKFLOW.md. Also read: docs/tech/20-tech-strategy.md, docs/tech/21-architecture.md, docs/devops/27-devops.md.

Execute Phase 0 only: Project setup.
1. Check first: PROJECT_ROOT has no conflicting existing code (if it does, list it and ask me). If it fails, stop and tell me.
2. Work on branch phase/00-project-setup. For each unticked step of Phase 0: implement it in PROJECT_ROOT (app/, prisma/, tests/, infra/), write and run tests, verify its acceptance criteria, tick its checkbox, append to docs/CHANGELOG.md and commit.
3. Set up the staging deploy pipeline and deploy a hello-world build.
4. Run the build checklist in ai-project-maker/agent/QUALITY_BAR.md for everything this phase touched and record the evidence.
Follow the approval gates in RULES.md. Never commit secrets; maintain .env.example. If I must provide a secret, tell me which variable to put in my local .env; never ask me to paste it in the chat.
If something is missing or conflicting, use the documented default, log it in docs/DECISIONS.md and continue. Ask me only for approval gates, credentials, payments, legal identity, or domain and account actions you cannot do.
Do not start any other phase.

When Phase 0 is complete: merge the branch, tick it in the Progress table, report what was built and the evidence, and tell me exactly: "Copy the Phase 1 prompt from docs/workflow/WORKFLOW.md and give it to me."
```

## Phase 1: Foundations

(Abridged in this example.)
