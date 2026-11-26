# Add-on: Healthtech

## When to apply

The product stores or processes health data, supports clinical workflows (appointments with clinicians, prescriptions, records), connects to medical devices, or makes health or wellness claims.

## Extra teams

| Team | Sub-stage | Mission |
|---|---|---|
| Clinical Lead | 1B | Clinical safety, workflows, terminology, review of health claims |
| Privacy Officer | 1D | Health-data privacy program, consent, data subject rights, breach process |

## Extra documents

| ID | Document | Path | Owner | Must include |
|---|---|---|---|---|
| X-HLT-01 | Health Data Regulatory Map | `docs/legal/x-hlt-01-regulatory.md` | Privacy Officer | applicable laws per market (for example HIPAA, GDPR special-category data, DPDP, national digital-health rules), cited sources |
| X-HLT-02 | Clinical Safety Case | `docs/product/x-hlt-02-clinical-safety.md` | Clinical Lead | hazards, risk controls, whether software may qualify as a medical device |
| X-HLT-03 | Consent and Data Sharing Design | `docs/tech/x-hlt-03-consent.md` | Backend Developer | consent records, purpose limitation, sharing with providers, audit trail |

## Compliance checklist (verify per market and cite sources)

- [ ] Health data classified as sensitive or special-category; lawful basis and explicit consent defined.
- [ ] Business associate or data processing agreements with every vendor that touches health data.
- [ ] Medical-device or software-as-a-medical-device status assessed; avoid diagnostic claims unless approved.
- [ ] Encryption at rest and in transit, access logging, minimum-necessary access.
- [ ] Data residency, retention and breach-notification timelines mapped.

## Build additions

| Phase | Addition |
|---|---|
| 1 Foundations | Field-level encryption for health data; role-based access with audit log |
| 5 Security | Consent enforcement checks, access reviews, break-glass access with alerts |
| 6 QA | Tests proving that data is not visible without consent and the audit log is complete |
| 7 Production infrastructure | Hosting region matches residency rules; vendor agreements in place before go-live |
