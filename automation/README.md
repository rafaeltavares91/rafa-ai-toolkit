# GitHub issue to reviewed implementation

Use this pilot in a trusted Java repository owned by your personal GitHub account. You create the issue, merge the spec PR and decide whether to merge the implementation. Each role runs in a fresh Codex CLI session on a GitHub-hosted runner.

## Setup

1. Make this version of the toolkit available on GitHub and record its full commit SHA. From the target repository, run the installer. This example assumes the toolkit checkout is a sibling directory.

   ```sh
   ../rafa-ai-toolkit/scripts/install.sh --workflows
   ```

   Add `--with-agents` to install all skills and agents locally in the same run. Use `--agent codex` with `--with-agents` to limit the local installation to Codex.

   Review and commit `.github/workflows/toolkit-spec.yml` and `.github/workflows/toolkit-code.yml`. The installer skips identical files and stops before copying if either destination conflicts. From the toolkit root, you can also use `./scripts/install.sh --local ../my-project --workflows`.

2. In the target repository's Actions settings, set the following repository variables and secrets.

   | Name | Kind | Value |
   | --- | --- | --- |
   | `TOOLKIT_REPOSITORY` | Variable | GitHub owner and repository, such as `example/skills` |
   | `TOOLKIT_SHA` | Variable | Full 40-character commit SHA containing this pilot |
   | `OPENAI_API_KEY` | Secret | API key for Codex CLI on the runner |
   | `TOOLKIT_TOKEN` | Secret | For a private toolkit, a token with read access to its contents |
   | `PILOT_TEST_COMMAND` | Optional variable | Trusted command for the project's tests, including any JDK setup |

   The default test command is `./mvnw test` when a Maven wrapper exists and `./gradlew test` otherwise. Use a command that exits nonzero on failure and leaves the checkout clean. The runner installs Codex CLI 0.180.0 and links the pinned toolkit's skills locally.

3. Allow GitHub Actions to create pull requests, enable Issues and create the `spec` label. Put both workflows on the default branch. The target must allow the Actions bot to push `toolkit/spec-*` and `toolkit/code-*`. Use a repository that supports draft PRs. Review the project's Codex configuration and test scripts before enabling the pilot. The agent job trusts the checkout and has access to the API key.

## Run

- Open an issue with the `spec` label or add it to your existing open issue. Include observable behavior, constraints and acceptance examples. If Planner asks a question, edit the issue body and remove and reapply the label. The workflow serializes planning and checks existing PRs, including closed ones. Use a fresh issue for a new attempt after closing a PR.
- Review the spec and its entry in `specs/README.md`. Keep the template, ID, path and `In review` status. Update the index title if you change the heading. Merge the PR yourself into the default branch to authorize implementation. An approval review alone does not start coding.
- Developer receives the merged SHA and approved path. The runner commits the implementation locally, executes the project tests and supplies the exit code and log tail to Reviewer. The publisher recreates the exact tested commit and adds a separate commit for the `Accepted` status in the spec and index. Record `Implemented` after delivery.
- A passing review and successful test command produce a PR ready for human review. A failed test, `FAIL` or `BLOCKED` produces a draft. A scope question or empty implementation produces an issue comment. The code PR links the spec PR and closes the issue on merge.

The publisher checks the issue and approval again before applying the patch. It rejects implementation changes to specs, GitHub workflows and agent configuration. The write token stays in the publishing job. The generation job uploads a patch and report for three days. Keep sensitive data out of issues, project output and reports.

## Recovery and verification

If the default branch moves during planning, reapply the label. If inputs change during generation, inspect the run and restart with the current inputs. If a push succeeds but PR creation fails, inspect the existing branch and recover the PR manually. Preserve the spec PR body marker `<!-- toolkit:spec:ISSUE_NUMBER -->` with the actual issue number. The workflow refuses to overwrite an existing branch.

GitHub limits workflow runs triggered by the built-in token. Check the target's required checks and start any pending CI runs before merging. See [GitHub's event rules](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/trigger-a-workflow).

Run `python3 automation/test_pilot.py` from a Git checkout. The tests use temporary repositories and simulated GitHub and agent responses. For a live check, use a disposable target, edit the spec before merging and compare the approved SHA and tested revision in the code PR. Check the [positive and negative prompts](../docs/maintaining-skills.md#check-behavior) in fresh sessions to observe skill selection.
