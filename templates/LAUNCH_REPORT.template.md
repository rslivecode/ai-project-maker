# LAUNCH_REPORT Template

Created in the last build phase as `PROJECT_ROOT/docs/launch/LAUNCH_REPORT.md`.

---

````markdown
# Launch Report: {{PROJECT_NAME}}

- Date: {{YYYY-MM-DD}}
- Version / commit: {{GIT_TAG_OR_SHA}}
- Production URL(s): {{URLS}}

## Summary

{{WHAT_WAS_BUILT_IN_5_LINES}}

## Acceptance evidence

| Criterion (ID) | Evidence (command, result, link) | Status |
|---|---|---|
| FR-001 | `npm test -- auth` 42 passed | Pass |
| NFR-003 | Lighthouse Performance 94 on /pricing | Pass |

## Quality bar results

| Area | Target | Result | Evidence |
|---|---|---|---|
| Tests and coverage | ≥ 80% domain logic | | |
| Dependencies | no critical/high | | |
| Accessibility | WCAG 2.2 AA | | |
| Performance | Lighthouse ≥ 90 | | |
| Backups | restore tested | | |

## Deploy and rollback

- Deploy: {{STEPS_OR_LINK_TO_DEPLOY_GUIDE}}
- Rollback: {{STEPS}}

## Manual go-live actions left for the user

- [ ] {{ACTION}} (why the agent could not do it)

## Known issues and next steps

- {{ISSUE}}
````
