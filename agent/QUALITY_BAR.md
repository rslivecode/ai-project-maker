# QUALITY BAR

Defaults below can be changed per project only by a logged decision in `docs/DECISIONS.md`.

## Documents (Stages 1 and 2)

A document is done only if:

- [ ] Specific to this idea; no generic filler or unexplained placeholders.
- [ ] Uses the header and footer from `templates/DOC_HEADER.md`; complete structure; consistent terminology.
- [ ] Uses IDs from the scheme in `DOCUMENTS.md`; traceability holds (`BR-` → `FEAT-`/`US-` → `FR-`/`NFR-` → `TC-`).
- [ ] Every number shows its formula and inputs; every fact cites a source (`[n] Title, Publisher, URL, accessed YYYY-MM-DD`) or is marked `ASSUMPTION (unverified)` with an `ASM-` entry.
- [ ] Diagrams use Mermaid where they help.
- [ ] Risks, assumptions and open questions listed.
- [ ] Legal, Compliance, CA, Accountant, Finance, Billing, HR and Telecall documents carry the professional-review disclaimer from `RULES.md`.
- [ ] No secrets or real personal data.
- [ ] Consistent with other documents (pricing, scope, stack, brand, timeline, budget, headcount).
- [ ] `docs/STATUS.md`, `docs/INDEX.md` and `docs/CHANGELOG.md` updated.

## Build (Stage 3)

Each item needs **evidence** in the phase report: the command run and a short result summary.

| Area | Default target |
|---|---|
| Tests | All pass. Line coverage ≥ 80% on domain and business logic; every `FR-` in scope has at least one automated test. |
| Static checks | Lint, format, type check and build are clean; CI green. |
| Dependencies | No known critical or high vulnerabilities (`npm audit`, `pip-audit`, `osv-scanner` or equivalent). |
| Security | OWASP Top 10 and ASVS level 1 reviewed; secrets only in environment variables; security headers set; rate limiting on auth and public endpoints. |
| Accessibility | WCAG 2.2 AA; automated axe scan with zero serious or critical violations on key pages. |
| Web performance | Lighthouse ≥ 90 for Performance, Accessibility, Best Practices and SEO on key pages; LCP < 2.5 s, INP < 200 ms, CLS < 0.1 (p75). |
| API performance | p95 latency within the `NFR-` target in the SRS (default 300 ms for reads, 800 ms for writes). |
| Operations | Structured logs, error tracking, uptime and alert rules, automated backups with one tested restore, documented rollback, runbooks. |
| Delivery | Staging deployed and smoke-tested every phase; production deploy only after user approval. |
| Project files | `README.md`, `.env.example`, deploy guide, `AGENTS.md`, legal pages, analytics events present. |
| Launch | `docs/launch/LAUNCH_REPORT.md` with evidence for every acceptance criterion. |
