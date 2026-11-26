# Document Header and Footer Template

Every generated document in `docs/` starts with this header and ends with this footer. Replace every `{{...}}`.

---

````markdown
---
id: {{DOC_ID}}            # e.g. D09
title: {{TITLE}}
version: {{VERSION}}      # 0.1 for first draft; bump minor on each change
date: {{YYYY-MM-DD}}
owner: {{OWNER_TEAM}}
status: {{STATUS}}        # Draft | In review | Final
depends_on: [{{IDS}}]     # upstream document IDs, e.g. [D03, D08]
---

# {{DOC_ID}} {{TITLE}}

> {{DISCLAIMER_IF_REQUIRED}}

**Purpose:** {{ONE_OR_TWO_SENTENCES}}

<!-- document body -->

## Assumptions

- ASM-###: ...

## Risks

- RISK-###: ...

## Open questions

- Q-###: ...

## Sources

1. [n] Title, Publisher, URL, accessed YYYY-MM-DD
````

The disclaimer line is required for documents owned by Legal, Compliance, CA, Accountant, Finance, Billing Operations, HR and Telecaller (text in `agent/RULES.md`); remove the line otherwise.
