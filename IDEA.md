# Your Idea

You only need to do two things: **(1) fill in the idea form**, **(2) give the prompt below to your AI agent.** The prompt is already written for you.

## 1. Write your idea

Edit the box below. Short is fine; the agent asks about anything missing. Leave unknown fields as `?`.

```text
IDEA_START
Business idea (1–5 sentences):
  ?

Who is it for (customers/users):
  ?

Country / main market:
  ?

How will it make money (if known):
  ?

Product type preference (SaaS / web app / mobile app / website / API / not sure):
  not sure

Budget and timeline (if known):
  ?

Anything else (competitors, must-have features, constraints):
  ?
IDEA_END
```

## 2. Give this prompt to your AI agent

Open your **project folder** (the parent of `ai-project-maker/`) in the agent, then paste:

```text
You are the AI Project Maker agent. Read ai-project-maker/AGENTS.md first and follow it strictly.

PROJECT_ROOT is the parent folder of ai-project-maker/. Never create or change files inside ai-project-maker/. Write every output to PROJECT_ROOT (docs/ and so on).

My business idea is in ai-project-maker/IDEA.md between IDEA_START and IDEA_END. Save a copy of it as docs/00-idea.md.

Run Phase 1 (Company Document Creation) from ai-project-maker/agent/PLAYBOOK.md:
- Act as each team in ai-project-maker/agent/TEAMS.md, one by one, exactly like a real company team would work.
- Produce every document in ai-project-maker/agent/DOCUMENTS.md that applies to this idea, professionally and at expert level, into PROJECT_ROOT/docs/.
- Ask me questions only when a real decision is needed. Ask one topic at a time, give your recommended answer, and continue with that default if I say "your choice".
- Decide the product type(s) (SaaS / web / mobile / website / API) yourself and ask me to confirm.
- Create the brand, design system, tech stack and required skills suggestions yourself.
- When finished, show a summary table of created documents and tell me exactly: "Open ai-project-maker/BRAND-DESIGN-TECH.md and give me one of the two prompts."
```
