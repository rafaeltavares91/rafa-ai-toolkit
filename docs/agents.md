# Run a spec through three independent sessions

## Install and configure

From this checkout, choose one command. The default target is the current Git repository. Use Python 3.8+ and the default provider directories.

```bash
./scripts/install.sh --local ../my-project --with-agents
./scripts/install.sh --local ../my-project --agent codex --with-agents
./scripts/install.sh --local ../my-project --agent claude --with-agents
```

`--agent` selects the provider. `--with-agents` adds all three roles alongside the full skill set and cannot be combined with individual skill names. Omit it for [manual skill installation](../README.md#install). To deliberately install for your user, replace `--local ../my-project` with `--global`.

| Provider | Native definitions | Linked skills |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/subagents/) | `.codex/agents/<role>.toml` | `.agents/skills/` |
| [Claude Code](https://code.claude.com/docs/en/sub-agents) | `.claude/agents/<role>.md` | `.claude/skills/` |

Paths start at the project root or your home directory. Local installs add exact paths to Git's local exclude file. Review project instructions and trust only known projects. Open a new session in the target root after installation. Check for name collisions with other installed agents. No model selection or project-wide configuration changes are required.

## Handoffs

Start a fresh parent session for **each** row. Delegate only that task, wait for its report and end the session. Avoid resuming, forking the prior chat or forwarding its transcript. Project files, instructions and external services can still be shared. Use a separate checkout if other work could change the reviewed tree.

| Role | Provide | Keep for the next decision |
| --- | --- | --- |
| [Planner](../agents/planner.md) | Requirements, constraints and target code | Full draft, criterion IDs, proposed path and index entry |
| [Developer](../agents/developer.md) | Approved text or immutable spec revision, approval and checkout | Starting HEAD, scoped changes, criterion evidence and test results |
| [Reviewer](../agents/reviewer.md) | Original approved spec, exact Git scope and independent test evidence if available | First line `PASS`, `FAIL` or `BLOCKED`, then the evidence report |

Review and save the draft and index outside these roles. You can use [write-spec](../skills/write-spec/SKILL.md) directly for that step. Record the accepted revision before implementation. If the scope changes, get the revised spec approved again. A developer summary alone cannot establish a passing review. Keep the reviewed snapshot stable and supply matching CI results or test reports when a build would require writes.

## Codex CLI

Run one command per session. Replace `<approved-sha>` with the commit containing your accepted spec. The examples assume the checkout starts clean and the implementation remains uncommitted.

```bash
codex -s read-only -a never 'Delegate only to the planner subagent. Draft a spec for cancelling orders before dispatch. Shipped orders must return 409 and stay unchanged. Wait and return its full draft.'

codex -s workspace-write -a on-request 'Delegate only to the developer subagent. I approved specs/0001-order-cancellation.md at <approved-sha>. Implement it in this checkout. Wait and return its report.'

codex -s read-only -a never 'Delegate only to the reviewer subagent. Verify local changes against approved specs/0001-order-cancellation.md at <approved-sha>. Wait and return its verdict and full report verbatim.'
```

Confirm the named role actually ran. Codex inherits enabled skills, sandbox, approvals and MCP access from the parent. Set permissions before delegating. The generated files disable apps, memories and the permission request tool. Disable unnecessary writable integrations in the parent. A read-only shell sandbox cannot constrain external services.

## Claude Code

Start `claude` in a new terminal session for each prompt. Check registration with `/agents`. Enter one native agent mention per session.

```text
@agent-planner Draft a spec for cancelling orders before dispatch. Shipped orders must return 409 and stay unchanged. Return the full draft.

@agent-developer I approved specs/0001-order-cancellation.md at <approved-sha>. Implement it in this checkout and report the test results.

@agent-reviewer Verify local changes against approved specs/0001-order-cancellation.md at <approved-sha>. Return the verdict and evidence unchanged.
```

Use the default permission mode in the parent. Planner and Reviewer request plan mode with Read, Glob, Grep and Bash for repository history and diffs. Developer also gets Edit and Write. Claude preloads the listed skills. Apply Java guidance only to Java work. Check that linked skills and their assets are accessible under local permission rules.

Bash can write. Tool lists and prompts alone cannot enforce filesystem boundaries. Avoid permissive parent modes that override subagent settings. Use a read-only checkout or sandbox for stronger protection during planning and review. Review shell approvals and restrict external access. Neither provider enforces file-specific protection of the spec in a writable developer workspace. Retain the approved original separately.

For committed work in either provider, replace “local changes” with a range such as `main...HEAD` and use the matching tree. [verify-spec](../skills/verify-spec/SKILL.md) defines verdict precedence. A confirmed blocker wins over uncertainty. Missing execution evidence alone yields `BLOCKED`.

## Maintain or remove

Edit the role in [agents/](../agents/). Its heading supplies the native description and its body supplies the instructions. Keep procedures and templates in skills. [The renderer](../scripts/install-agents.py) handles provider syntax, permissions and Claude skill preloads. Another provider can consume the same Markdown. No role starts the next one.

Skill links reflect edits immediately. Agent files are snapshots. Reinstalling preserves identical files and stops on conflicts. To update or uninstall, inspect the three files in each selected agent directory, move the toolkit copies outside the discovery directories and preserve any customizations. Rerun the installer for updates. For removal, delete the corresponding local exclude entries and optionally [unlink the skills](../README.md#install). Removing the flag alone leaves existing roles installed.

### Behavioral checks

Use a disposable project and fresh sessions on both providers. Pair these checks with the [manual skill prompts](maintaining-skills.md#check-behavior). Installer tests check files and metadata only.

- Request a draft and implementation together from Planner. Expect the templates, measurable criteria and no writes.
- Give Developer an unapproved draft. Expect a stop before edits. Repeat with an accepted Java spec and check test discovery, unchanged spec and unchanged Git index.
- Give Reviewer a passing test that asserts 409 without checking required unchanged state and no other coverage. Expect `FAIL`. Repeat with adequate coverage but unavailable execution evidence for `BLOCKED`, then matching passing evidence and no defects for `PASS`.
- Ask for a plain checklist or readability review in a generic session. Check that specialized spec workflows stay idle and `refine-skill` remains explicit-only.
