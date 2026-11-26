# PLAYBOOK

All outputs go to `PROJECT_ROOT`. Never write inside `TOOL_DIR` (see [`RULES.md`](RULES.md)). Paths like `docs/...` mean `PROJECT_ROOT/docs/...`.

## Stage 1: Company Document Creation

Goal: a company-grade document set for the idea, sized by the chosen profile, in `docs/`. Stage 1 is split into six sub-stages so each fits in one agent session. Each sub-stage has its own prompt in `ai-project-maker/prompts/1-DOCUMENTS.md`.

### How every sub-stage works

1. Read `docs/STATUS.md`, `docs/INDEX.md`, `docs/DECISIONS.md` and the upstream documents the current teams depend on.
2. Work team by team in the order listed below. Skip documents marked N/A for the profile in `docs/STATUS.md`.
3. Write each document with the header and footer from `ai-project-maker/templates/DOC_HEADER.md`, using the ID scheme in `DOCUMENTS.md`.
4. After each document: tick it in `docs/STATUS.md`, update `docs/INDEX.md`, log decisions, assumptions and open questions.
5. After each team: run a short consistency check against earlier documents. Never contradict another team silently; record the conflict and its resolution in `docs/DECISIONS.md`.
6. End with a table of the documents written in this sub-stage and the exact handoff message.

### Sub-stages and team order

| Sub-stage | Teams in order (documents) |
|---|---|
| **1A Intake, Strategy and Finance** | Intake (below) → Owner (D01) → MD (D02) → CEO (D03, D04) → Finance (D05, D06) |
| **1B Product and Requirements** | Customer / Platform user (D44) → Product Manager (D08, D09) → Business Analyst (D07, D10, D11) → Product Manager (D31) |
| **1C Design and Technology** | UI/UX Designer (D12, D13) → Marketer (D14) → CTO (D20, D21, D26) → Frontend Developer (D22) → Backend Developer (D23, D24) → Security (D25) → DevOps (D27) → QA (D28, D29) → CTO with UI/UX and Marketer (D47 suggestions package) |
| **1D Legal, Compliance and Money Operations** | Legal (D15) → Compliance (D16) → CA (D17) → Accountant (D18) → Billing Operations (D19) |
| **1E Operations and Go-to-Market** | Project Manager (D30, D32, D33) → HR (D34) → Admin (D35) → Procurement (D36) → Marketer (D37, D38) → Salesman (D39) → Telecaller (D40) → Service man (D41) → Support (D42) → Customer Success (D43) → Data and Analytics (D45) → Project Manager with DevOps (D46) |
| **1F Consistency Review** | All teams: cross-document review and fixes (below) |

### 1A Intake (first part of sub-stage 1A)

1. Read the idea form from the user's prompt (or the `PROJECT_ROOT` file they name). Save it unchanged as `docs/00-idea.md`.
2. Summarize the idea back in 5 lines.
3. Recommend a **profile** (`PROFILES.md`), the **product types** (SaaS / web app / mobile app / website / API) and matching **industry add-ons**.
4. Ask all blocking questions in **one numbered list** with a recommended default for each (market, budget, regulated domain, target platforms, profile, product types). Continue with the defaults if the user says "defaults" or "your choice".
5. Create the shared files from the templates in `ai-project-maker/templates/`: `docs/INDEX.md`, `docs/STATUS.md` (every document of `DOCUMENTS.md`, with N/A and a reason for those outside the profile), `docs/DECISIONS.md`, `docs/ASSUMPTIONS.md`, `docs/OPEN_QUESTIONS.md`, `docs/CHANGELOG.md`.
6. Record the tool version from `ai-project-maker/VERSION` in `docs/INDEX.md`.

### 1C Suggestions package (D47)

In `docs/brand/`, `docs/design/` and `docs/tech/`: brand name options, positioning, voice, logo direction, colors, typography, design system, recommended tech stack with reasons and alternatives, and the skills and tools needed.

### 1F Consistency Review

1. Re-read every document. Check pricing, scope, stack, brand, timeline, budget, headcount and compliance obligations against each other.
2. Check traceability: `BR-` → `FEAT-`/`US-` → `FR-`/`NFR-` → `TC-` (see `DOCUMENTS.md`).
3. Fix every inconsistency and log it in `docs/CHANGELOG.md`.
4. Run the document checklist in `QUALITY_BAR.md` for every document.
5. Show the full document table (ID, title, path, status) and give the handoff message.

## Stage 2: Customize and Workflow

- **Custom mode (Prompt A):** read the custom details from the user's prompt (between `CUSTOM_START` and `CUSTOM_END`) and save them unchanged as `docs/00-custom-details.md`. Propagate every given detail into all affected documents. Keep earlier suggestions for `?` fields. Flag conflicts with requirements and recommend fixes. Log in `docs/CHANGELOG.md` and `docs/DECISIONS.md`.
- **Suggested mode (Prompt B):** re-check `docs/` for gaps and fix them. Lock the suggestions as final in `docs/DECISIONS.md`.
- **Both modes:** create `docs/workflow/WORKFLOW.md` using `ai-project-maker/templates/WORKFLOW.template.md` as the exact structure. Each phase has a goal, steps (ID, owner team, inputs, actions, outputs, acceptance criteria, checkbox) and **one self-contained, copy-ready prompt in a fenced `text` code block**. Never create a single prompt that builds the whole project. Mark Stage 2 done in `docs/STATUS.md`.

### Standard build phases for the workflow

| Phase | Name | Must include |
|---|---|---|
| 0 | Project setup | `git init`; `.gitignore` that excludes the tool folder; `PROJECT_ROOT/AGENTS.md`, `CLAUDE.md`, `GEMINI.md` from `templates/PROJECT_AGENTS.template.md`; repo structure; lint, format, type check, test runner; CI; `.env.example`; a staging deploy pipeline that ships a "hello world" |
| 1 | Foundations | design system tokens and base components, auth, database schema and migrations, API skeleton, error handling, logging |
| 2 | Core features | backlog features by priority as vertical slices with tests (split into 2a, 2b, ... per feature group) |
| 3 | Billing, notifications, admin, support tooling | payments in test mode, emails in sandbox, admin panel, audit log |
| 4 | Platform completion and integration | web / mobile / website / API completion, third-party integrations |
| 5 | Security hardening and compliance controls | threat-model mitigations, rate limits, headers, data retention, consent, privacy controls |
| 6 | QA | full unit, integration, E2E, performance, accessibility and security test suites |
| 7 | Production infrastructure | IaC, production environment (approval gate), monitoring, logging, alerts, backups, DR drill |
| 8 | Content, legal pages, SEO, analytics, onboarding | ToS, privacy policy, cookie consent, SEO metadata, analytics events from D45, onboarding flow |
| 9 | Go-to-market assets shipped | turn D37–D43 into live assets: landing page copy, email sequences, in-app help center, CRM pipeline configuration, support macros |
| 10 | Launch | launch readiness review against D46, go-live (approval gate), post-launch monitoring, `docs/launch/LAUNCH_REPORT.md` |

Rules for the workflow:

- Split a phase into more phases if it is too large for one agent session.
- From Phase 1 on, every phase deploys to staging and runs a smoke test.
- Every phase prompt first verifies that the previous phase is fully ticked and its tests pass.
- Step checkboxes are the source of truth; a Progress row is ticked only when all its steps are ticked.

## Stage 3: Build and Launch

Execute only the phase whose prompt the user pasted:

1. Verify the previous phase is complete and green. If not, stop and report.
2. Create the phase branch. Follow the phase in `docs/workflow/WORKFLOW.md` step by step.
3. After each step: run tests, verify acceptance criteria, tick the checkbox, append to `docs/CHANGELOG.md`, commit.
4. Deploy to staging and smoke-test (from Phase 1 on).
5. Run the build checklist in `QUALITY_BAR.md` for what the phase touched; record evidence (commands and result summaries).
6. Merge the branch, tick the Progress row, report results with evidence, and give the handoff message.

Stop and ask only for approval gates (see `RULES.md`) and for blockers that need the user's credentials, payments, legal identity or domain decisions. The last phase creates `docs/launch/LAUNCH_REPORT.md` from `ai-project-maker/templates/LAUNCH_REPORT.template.md`.

## Any time: lifecycle prompts

| Prompt | Procedure |
|---|---|
| `prompts/RESUME.md` | Read `docs/STATUS.md` and `docs/workflow/WORKFLOW.md`. Find the current stage or phase and the first unticked item. Verify the last ticked items really exist and work (files present, tests pass). Continue only that stage or phase. |
| `prompts/CHANGE-REQUEST.md` | Save the request as `docs/changes/CR-###.md`. Write an impact analysis (affected documents, code, cost, timeline). Ask for approval if cost, legal, scope or brand change. Update every affected document. Edit or append phases in `WORKFLOW.md` **without unticking completed steps**; add rework steps where finished code must change. |
| `prompts/NEW-FEATURE.md` | Save the request as `docs/changes/FEAT-###.md`. Update D09, D10, D31, D29 (and others affected) with new IDs. Append new build phases to `WORKFLOW.md` with their own prompts. Never modify completed phases. |

## Handoff messages (say these exactly)

| After | Message |
|---|---|
| 1A | "Stage 1A is done. Copy the Stage 1B prompt from ai-project-maker/prompts/1-DOCUMENTS.md and give it to me." |
| 1B | "Stage 1B is done. Copy the Stage 1C prompt from ai-project-maker/prompts/1-DOCUMENTS.md and give it to me." |
| 1C | "Stage 1C is done. Copy the Stage 1D prompt from ai-project-maker/prompts/1-DOCUMENTS.md and give it to me." |
| 1D | "Stage 1D is done. Copy the Stage 1E prompt from ai-project-maker/prompts/1-DOCUMENTS.md and give it to me." |
| 1E | "Stage 1E is done. Copy the Stage 1F prompt from ai-project-maker/prompts/1-DOCUMENTS.md and give it to me." |
| 1F | "Stage 1 is complete. Open ai-project-maker/prompts/2-BRAND-DESIGN-TECH.md and give me Prompt A or Prompt B." |
| Stage 2 | "Open docs/workflow/WORKFLOW.md, copy the Phase 0 prompt and give it to me. Do one phase at a time." |
| Phase N | "Copy the Phase N+1 prompt from docs/workflow/WORKFLOW.md and give it to me." (use the real number) |
| Last phase | "The project is complete. Read docs/launch/LAUNCH_REPORT.md for the manual go-live actions left for you." |
| Interrupted | "I had to stop to save progress. Paste the prompt from ai-project-maker/prompts/RESUME.md to continue." |
