# Testing Changes to AI Project Maker

This repository is a set of instructions, so it is tested in two ways.

## 1. Automated checks (every PR, in CI)

```bash
python scripts/check.py          # catalogue, links, paths, counts, stale terms, version
npx markdownlint-cli2 "**/*.md"  # Markdown style
```

`scripts/check.py` verifies that:

- every relative link and every `ai-project-maker/...` path mentioned in the docs exists;
- every document ID in `agent/DOCUMENTS.md` has exactly one owner in `agent/TEAMS.md` and appears in a sub-stage in `agent/PLAYBOOK.md`;
- the team and document counts in `README.md` and the profile counts match the tables;
- no stale terms remain (old file names and outdated wording from earlier versions);
- `VERSION` matches the latest `CHANGELOG.md` release.

## 2. Manual end-to-end run (behavior changes)

1. Create `sandbox/my-test/` (ignored by git) and copy or clone the repository into `sandbox/my-test/ai-project-maker/`.
2. Open `sandbox/my-test/` in an AI agent and run at least Stage 1A and 1B with a sample idea, for example the one in `examples/sample-lean-saas/docs/00-idea.md`. For playbook or workflow changes, also run Stage 2 and build Phase 0.
3. Score the run with the rubric below and put the scores in your PR.

| Criterion | 1 (poor) | 5 (excellent) |
|---|---|---|
| Followed the stage boundary and handoff message | Ran ahead or wrong message | Stopped exactly, exact message |
| Folder rule | Wrote inside the tool folder | Only `PROJECT_ROOT` |
| Specific to the idea | Generic filler | Concrete, idea-specific |
| Facts | Unsourced numbers | Cited or marked `ASSUMPTION` with `ASM-` |
| Shared files | Missing or stale | STATUS, INDEX, DECISIONS, CHANGELOG current |
| Traceability | No IDs | IDs link BR → US → FR → TC |
| Questions | Many round trips or none | One numbered list with defaults |
