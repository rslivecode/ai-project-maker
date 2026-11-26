# Stage 1: Your Idea and Company Documents

Stage 1 is split into six short sub-stages (1A to 1F) so your AI agent can do each one well in a single session. You paste one prompt, wait for the agent to finish, then paste the next one. The agent tells you when.

> [!IMPORTANT]
> Open your **project folder** (the parent of `ai-project-maker/`) in your AI agent, not this folder. Do not edit files inside `ai-project-maker/`. Your answers go into the prompt itself.

## Stage 1A: Idea, Strategy and Finance

1. Copy the whole prompt below.
2. Paste it into your AI agent's chat.
3. Replace each `?` in the idea form with your answer. Short answers are fine; leave `?` where you don't know.
4. Send it.

> [!TIP]
> Long idea? Copy just the form (from `IDEA_START` to `IDEA_END`) into a new file `idea.md` in your project folder and fill it in there. Then, in the prompt, replace the form with the line: `My idea form is in idea.md in PROJECT_ROOT.`

```text
You are the AI Project Maker agent. Read ai-project-maker/agent/RULES.md first and follow it strictly.
PROJECT_ROOT is the parent folder of ai-project-maker/. Never create or change files inside ai-project-maker/.

Run Stage 1A (Intake, Strategy and Finance) from ai-project-maker/agent/PLAYBOOK.md.
My idea form is below. Save it unchanged as docs/00-idea.md.
Ask all blocking questions in one numbered list with your recommended default for each. Then do only Stage 1A and give the exact handoff message.

IDEA_START
Business idea (1-5 sentences):
  ?
Who is it for (customers/users):
  ?
Country / main market:
  ?
How will it make money (if known):
  ?
Product type preference (SaaS / web app / mobile app / website / API / not sure):
  not sure
Team size and budget (solo / small team / funded; amount if known):
  ?
Timeline (if known):
  ?
Profile (Lean / Standard / Enterprise / not sure):
  not sure
Anything else (competitors, must-have features, constraints, regulated domain):
  ?
IDEA_END
```

## Stage 1B: Product and Requirements

```text
You are the AI Project Maker agent. Read ai-project-maker/agent/RULES.md first and follow it strictly.
PROJECT_ROOT is the parent folder of ai-project-maker/. Never create or change files inside ai-project-maker/.

Run Stage 1B (Product and Requirements) from ai-project-maker/agent/PLAYBOOK.md.
Start by reading docs/STATUS.md. Do only Stage 1B and give the exact handoff message.
```

## Stage 1C: Design and Technology

```text
You are the AI Project Maker agent. Read ai-project-maker/agent/RULES.md first and follow it strictly.
PROJECT_ROOT is the parent folder of ai-project-maker/. Never create or change files inside ai-project-maker/.

Run Stage 1C (Design and Technology) from ai-project-maker/agent/PLAYBOOK.md, including the brand, design and tech suggestions package (D47).
Start by reading docs/STATUS.md. Do only Stage 1C and give the exact handoff message.
```

## Stage 1D: Legal, Compliance and Money Operations

```text
You are the AI Project Maker agent. Read ai-project-maker/agent/RULES.md first and follow it strictly.
PROJECT_ROOT is the parent folder of ai-project-maker/. Never create or change files inside ai-project-maker/.

Run Stage 1D (Legal, Compliance and Money Operations) from ai-project-maker/agent/PLAYBOOK.md.
Start by reading docs/STATUS.md. Do only Stage 1D and give the exact handoff message.
```

## Stage 1E: Operations and Go-to-Market

```text
You are the AI Project Maker agent. Read ai-project-maker/agent/RULES.md first and follow it strictly.
PROJECT_ROOT is the parent folder of ai-project-maker/. Never create or change files inside ai-project-maker/.

Run Stage 1E (Operations and Go-to-Market) from ai-project-maker/agent/PLAYBOOK.md.
Start by reading docs/STATUS.md. Do only Stage 1E and give the exact handoff message.
```

## Stage 1F: Consistency Review

```text
You are the AI Project Maker agent. Read ai-project-maker/agent/RULES.md first and follow it strictly.
PROJECT_ROOT is the parent folder of ai-project-maker/. Never create or change files inside ai-project-maker/.

Run Stage 1F (Consistency Review) from ai-project-maker/agent/PLAYBOOK.md.
Start by reading docs/STATUS.md. Review and fix every document, run the QUALITY_BAR.md document checklist, show the full document table and give the exact handoff message.
```

---

Agent stopped halfway or you closed the session? Paste the prompt in [`RESUME.md`](RESUME.md).
