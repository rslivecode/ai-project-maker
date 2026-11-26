# Contributing

Thanks for helping! This repository is Markdown only (plus one Python check script), so contributions are prompts, playbook rules, teams, documents, templates, add-ons and examples.

Read [AGENTS.md](AGENTS.md) first: it is the maintainer guide with the file map and the rules for changes.

## Ways to contribute

- Improve prompts in `prompts/`.
- Refine rules in `agent/` (playbook, teams, documents, quality bar, profiles).
- Add industry add-ons under [`agent/addons/`](agent/addons/README.md) (for example edtech, govtech, marketplace).
- Improve templates in `templates/` or the sample in `examples/`.
- Fix typos, translate docs, report issues.

## Guidelines

1. Open an issue first for large changes.
2. Keep instructions beginner friendly, unambiguous and tool-agnostic (they must work in any AI agent).
3. Rules live only in `agent/`; prompts and the README point to them. Keep `README.md`, `agent/` and `prompts/` consistent.
4. Run the checks locally:

   ```bash
   python scripts/check.py
   npx markdownlint-cli2 "**/*.md"
   ```

5. For behavior changes, run the flow with at least one agent on a sample idea (see [TESTING.md](TESTING.md)) and describe the result in the PR.
6. Update `CHANGELOG.md` and, for releases, `VERSION`.
7. Use Conventional Commit messages (`feat:`, `fix:`, `docs:`, `chore:`); one topic per pull request.

By contributing you agree your work is licensed under the MIT License. Follow the [Code of Conduct](CODE_OF_CONDUCT.md).
