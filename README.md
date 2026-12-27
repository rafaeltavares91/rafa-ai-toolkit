# Rafa AI Toolkit

Reusable engineering preferences for Codex and Claude Code. Review the [Java style](skills/java-best-practices/references/coding-style.md), [architecture](skills/java-best-practices/references/architecture.md), [unit testing](skills/java-testing-guidelines/references/unit-testing.md) and [integration testing](skills/java-testing-guidelines/references/integration-testing.md) guidelines before installing them across projects.

| Skill | Invocation | Codex | Claude Code |
| --- | --- | --- | --- |
| [Java best practices](skills/java-best-practices/SKILL.md) | Automatic or explicit | `$java-best-practices` | `/java-best-practices` |
| [Java testing guidelines](skills/java-testing-guidelines/SKILL.md) | Automatic or explicit | `$java-testing-guidelines` | `/java-testing-guidelines` |
| [Write a technical spec](skills/write-spec/SKILL.md) | Automatic or explicit | `$write-spec` | `/write-spec` |
| [Verify a spec](skills/verify-spec/SKILL.md) | Automatic or explicit | `$verify-spec` | `/verify-spec` |
| [Refine a skill](skills/refine-skill/references/workflow.md) | Explicit only | `$refine-skill` | `/refine-skill` |

For a design review, try `$write-spec Draft a spec for cancelling an order before dispatch.` In read-only mode, the draft and index entry appear in the conversation. The bundled templates draw on M2LabOrg's [spec](https://github.com/M2LabOrg/agent-skills/blob/main/spec-before-code/assets/spec-template.md) and [threat model](https://github.com/M2LabOrg/agent-skills/blob/main/spec-before-code/assets/threat-model.md).

After implementation, run `$verify-spec Review my local changes against specs/0001-order-cancellation.md.` For committed work, specify the range, for example `/verify-spec Review main...HEAD against specs/0001-order-cancellation.md.` The report maps each goal and acceptance criterion to code, automated assertions and test results.

## Optional agents

Use [Planner](agents/planner.md), [Developer](agents/developer.md) and [Reviewer](agents/reviewer.md) in separate sessions. See [Installing and running agents](docs/agents.md) for native configuration, prompts and handoffs.

For a Java project on GitHub, the [Actions pilot](automation/README.md) opens a spec PR from a labeled issue and runs implementation and independent review after you merge the spec.

From the target repository, run `../rafa-ai-toolkit/scripts/install.sh --with-agents --workflows` to install all skills and agents and copy both workflows for review and commit. This example assumes sibling checkouts. Use `--workflows` alone for the workflows only.

```bash
./scripts/install.sh --local ../my-project --with-agents
```

## Install

By default, the installer links all skills for both providers into the **current Git repository**, even from a subdirectory. From the target project, run the installer by path, for example `~/Documents/Repos/rafa-ai-toolkit/scripts/install.sh`.

From this checkout, select another repository with `--local`. Put options before skill names.

```bash
./scripts/install.sh --local ../my-project
./scripts/install.sh --local ../my-project java-best-practices java-testing-guidelines
./scripts/install.sh --local ../my-project --agent claude refine-skill
./scripts/install.sh --global --agent codex
```

Local links live in `.agents/skills/` for [Codex](https://developers.openai.com/codex/skills/) and `.claude/skills/` for [Claude Code](https://code.claude.com/docs/en/skills). The installer adds only their exact paths to Git's local `info/exclude` to keep personal links out of commits. Shared `.gitignore` files stay unchanged.

Only `--global` installs under your home directory. Existing global installations remain active. Keep this checkout in place since edits affect linked installations immediately. Start a fresh session to check discovery.

To uninstall, inspect the link from the target repository with `ls -l .claude/skills/refine-skill`. If it points to this checkout, run `unlink .claude/skills/refine-skill` and remove the matching rule from the file printed by `git rev-parse --git-path info/exclude`. Adjust the path for the agent and skill.

## Validate

```bash
./scripts/validate.sh
python3 scripts/test-install.py
```

Validation uses Python 3 with PyYAML or `uv`, which may download PyYAML. The Codex skill-creator validator runs when available. Installation tests use Python 3.11+ for TOML parsing and temporary home directories.

See [Creating skills](docs/creating-skills.md) and [Maintaining skills](docs/maintaining-skills.md) for examples and behavioral checks.
