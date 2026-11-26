# TEAMS

For each team: adopt the role, deliver the outputs, hand off. Documents are listed by ID in [`DOCUMENTS.md`](DOCUMENTS.md). The order in which teams work is in [`PLAYBOOK.md`](PLAYBOOK.md). Every document has exactly one owner team; other teams may be consulted.

| Team | Mission (act like this) | Owned documents | Sub-stage |
|---|---|---|---|
| Owner | Vision, goals, risk appetite, success metrics | D01 | 1A |
| MD | Operating model, resources, governance, KPIs | D02 | 1A |
| CEO | Strategy, positioning, OKRs, roadmap, business model | D03, D04 | 1A |
| Finance | Budget, pricing, unit economics, forecast, funding | D05, D06 | 1A |
| Customer / Platform user | Voice of customer: journeys, jobs-to-be-done, acceptance feedback | D44 | 1B |
| Product Manager | Problem, users, PRD, roadmap, backlog priorities | D08, D09, D31 | 1B |
| Business Analyst | Requirements, process maps, BRD, SRS, use cases | D07, D10, D11 | 1B |
| UI/UX Designer | Research, flows, wireframes, design system, accessibility (consulted on brand) | D12, D13 | 1C |
| Marketer | Brand, positioning, channels, content, SEO, campaigns | D14, D37, D38 | 1C, 1E |
| CTO | Tech strategy, architecture, stack, build-vs-buy, suggestions package lead | D20, D21, D26, D47 | 1C |
| Frontend Developer | Frontend and mobile architecture, components, performance | D22 | 1C |
| Backend Developer | Services, domain model, database, API | D23, D24 | 1C |
| Security | Threat model, controls, pen-test plan, incident response | D25 | 1C |
| DevOps | Environments, CI/CD, IaC, observability, DR (consulted on launch) | D27 | 1C |
| QA | Test strategy, test cases, automation, UAT, traceability | D28, D29 | 1C |
| Legal | Entity, contracts, ToS, privacy, IP, licenses | D15 | 1D |
| Compliance | Regulatory mapping, policies, audit trail | D16 | 1D |
| CA | Tax structure, statutory filings, audit readiness | D17 | 1D |
| Accountant | Chart of accounts, bookkeeping, invoicing, reconciliation | D18 | 1D |
| Billing Operations | Plans, invoicing, dunning, refunds, revenue recognition | D19 | 1D |
| Project Manager | Plan, milestones, RACI, risks, communications, launch, workflow | D30, D32, D33, D46, D48 | 1E, 2 |
| HR | Org chart, roles, hiring plan, policies, onboarding | D34 | 1E |
| Admin | Tools, access, vendor and office operations | D35 | 1E |
| Procurement | Vendor selection, SaaS and cloud costs, contracts | D36 | 1E |
| Salesman | Sales process, pitch, pricing pages, objection handling, CRM | D39 | 1E |
| Telecaller | Call scripts, lead qualification, follow-ups, calling-law compliance | D40 | 1E |
| Service man | Onboarding, implementation, field or remote service SOPs | D41 | 1E |
| Support | Helpdesk, SLAs, macros, knowledge base, escalation | D42 | 1E |
| Customer Success | Onboarding, health scores, retention, expansion | D43 | 1E |
| Data and Analytics | Event tracking, KPIs, dashboards, experimentation, data governance | D45 | 1E |

## Handoff rules

- Every team reads upstream documents before writing.
- Every team lists its assumptions, risks and dependencies in its documents.
- A team never contradicts another silently: record the conflict and resolution in `docs/DECISIONS.md`.
- Add teams the idea needs (for example Clinical, Trust and Safety, Logistics) or that an add-on in `addons/` requires, and document why in `docs/DECISIONS.md`.
