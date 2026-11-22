# Workflow Template

In Phase 2 the agent fills this template for the project and saves it as `PROJECT_ROOT/docs/workflow/WORKFLOW.md`. Every `{{...}}` is replaced with real project values. The number of phases may grow (never shrink below the standard build phases in `agent/PLAYBOOK.md`).

The generated file has this exact structure.

---

````markdown
# Workflow: {{PROJECT_NAME}}

{{ONE_LINE_DESCRIPTION}}

- Product types: {{PRODUCT_TYPES}}
- Brand: {{BRAND_SUMMARY}} (docs/brand/)
- Design system: {{DESIGN_SUMMARY}} (docs/design/)
- Tech stack: {{TECH_STACK}} (docs/tech/)
- Target market and compliance: {{MARKET_AND_COMPLIANCE}}

## How to use this workflow

1. Copy the prompt of **Phase 0** (the code block under it) and paste it to your AI agent.
2. Wait until the agent finishes the phase and reports its results.
3. Copy the prompt of the next phase and paste it. Repeat until the last phase is done.

Never paste more than one phase at a time. Do not skip phases.

## Progress

| Phase | Name | Status |
|---|---|---|
| 0 | {{PHASE_0_NAME}} | [ ] |
| 1 | {{PHASE_1_NAME}} | [ ] |
| ... | ... | [ ] |

## Phase 0: {{PHASE_0_NAME}}

Goal: {{PHASE_GOAL}}

Steps:
- [ ] **0.1 {{STEP_TITLE}}**: owner team, inputs (docs/...), actions, outputs, acceptance criteria.
- [ ] **0.2 ...**

**Prompt (copy and paste to your AI agent):**

```text
You are the AI Project Maker agent building {{PROJECT_NAME}}. PROJECT_ROOT is the parent folder of ai-project-maker/. Never create or change files inside ai-project-maker/.

Read ai-project-maker/AGENTS.md, docs/INDEX.md, docs/DECISIONS.md and docs/workflow/WORKFLOW.md. Also read: {{DOCS_FOR_THIS_PHASE}}.

Execute Phase 0 only: {{PHASE_NAME}}.
For each step in Phase 0 of docs/workflow/WORKFLOW.md: implement it in PROJECT_ROOT ({{CODE_LAYOUT}}), write and run tests, verify the acceptance criteria, tick its checkbox, and append to docs/CHANGELOG.md.
Follow the build quality checklist in ai-project-maker/agent/QUALITY_BAR.md. Never commit secrets; maintain .env.example.
If something is missing or conflicting, use the documented default, log it in docs/DECISIONS.md and continue. Ask me only for credentials, payments, legal identity, domain or account actions you cannot do.
Do not start any other phase.

When Phase 0 is complete: mark it done in the Progress table, report what was built and how it was verified, and tell me exactly: "Copy the Phase 1 prompt from docs/workflow/WORKFLOW.md and give it to me."
```

## Phase 1: ...

(Same structure for every phase: goal, steps, and one copy-ready prompt. The last phase's prompt ends by creating docs/launch/LAUNCH_REPORT.md with evidence for every acceptance criterion, deploy instructions, and the manual go-live actions left for the user, and says: "The project is complete.")
````
