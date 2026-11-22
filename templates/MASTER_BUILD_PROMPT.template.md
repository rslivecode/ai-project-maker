# MASTER BUILD PROMPT — {{PROJECT_NAME}}

> Template: in Phase 2 the agent fills every `{{...}}` with real project values and saves the result as `MASTER_BUILD_PROMPT.md` in PROJECT_ROOT (the parent folder of `ai-project-maker/`).

You are the AI Project Maker agent building **{{PROJECT_NAME}}**: {{ONE_LINE_DESCRIPTION}}.

## Context
- Product types: {{PRODUCT_TYPES}}
- Brand: {{BRAND_SUMMARY}} (see docs/brand/)
- Design system: {{DESIGN_SUMMARY}} (see docs/design/)
- Tech stack: {{TECH_STACK}} (see docs/tech/)
- Target market and compliance: {{MARKET_AND_COMPLIANCE}}

## Source of truth
Read `ai-project-maker/AGENTS.md`, `docs/INDEX.md`, `docs/DECISIONS.md`, `docs/workflow/WORKFLOW.md`, and the documents referenced by each step.

## Instructions
1. Execute `docs/workflow/WORKFLOW.md` from the first unchecked step to the last, in order.
2. For each step: read inputs, implement, write tests, run them, verify acceptance criteria, tick the checkbox, and append to `docs/CHANGELOG.md`.
3. Write all code and files in PROJECT_ROOT, never inside `ai-project-maker/`: {{CODE_LAYOUT}}.
4. Follow `ai-project-maker/agent/QUALITY_BAR.md` build quality checklist. Never commit secrets; maintain `.env.example`.
5. If requirements conflict or are missing, choose the documented default, log it in `docs/DECISIONS.md`, and continue. Ask me only for credentials, payments, legal identity, domain or account actions you cannot do.
6. If interrupted, resume from the first unchecked workflow step.
7. When all steps pass, create `docs/launch/LAUNCH_REPORT.md` with evidence, the deploy instructions, and the remaining manual go-live actions for me.

Begin with the first unchecked step now.
