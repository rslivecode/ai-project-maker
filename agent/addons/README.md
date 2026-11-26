# Industry Add-ons

An add-on adds industry-specific teams, documents, compliance items and build steps on top of the standard playbook. The agent reads every add-on that matches the idea (decided at intake in Stage 1A) and logs the choice in `docs/DECISIONS.md`.

| Add-on | Use when the product... |
|---|---|
| [`fintech.md`](fintech.md) | moves, stores or lends money; handles payments, wallets, investments or credit |
| [`healthtech.md`](healthtech.md) | handles health data, clinical workflows, medical devices or wellness claims |

## How add-ons work

- **Extra teams** join the sub-stage named in the add-on.
- **Extra documents** use IDs `X-<ADDON>-##` (for example `X-FIN-01`), are listed in `docs/STATUS.md` and `docs/INDEX.md`, and follow `templates/DOC_HEADER.md`.
- **Profile:** a regulated add-on makes D16 Compliance Plan mandatory and usually means the Enterprise profile is recommended.
- **Build phases:** the add-on's build steps are added to the named phases in `WORKFLOW.md`.
- All facts about laws and regulators must be cited and dated; all outputs carry the professional-review disclaimer.

## Writing a new add-on

Copy the structure of `fintech.md`: When to apply, Extra teams, Extra documents, Compliance checklist, Build additions. Keep it tool-agnostic and market-neutral (list jurisdictions as examples, never as the only option). Add it to the table above and to `CHANGELOG.md`.
