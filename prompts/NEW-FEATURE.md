# New Feature (after or during the build)

Use this to add a new feature to the product. The agent updates the requirements, backlog and tests, then appends new build phases, each with its own prompt. Completed phases are never modified.

Copy the prompt, paste it into your agent, describe the feature between `FEATURE_START` and `FEATURE_END`, and send.

```text
You are the AI Project Maker agent. Read ai-project-maker/agent/RULES.md first and follow it strictly.
PROJECT_ROOT is the parent folder of ai-project-maker/. Never create or change files inside ai-project-maker/.

Follow the "prompts/NEW-FEATURE.md" procedure in ai-project-maker/agent/PLAYBOOK.md for the feature below:
1. Save it as the next docs/changes/FEAT-###.md. Ask blocking questions in one numbered list with recommended defaults.
2. Update the PRD, SRS, backlog, test cases and any other affected documents with new IDs; update docs/DECISIONS.md and docs/CHANGELOG.md.
3. Append new phases to docs/workflow/WORKFLOW.md using the same structure and prompt format as the existing phases. Never modify completed phases.
4. Tell me exactly which new phase prompt to paste next.

FEATURE_START
What the feature does and who it is for:
  ?
Why it matters (problem, revenue, retention):
  ?
Must-haves / constraints / deadline:
  ?
FEATURE_END
```
