# DOCUMENTS

Create every document required by the chosen profile (see [`PROFILES.md`](PROFILES.md)) in `docs/` at the path shown. Each document uses the header and footer in `ai-project-maker/templates/DOC_HEADER.md`. Documents outside the profile are listed as `N/A: <reason>` in `docs/STATUS.md` and `docs/INDEX.md`.

Profile column: `L` = all profiles, `S` = Standard and Enterprise, `E` = Enterprise only.

| ID | Document | Path | Owner | Stage | Profile | Must include |
|---|---|---|---|---|---|---|
| D01 | Vision and Owner Brief | `docs/business/01-vision.md` | Owner | 1A | L | vision, mission, goals, success metrics, risk appetite |
| D02 | Operating Model | `docs/business/02-operating-model.md` | MD | 1A | S | governance, KPIs, decision rights |
| D03 | Business Case and Strategy | `docs/business/03-business-case.md` | CEO | 1A | L | problem, solution, market, competitors, SWOT, positioning, OKRs |
| D04 | Business Model Canvas | `docs/business/04-business-model.md` | CEO | 1A | S | nine blocks, revenue streams |
| D05 | Financial Plan | `docs/finance/05-financial-plan.md` | Finance | 1A | L | startup cost, 3-year forecast, break-even, funding |
| D06 | Pricing and Unit Economics | `docs/finance/06-pricing-unit-economics.md` | Finance | 1A | L | CAC, LTV, margins, plans |
| D07 | BRD | `docs/requirements/07-brd.md` | Business Analyst | 1B | S | business objectives (`BR-`), scope, stakeholders, constraints |
| D08 | Market and User Research | `docs/product/08-research.md` | Product Manager | 1B | S | personas, JTBD, competitor matrix |
| D09 | PRD | `docs/product/09-prd.md` | Product Manager | 1B | L | features (`FEAT-`), user stories (`US-`), metrics, MVP scope, non-goals |
| D10 | SRS | `docs/requirements/10-srs.md` | Business Analyst | 1B | L | functional (`FR-`), non-functional (`NFR-`), interfaces |
| D11 | Process Maps and Use Cases | `docs/requirements/11-use-cases.md` | Business Analyst | 1B | S | flows, Mermaid diagrams |
| D12 | UX Research and Flows | `docs/design/12-ux-flows.md` | UI/UX Designer | 1C | S | journeys, IA, wireframes |
| D13 | UI Design System | `docs/design/13-design-system.md` | UI/UX Designer | 1C | L | colors, type, spacing, components, accessibility |
| D14 | Brand Guidelines | `docs/brand/14-brand.md` | Marketer | 1C | L | name, voice, logo direction, messaging |
| D15 | Legal Plan | `docs/legal/15-legal-plan.md` | Legal | 1D | L | entity, ToS, privacy policy, IP, contracts |
| D16 | Compliance Plan | `docs/legal/16-compliance.md` | Compliance | 1D | S | regulations, controls, policies, audits (mandatory in any profile for regulated domains) |
| D17 | Tax and Statutory Plan (CA) | `docs/finance/17-tax-statutory.md` | CA | 1D | S | taxes, filings calendar |
| D18 | Accounting Setup | `docs/finance/18-accounting.md` | Accountant | 1D | S | chart of accounts, processes |
| D19 | Billing Operations | `docs/finance/19-billing-ops.md` | Billing Operations | 1D | S | invoicing, dunning, refunds, revenue recognition |
| D20 | Technical Strategy | `docs/tech/20-tech-strategy.md` | CTO | 1C | L | stack and reasons, alternatives, build-vs-buy |
| D21 | System Architecture | `docs/tech/21-architecture.md` | CTO | 1C | L | diagrams, components, ADRs, scalability |
| D22 | Frontend and Mobile Spec | `docs/tech/22-frontend-mobile.md` | Frontend Developer | 1C | S | structure, state, routing, performance budgets |
| D23 | Database Design | `docs/tech/23-database.md` | Backend Developer | 1C | L | ERD, schemas, indexes, migrations, retention |
| D24 | API Specification | `docs/tech/24-api.md` | Backend Developer | 1C | L | endpoints, auth, errors, OpenAPI file |
| D25 | Security Plan | `docs/security/25-security.md` | Security | 1C | L | threat model, controls, incident response |
| D26 | Skills and Tools Plan | `docs/tech/26-skills-tools.md` | CTO | 1C | S | skills, libraries, services needed |
| D27 | DevOps Plan | `docs/devops/27-devops.md` | DevOps | 1C | L | environments, CI/CD, IaC, monitoring, backup, DR |
| D28 | Test Plan | `docs/qa/28-test-plan.md` | QA | 1C | L | strategy, coverage targets, tools, exit criteria |
| D29 | Test Cases and UAT | `docs/qa/29-test-cases.md` | QA | 1C | S | cases (`TC-`) and traceability matrix to requirements |
| D30 | Risk Register | `docs/pm/30-risks.md` | Project Manager | 1E | S | risks (`RISK-`), impact, likelihood, mitigation, owner |
| D31 | Product Backlog | `docs/product/31-backlog.md` | Product Manager | 1B | L | epics, stories (`US-`), acceptance criteria, priorities |
| D32 | Project Plan | `docs/pm/32-project-plan.md` | Project Manager | 1E | S | milestones, RACI, schedule |
| D33 | Communication and Governance Plan | `docs/pm/33-communication.md` | Project Manager | 1E | E | cadence, reporting |
| D34 | HR Plan | `docs/ops/34-hr.md` | HR | 1E | E | org chart, roles, hiring, policies |
| D35 | Admin and Tools Plan | `docs/ops/35-admin.md` | Admin | 1E | E | tooling, access control |
| D36 | Procurement Plan | `docs/ops/36-procurement.md` | Procurement | 1E | E | vendors, costs, contracts |
| D37 | Marketing Plan | `docs/gtm/37-marketing.md` | Marketer | 1E | L | channels, funnel, budget, calendar |
| D38 | Content and SEO Plan | `docs/gtm/38-content-seo.md` | Marketer | 1E | S | keywords, content calendar |
| D39 | Sales Playbook | `docs/gtm/39-sales.md` | Salesman | 1E | S | process, pitch, objections, CRM stages |
| D40 | Telecall Scripts | `docs/gtm/40-telecall.md` | Telecaller | 1E | E | scripts, qualification, do-not-call and consent compliance |
| D41 | Service and Onboarding SOP | `docs/support/41-service.md` | Service man | 1E | S | implementation, SOPs |
| D42 | Support Plan | `docs/support/42-support.md` | Support | 1E | L | SLAs, macros, KB outline, escalation |
| D43 | Customer Success Plan | `docs/support/43-customer-success.md` | Customer Success | 1E | S | onboarding, health, retention |
| D44 | Customer Journey and Feedback | `docs/product/44-customer-voice.md` | Customer / Platform user | 1B | S | journeys, feedback loops |
| D45 | Data and Analytics Plan | `docs/data/45-analytics.md` | Data and Analytics | 1E | S | events, KPIs, dashboards, governance |
| D46 | Launch Plan and Checklist | `docs/launch/46-launch.md` | Project Manager | 1E | L | go-live criteria, rollback, launch-day runbook |
| D47 | Brand, Design and Tech Suggestions | `docs/brand/`, `docs/design/`, `docs/tech/` | CTO | 1C | L | options with reasons; locked in Stage 2 |
| D48 | Workflow | `docs/workflow/WORKFLOW.md` | Project Manager | 2 | L | phase-wise build plan with one prompt per phase |

## Shared and generated files

| File | Created | Template |
|---|---|---|
| `docs/00-idea.md` | 1A | copy of the user's idea form |
| `docs/00-custom-details.md` | 2 (Prompt A) | copy of the user's custom details |
| `docs/INDEX.md` | 1A | `templates/INDEX.template.md` |
| `docs/STATUS.md` | 1A | `templates/STATUS.template.md` |
| `docs/DECISIONS.md` | 1A | `templates/DECISIONS.template.md` |
| `docs/ASSUMPTIONS.md` | 1A | `templates/ASSUMPTIONS.template.md` |
| `docs/OPEN_QUESTIONS.md` | 1A | `templates/OPEN_QUESTIONS.template.md` |
| `docs/CHANGELOG.md` | 1A | `templates/CHANGELOG.template.md` |
| `docs/changes/CR-###.md`, `FEAT-###.md` | any time | change-request and new-feature prompts |
| `docs/launch/LAUNCH_REPORT.md` | last build phase | `templates/LAUNCH_REPORT.template.md` |
| `PROJECT_ROOT/AGENTS.md`, `CLAUDE.md`, `GEMINI.md` | build Phase 0 | `templates/PROJECT_AGENTS.template.md` |

## ID scheme (for traceability)

| Prefix | Used in | Example |
|---|---|---|
| `BR-###` | Business requirement (D07) | `BR-004` |
| `FEAT-###` | Feature (D09) | `FEAT-012` |
| `US-###` | User story (D09, D31) | `US-031` |
| `FR-###` / `NFR-###` | Functional / non-functional requirement (D10) | `FR-120`, `NFR-007` |
| `TC-###` | Test case (D29) | `TC-215` |
| `RISK-###` | Risk (D30 and others) | `RISK-009` |
| `DEC-###` | Decision (`DECISIONS.md`) | `DEC-017` |
| `ASM-###` | Assumption (`ASSUMPTIONS.md`) | `ASM-003` |
| `Q-###` | Open question (`OPEN_QUESTIONS.md`) | `Q-002` |
| `CR-###` | Change request (`docs/changes/`) | `CR-001` |

Every `US-` links to at least one `BR-` or `FEAT-`; every `FR-` links to a `US-`; every `FR-` and `NFR-` is covered by at least one `TC-`. IDs are never reused or renumbered.
