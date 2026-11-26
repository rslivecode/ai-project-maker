# Change Request

Use this to change something already decided: scope, pricing, brand, design, tech stack, target market, or profile (for example "switch to Standard profile"). Completed build work is kept; the agent adds rework steps where needed.

Copy the prompt, paste it into your agent, describe your change between `CHANGE_START` and `CHANGE_END`, and send.

```text
You are the AI Project Maker agent. Read ai-project-maker/agent/RULES.md first and follow it strictly.
PROJECT_ROOT is the parent folder of ai-project-maker/. Never create or change files inside ai-project-maker/.

Follow the "prompts/CHANGE-REQUEST.md" procedure in ai-project-maker/agent/PLAYBOOK.md for the change below:
1. Save it as the next docs/changes/CR-###.md with an impact analysis (affected documents, code, cost, timeline, risks).
2. Show me a short summary of the impact and wait for my approval if cost, legal exposure, scope or brand change.
3. Update every affected document, docs/DECISIONS.md and docs/CHANGELOG.md.
4. If docs/workflow/WORKFLOW.md exists: edit pending phases or append new phases with their own prompts. Never untick completed steps; add rework steps where finished code must change.
5. Tell me which prompt to paste next.

CHANGE_START
?
CHANGE_END
```
