# Decisions

| ID | Date | Decision | Source | Affects |
|---|---|---|---|---|
| DEC-001 | 2026-11-20 | Profile: Lean | agent default ("defaults") | STATUS, INDEX |
| DEC-002 | 2026-11-20 | Product type: SaaS web app (responsive), no native mobile app for MVP | user confirmed | D09, D20, D22 |
| DEC-003 | 2026-11-21 | Working name "Nudgely" (trademark search pending, Q-001) | user | D14 |
| DEC-004 | 2026-11-21 | Create D19 Billing Operations despite Lean profile | agent (need beats profile) | D19, STATUS |

## DEC-004: Create D19 Billing Operations despite Lean profile

- **Date:** 2026-11-21
- **Source:** agent decision under the "need beats profile" rule
- **Context:** the business earns only from subscriptions; dunning and refunds affect revenue from day 1.
- **Decision:** create a short D19 in Stage 1D.
- **Alternatives considered:** cover billing inside D06 (rejected: mixes pricing strategy with operations).
- **Consequences:** one extra document; build Phase 3 includes dunning emails.
- **Status:** Active
