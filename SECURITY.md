# Security Policy

## Supported versions

| Version | Supported |
|---|---|
| 2.x | Yes |
| < 2.0 | No |

## Scope

This repository contains prompts and documentation, not runnable product code. Please report issues such as:

- prompt or rule designs that could make an agent leak secrets, run destructive or costly actions without approval, or follow injected instructions;
- templates that could lead generated projects into insecure defaults.

Projects generated with this tool get their own `SECURITY.md` and security plan (document D25).

## Reporting a vulnerability

Use GitHub's **Report a vulnerability** (Security tab → Advisories) to report privately. Please do not open public issues for security reports. We aim to respond within 7 days.

## For users

Never put secrets, API keys, passwords or real personal data in prompts, the idea form or generated `docs/`. Put secrets only in your project's local `.env` file.
