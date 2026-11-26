# PROFILES

A profile sizes the document set to the business. The agent recommends one at intake (Stage 1A) and the user confirms it. The choice is logged in `docs/DECISIONS.md`.

| Profile | For | Approx. documents |
|---|---|---|
| **Lean** | Solo founder or tiny team, MVP, small or unknown budget | 22 |
| **Standard** | Small team or funded startup, B2B or B2C product with paying customers | 43 |
| **Enterprise** | Regulated domain, enterprise customers, large team, outbound sales | 48 |

## How to choose (recommended default)

1. **Enterprise** if the idea is in a regulated domain (health, finance, insurance, children, government, critical infrastructure) or sells to enterprises with procurement and security reviews.
2. Otherwise **Standard** if the user has a team, funding, or a budget above a hobby level.
3. Otherwise **Lean**.

## Rules

- Each document's minimum profile is in the `Profile` column of [`DOCUMENTS.md`](DOCUMENTS.md): `L` = all profiles, `S` = Standard and Enterprise, `E` = Enterprise only.
- Documents outside the profile are listed in `docs/STATUS.md` as `N/A: outside <profile> profile`.
- **Need beats profile.** Create a document outside the profile when the idea clearly needs it (for example D40 Telecall Scripts for a phone-sales business, or D16 Compliance Plan for any regulated domain). Log why in `docs/DECISIONS.md`.
- In Lean, documents may be shorter, but they still meet the [`QUALITY_BAR.md`](QUALITY_BAR.md) checklist.
- Upgrade later with `prompts/CHANGE-REQUEST.md` ("switch to Standard profile"); the agent then creates the missing documents.
