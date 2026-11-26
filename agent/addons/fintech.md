# Add-on: Fintech

## When to apply

The product moves, holds, lends or invests money; processes card or bank payments beyond a standard hosted checkout; issues wallets or stored value; or gives financial advice.

## Extra teams

| Team | Sub-stage | Mission |
|---|---|---|
| Risk and Fraud | 1C | Fraud scenarios, transaction monitoring rules, limits, chargeback handling |
| Regulatory Affairs | 1D | Licensing path, regulator mapping, partner-bank or sponsor model |

## Extra documents

| ID | Document | Path | Owner | Must include |
|---|---|---|---|---|
| X-FIN-01 | Licensing and Regulatory Map | `docs/legal/x-fin-01-licensing.md` | Regulatory Affairs | licences needed per market (for example payment institution, e-money, NBFC, money transmitter), partner model, timelines, cited sources |
| X-FIN-02 | KYC/AML Program | `docs/legal/x-fin-02-kyc-aml.md` | Compliance | customer due diligence tiers, sanctions screening, suspicious activity reporting, record keeping |
| X-FIN-03 | Fraud and Risk Controls | `docs/security/x-fin-03-fraud.md` | Risk and Fraud | threat scenarios, rules, limits, manual review, metrics |
| X-FIN-04 | Ledger and Reconciliation Design | `docs/tech/x-fin-04-ledger.md` | Backend Developer | double-entry ledger, idempotency, reconciliation with providers, audit trail |

## Compliance checklist (verify per market and cite sources)

- [ ] Card data: avoid storing PANs; use a PCI DSS compliant provider's hosted fields or checkout; document the SAQ level.
- [ ] Licensing or partner-bank requirement confirmed for each target market.
- [ ] KYC/AML and sanctions screening obligations mapped.
- [ ] Consumer-protection, disclosure and complaint-handling rules mapped.
- [ ] Data residency and retention rules for financial records mapped.

## Build additions

| Phase | Addition |
|---|---|
| 1 Foundations | Double-entry ledger with immutable entries and idempotency keys |
| 3 Billing | Provider webhooks with signature verification; daily reconciliation job |
| 5 Security | Transaction limits, velocity rules, step-up authentication, audit log for money movements |
| 6 QA | Ledger property tests (balances always sum to zero), reconciliation tests, replay and idempotency tests |
