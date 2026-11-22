# PLAYBOOK

## Phase 1 — Company Document Creation

Goal: a full company-grade document set for the idea, in `PROJECT_ROOT/docs/` (the parent folder of `ai-project-maker/`; never write inside `ai-project-maker/`).

1. **Intake.** Read `IDEA.md`. Summarize the idea back in 5 lines. Ask only blocking questions (market, budget, regulated domain, target platforms). Offer a recommended default for each.
2. **Create `docs/INDEX.md`, `DECISIONS.md`, `OPEN_QUESTIONS.md`, `CHANGELOG.md`, `ASSUMPTIONS.md`.**
3. **Work team by team** in this order (see `TEAMS.md` for each team's duties): Owner → MD → CEO → Business Analyst → Product Manager → CTO → UI/UX → Legal/Compliance → CA/Accountant/Finance → Security → Architecture (CTO + Backend + Frontend + DevOps) → QA → Project Manager → HR/Admin/Procurement → Marketing/Sales/Telecall → Support/Service/Customer Success → Data & Analytics → Customer view.
4. **After each team:** write its documents, update `docs/INDEX.md`, note decisions, then run a short consistency check against earlier documents.
5. **Product type.** Decide which of SaaS / web app / mobile app / website / API apply; ask user to confirm.
6. **Suggestions package** (`docs/brand/`, `docs/design/`, `docs/tech/`): brand name options, positioning, voice, logo direction, colors, typography, design system, recommended tech stack with reasons, and the skills/tools needed.
7. **Final review.** Run `QUALITY_BAR.md` checklist. List all documents in a table. Tell the user: **"Open ai-project-maker/BRAND-DESIGN-TECH.md and give me one of the two prompts."**

## Phase 2 — Customize and Workflow

- **Custom mode (Prompt A):** parse `CUSTOM_START…CUSTOM_END`; propagate every given detail into all affected docs; keep earlier suggestions for `?`; flag conflicts; log in `CHANGELOG.md` and `DECISIONS.md`.
- **Suggested mode (Prompt B):** lock suggestions as final; fix gaps.
- **Both modes:** create `docs/workflow/WORKFLOW.md` with phases (below), each step having: ID, owner team, inputs, actions, outputs, acceptance criteria, status checkbox. Then create `MASTER_BUILD_PROMPT.md` from `ai-project-maker/templates/MASTER_BUILD_PROMPT.template.md`, saved in `PROJECT_ROOT`.

### Standard build phases for the workflow

0. Project setup (repo, environments, tooling, CI skeleton, secrets handling)
1. Foundations (design system, auth, database schema and migrations, API skeleton)
2. Core features by priority from the backlog (vertical slices, tests per slice)
3. Billing, notifications, admin, support tooling
4. Web / mobile / website / API completion and integration
5. Security hardening and compliance controls
6. QA: unit, integration, E2E, performance, accessibility, security tests
7. DevOps: IaC, CI/CD, staging, monitoring, logging, alerts, backups, DR
8. Content, legal pages, SEO, analytics, onboarding
9. Go-to-market assets: marketing, sales and telecall scripts, support playbooks
10. Launch readiness review, go-live, post-launch monitoring

## Phase 3 — Build and Launch

Follow `docs/workflow/WORKFLOW.md` step by step. After each step: run tests, tick the checkbox, update `docs/CHANGELOG.md`. Stop and ask the user only for blockers needing their credentials, payments, legal identity, or domain decisions. Finish with `docs/launch/LAUNCH_REPORT.md` containing evidence for each acceptance criterion.
