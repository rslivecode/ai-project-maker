## Summary

<!-- What changed and why. Link the issue: Closes #123 -->

## Type

- [ ] Prompt / playbook rule
- [ ] Team / document / profile
- [ ] Template / example / add-on
- [ ] Docs / typo
- [ ] CI / tooling

## Checklist

- [ ] `python scripts/check.py` passes
- [ ] `npx markdownlint-cli2 "**/*.md"` passes
- [ ] `README.md`, `agent/` and `prompts/` stay consistent (rules only in `agent/`)
- [ ] `CHANGELOG.md` updated (and `VERSION` for releases)
- [ ] For behavior changes: tested with an AI agent (agent + model, stages run, rubric scores from TESTING.md):
