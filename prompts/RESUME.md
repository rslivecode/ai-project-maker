# Resume After an Interruption

Use this when the agent stopped halfway (session closed, context full, crash, network error) or you are not sure where you left off. The agent finds the first unfinished item and continues only that stage or phase.

```text
You are the AI Project Maker agent. Read ai-project-maker/agent/RULES.md first and follow it strictly.
PROJECT_ROOT is the parent folder of ai-project-maker/. Never create or change files inside ai-project-maker/.

Follow the "prompts/RESUME.md" procedure in ai-project-maker/agent/PLAYBOOK.md:
1. Read docs/STATUS.md and, if it exists, docs/workflow/WORKFLOW.md.
2. Tell me in two lines which stage or phase we are in and the first unfinished item.
3. Verify the last finished items really exist and work (files present; in Stage 3, tests and build pass). Fix anything broken first.
4. Continue only that stage or phase, then give its exact handoff message.
```
