# Workflow Template

In Stage 2 the agent fills this template for the project and saves it as `PROJECT_ROOT/docs/workflow/WORKFLOW.md`. Every `{{...}}` is replaced with real project values (see the placeholder glossary at the end). The number of phases may grow, but never shrinks below the standard build phases in `agent/PLAYBOOK.md`.

The generated file has this exact structure.

---

````markdown
# Workflow: {{PROJECT_NAME}}

{{ONE_LINE_DESCRIPTION}}

- Profile: {{PROFILE}}
- Product types: {{PRODUCT_TYPES}}
- Brand: {{BRAND_SUMMARY}} (docs/brand/)
- Design system: {{DESIGN_SUMMARY}} (docs/design/)
- Tech stack: {{TECH_STACK}} (docs/tech/)
- Code layout: {{CODE_LAYOUT}}
- Target market and compliance: {{MARKET_AND_COMPLIANCE}}
- Generated with ai-project-maker {{TOOL_VERSION}}

## How to use this workflow

1. Copy the prompt of **Phase 0** (the code block under it) and paste it to your AI agent.
2. Wait until the agent finishes the phase and reports its results.
3. Copy the prompt of the next phase and paste it. Repeat until the last phase is done.

Never paste more than one phase at a time. Do not skip phases. If the agent stops halfway, paste the prompt in ai-project-maker/prompts/RESUME.md.

## Progress

A row is ticked only when every step of that phase is ticked.

| Phase | Name | Status |
|---|---|---|
| 0 | {{PHASE_0_NAME}} | [ ] |
| 1 | {{PHASE_1_NAME}} | [ ] |
| ... | ... | [ ] |

## Phase 0: {{PHASE_0_NAME}}

Goal: {{PHASE_GOAL}}

Steps:

- [ ] **0.1 {{STEP_TITLE}}**: owner team; inputs (docs/...); actions; outputs; acceptance criteria (with requirement IDs).
- [ ] **0.2 ...**

**Prompt (copy and paste to your AI agent):**

```text
You are the AI Project Maker agent building {{PROJECT_NAME}}. Read ai-project-maker/agent/RULES.md first and follow it strictly (if the tool folder has another name, use that). PROJECT_ROOT is the parent folder of ai-project-maker/. Never create or change files inside ai-project-maker/.

Read docs/INDEX.md, docs/DECISIONS.md and docs/workflow/WORKFLOW.md. Also read: {{DOCS_FOR_THIS_PHASE}}.

Execute Phase {{N}} only: {{PHASE_NAME}}.
1. Check first: {{PREVIOUS_PHASE_CHECK}}. If it fails, stop and tell me.
2. Work on branch phase/{{NN}}-{{PHASE_SLUG}}. For each unticked step of Phase {{N}}: implement it in PROJECT_ROOT ({{CODE_LAYOUT}}), write and run tests, verify its acceptance criteria, tick its checkbox, append to docs/CHANGELOG.md and commit.
3. {{STAGING_STEP}}
4. Run the build checklist in ai-project-maker/agent/QUALITY_BAR.md for everything this phase touched and record the evidence.
Follow the approval gates in RULES.md. Never commit secrets; maintain .env.example. If I must provide a secret, tell me which variable to put in my local .env; never ask me to paste it in the chat.
If something is missing or conflicting, use the documented default, log it in docs/DECISIONS.md and continue. Ask me only for approval gates, credentials, payments, legal identity, or domain and account actions you cannot do.
Do not start any other phase.

When Phase {{N}} is complete: merge the branch, tick it in the Progress table, report what was built and the evidence, and tell me exactly: "{{HANDOFF_MESSAGE}}"
```

## Phase 1: ...

(Same structure for every phase: goal, steps, and one copy-ready prompt.)
````

---

## Placeholder glossary

| Placeholder | Fill with |
|---|---|
| `{{PROJECT_NAME}}`, `{{ONE_LINE_DESCRIPTION}}` | Locked brand name and one-sentence pitch from D14 / D09 |
| `{{PROFILE}}` | Lean, Standard or Enterprise (from `docs/DECISIONS.md`) |
| `{{PRODUCT_TYPES}}` | For example "SaaS web app + REST API" |
| `{{BRAND_SUMMARY}}`, `{{DESIGN_SUMMARY}}`, `{{TECH_STACK}}` | One line each from the locked D14, D13, D20 |
| `{{CODE_LAYOUT}}` | Top-level folders, for example `apps/web, apps/api, packages/ui, infra/` |
| `{{MARKET_AND_COMPLIANCE}}` | Countries and the laws or standards that apply (from D16) |
| `{{TOOL_VERSION}}` | Contents of `ai-project-maker/VERSION` |
| `{{N}}`, `{{NN}}`, `{{PHASE_NAME}}`, `{{PHASE_SLUG}}`, `{{PHASE_GOAL}}` | Phase number, two-digit number, name, kebab-case name, goal |
| `{{DOCS_FOR_THIS_PHASE}}` | Exact `docs/...` paths this phase needs (keep it short) |
| `{{PREVIOUS_PHASE_CHECK}}` | Phase 0: "PROJECT_ROOT has no conflicting existing code (if it does, list it and ask me)". Later phases: "Phase N-1 is fully ticked in docs/workflow/WORKFLOW.md and its tests pass" |
| `{{STAGING_STEP}}` | Phase 0: "Set up the staging deploy pipeline and deploy a hello-world build." Later phases: "Deploy to staging and run the smoke test." |
| `{{HANDOFF_MESSAGE}}` | "Copy the Phase N+1 prompt from docs/workflow/WORKFLOW.md and give it to me." with the real number. Last phase: create `docs/launch/LAUNCH_REPORT.md` from `ai-project-maker/templates/LAUNCH_REPORT.template.md`, then "The project is complete. Read docs/launch/LAUNCH_REPORT.md for the manual go-live actions left for you." |
