# PLAYBOOK

All outputs go to `PROJECT_ROOT` (the parent folder of `ai-project-maker/`). Never write inside `ai-project-maker/`. Paths like `docs/...` mean `PROJECT_ROOT/docs/...`.

## Phase 1: Company Document Creation

Goal: a full company-grade document set for the idea, in `PROJECT_ROOT/docs/`.

1. **Intake.** Read `ai-project-maker/IDEA.md`. Save a copy as `docs/00-idea.md`. Summarize the idea back in 5 lines. Ask only blocking questions (market, budget, regulated domain, target platforms). Offer a recommended default for each.
2. **Create `docs/INDEX.md`, `DECISIONS.md`, `OPEN_QUESTIONS.md`, `CHANGELOG.md`, `ASSUMPTIONS.md`.**
3. **Work team by team** in this order (see `TEAMS.md` for each team's duties): Owner → MD → CEO → Business Analyst → Product Manager → CTO → UI/UX → Legal/Compliance → CA/Accountant/Finance → Security → Architecture (CTO + Backend + Frontend + DevOps) → QA → Project Manager → HR/Admin/Procurement → Marketing/Sales/Telecall → Support/Service/Customer Success → Data & Analytics → Customer view.
4. **After each team:** write its documents, update `docs/INDEX.md`, note decisions, then run a short consistency check against earlier documents.
5. **Product type.** Decide which of SaaS / web app / mobile app / website / API apply; ask the user to confirm.
6. **Suggestions package** (`docs/brand/`, `docs/design/`, `docs/tech/`): brand name options, positioning, voice, logo direction, colors, typography, design system, recommended tech stack with reasons, and the skills/tools needed.
7. **Final review.** Run the `QUALITY_BAR.md` checklist. List all documents in a table. Tell the user: **"Open ai-project-maker/BRAND-DESIGN-TECH.md and give me one of the two prompts."**

## Phase 2: Customize and Workflow

- **Custom mode (Prompt A):** parse `CUSTOM_START…CUSTOM_END` from `ai-project-maker/BRAND-DESIGN-TECH.md` and save a copy as `docs/00-custom-details.md`; propagate every given detail into all affected docs; keep earlier suggestions for `?`; flag conflicts; log in `CHANGELOG.md` and `DECISIONS.md`.
- **Suggested mode (Prompt B):** lock suggestions as final; fix gaps.
- **Both modes:** create `docs/workflow/WORKFLOW.md` using `ai-project-maker/templates/WORKFLOW.template.md` as the exact structure. Each phase has: goal, steps (ID, owner team, inputs, actions, outputs, acceptance criteria, status checkbox), and its own **self-contained, copy-ready prompt in a fenced `text` code block**, so the user can paste one phase at a time exactly like the idea prompt. Never create a single prompt that builds the whole project.
- Finish by telling the user: **"Open docs/workflow/WORKFLOW.md, copy the Phase 0 prompt and give it to me. Do one phase at a time."**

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

Split a phase into more phases if it is too large for one agent session (for example, Phase 2 per major feature group).

## Phase 3: Build and Launch

Execute only the phase whose prompt the user pasted. Follow that phase in `docs/workflow/WORKFLOW.md` step by step. After each step: run tests, tick the checkbox, update `docs/CHANGELOG.md`. When the phase is done, mark it in the Progress table, report results with evidence, and tell the user to paste the next phase prompt. Do not start the next phase yourself.

Stop and ask the user only for blockers needing their credentials, payments, legal identity, or domain decisions. The last phase ends with `docs/launch/LAUNCH_REPORT.md` containing evidence for each acceptance criterion, deploy instructions, and the manual go-live actions left for the user.
