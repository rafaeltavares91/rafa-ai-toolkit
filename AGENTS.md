# Maintaining personal skills

- Write all repository content and script messages in English. Keep instructions concise and compatible with Codex and Claude Code.
- Treat project conventions as evidence for a proposal. Only promote a preference when the owner approves it. Preserve explicit exceptions and explain consequential changes.
- Keep each decision in one place. Link optional references from SKILL.md and keep installed skills usable without access to the original Java projects.
- Respect project instructions over personal defaults. Keep private details and credentials out of examples.
- Keep refine-skill explicit-only. Preserve invocation policies unless the owner requests a change.
- Run ./scripts/validate.sh after skill edits and python3 scripts/test-install.py after installer changes. Check relevant positive and negative prompts in docs/maintaining-skills.md. Distinguish static checks from observed model behavior.
- Do not install globally, commit or publish as part of revising a guideline unless requested.
