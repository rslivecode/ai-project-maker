# Brand, Design, Tech Stack, Skills

Give your AI agent **exactly one** of the two prompts below. Both lead to the same result: a phase-wise workflow, `docs/workflow/WORKFLOW.md`, created in your project folder (never inside `ai-project-maker/`). Each phase in it has its own copy-ready prompt.

---

## Prompt A: I have my own brand, design, tech stack, skills

**1. Fill in what you have** (leave `?` for anything you want the agent to decide):

```text
CUSTOM_START
Brand name / tagline / voice:               ?
Logo, colors, fonts (files or hex/names):   ?
Design system / UI kit / Figma link:        ?
Frontend stack:                             ?
Backend stack / language:                   ?
Database:                                   ?
Hosting / cloud / domain:                   ?
Mobile approach (native / Flutter / RN):    ?
Auth, payments, email, analytics tools:     ?
Existing code, repos, APIs to reuse:        ?
Team skills / preferred conventions:        ?
Other (compliance, languages, regions):     ?
CUSTOM_END
```

**2. Give this prompt to the agent:**

```text
Read ai-project-maker/AGENTS.md. Phase 1 is complete. PROJECT_ROOT is the parent folder of ai-project-maker/. Never create or change files inside ai-project-maker/.

My own brand, design, tech stack and skills are in ai-project-maker/BRAND-DESIGN-TECH.md between CUSTOM_START and CUSTOM_END. Save a copy as PROJECT_ROOT/docs/00-custom-details.md.

Run Phase 2 from ai-project-maker/agent/PLAYBOOK.md in "custom" mode:
1. Apply my details everywhere they matter across PROJECT_ROOT/docs/ (brand, UX/UI, architecture, database, API, security, DevOps, test plan, backlog, marketing, sales, support, finance costs, etc.). Keep my choices; for any "?" keep your earlier suggestion. Warn me if a choice conflicts with requirements, and recommend a fix.
2. Record every change in docs/CHANGELOG.md and update docs/DECISIONS.md.
3. Create docs/workflow/WORKFLOW.md: a phase-wise, step-by-step workflow to take the project from 0% to 100% production-ready and live.
Use ai-project-maker/templates/WORKFLOW.template.md as the exact structure: one section per phase, each with its steps and ONE self-contained, copy-ready prompt in its own fenced code block (so it can be copied with one click). Do not create any single prompt that builds the whole project.
4. Finish by telling me: "Open docs/workflow/WORKFLOW.md, copy the Phase 0 prompt and give it to me. Do one phase at a time."
```

---

## Prompt B: I have nothing; use the agent's suggestions

```text
Read ai-project-maker/AGENTS.md. Phase 1 is complete. PROJECT_ROOT is the parent folder of ai-project-maker/. Never create or change files inside ai-project-maker/.

I have no brand, design, tech stack or skills of my own. Your suggestions in PROJECT_ROOT/docs/ are final.

Run Phase 2 from ai-project-maker/agent/PLAYBOOK.md in "suggested" mode:
1. Re-check docs/ for consistency and gaps and fix them. Lock the brand, design system, tech stack and skills as final in docs/DECISIONS.md.
2. Create docs/workflow/WORKFLOW.md: a phase-wise, step-by-step workflow to take the project from 0% to 100% production-ready and live.
   Use ai-project-maker/templates/WORKFLOW.template.md as the exact structure: one section per phase, each with its steps and ONE self-contained, copy-ready prompt in its own fenced code block (so it can be copied with one click). Do not create any single prompt that builds the whole project.
3. Finish by telling me: "Open docs/workflow/WORKFLOW.md, copy the Phase 0 prompt and give it to me. Do one phase at a time."
```

---

## Build

Open `docs/workflow/WORKFLOW.md` in your project folder. Copy the **Phase 0** prompt and paste it to your agent. When the agent finishes and reports, copy the next phase prompt and paste it. Repeat until the last phase is done and the product is production-ready. Paste one phase at a time and do not skip phases.
