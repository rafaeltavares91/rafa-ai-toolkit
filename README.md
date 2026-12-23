# Personal AI Skills

Reusable engineering preferences for Codex and Claude Code. Review the [Java style](skills/java-best-practices/references/coding-style.md), [architecture](skills/java-best-practices/references/architecture.md), [unit testing](skills/java-testing-guidelines/references/unit-testing.md) and [integration testing](skills/java-testing-guidelines/references/integration-testing.md) guidelines before installing them across projects.

| Skill | Invocation | Codex | Claude Code |
| --- | --- | --- | --- |
| [Java best practices](skills/java-best-practices/SKILL.md) | Automatic or explicit | `$java-best-practices` | `/java-best-practices` |
| [Java testing guidelines](skills/java-testing-guidelines/SKILL.md) | Automatic or explicit | `$java-testing-guidelines` | `/java-testing-guidelines` |
| [Refine a skill](skills/refine-skill/references/workflow.md) | Explicit only | `$refine-skill` | `/refine-skill` |

## Install

Run one of these commands from the repository root with Bash. The default installs all skills for both agents. Pass skill names to install a subset.

```bash
./scripts/install.sh
./scripts/install.sh --agent codex
./scripts/install.sh --agent claude
./scripts/install.sh --agent both refine-skill
```

The installer links this checkout into [Codex](https://developers.openai.com/codex/skills/) at `~/.agents/skills/` and [Claude Code](https://code.claude.com/docs/en/skills) at `~/.claude/skills/`. It preserves existing destinations and skips matching links. Keep the checkout in place. Local edits affect linked installations even before commit. Start a fresh session to check discovery.

To uninstall, inspect the link with `ls -l ~/.claude/skills/refine-skill`. If it points to this checkout, run `unlink ~/.claude/skills/refine-skill`. Substitute the appropriate agent directory and skill name.

## Validate

```bash
./scripts/validate.sh
python3 scripts/test-install.py
```

Validation uses Python 3 with PyYAML or `uv`, which may download PyYAML. The Codex skill-creator validator runs when available. Installation tests use temporary home directories.

See [Creating skills](docs/creating-skills.md) and [Maintaining skills](docs/maintaining-skills.md) for examples and behavioral checks.
