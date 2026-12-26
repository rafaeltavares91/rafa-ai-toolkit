---
name: verify-spec
description: Review an implementation diff against a feature spec or acceptance criteria. Check goal fulfillment, code quality and automated behavioral tests. Use for spec compliance reviews, including local changes and PRs. Skip spec drafting, generic code reviews and standalone test runs.
---

# Verify an implementation against its spec

Review and report. Leave code, tests, spec status and Git state unchanged. Follow project instructions. For Java, apply java-best-practices and java-testing-guidelines when available. This workflow also works independently.

## Establish the comparison

- Use the spec path, ID, revision or text supplied by the user. Use a clearly identified spec from the conversation or change when unambiguous. Otherwise ask which spec to use. If the diff edits the spec, flag weakened or removed requirements against the agreed version. Do not treat an unconfirmed change as approval.
- Honor the requested diff. For a PR or branch, compare the merge base with the target revision and review the resulting tree. For local work, inspect `git status --short --untracked-files=all`, `git diff HEAD` and relevant untracked files. Check staged and unstaged changes separately when needed. If the range is unclear or empty, ask for the base or patch before judging completion.
- Identify the snapshot under review. Distinguish unrelated local edits from the selected change. Use the available context around a supplied patch and disclose missing files or history.

## Trace each requirement

Read the spec before evaluating the implementation. Give every goal and explicit acceptance criterion a stable label using the spec's IDs or section and line numbers. Split compound requirements into independently checkable outcomes. When criteria are implicit, derive observable examples from the goals, constraints, failure modes and test plan. Mark inferences and unresolved ambiguities. Never invent thresholds or turn optional design suggestions into requirements.

For each outcome, follow a concrete input through the real entry point, guards, dependencies and observable result. Include relevant state changes and effects that must **not** happen. Check unchanged code for existing support and callers for regressions. Identify missing paths, partial handling and work outside agreed scope. For post-launch goals, verify measurement support now and reserve the outcome for production evidence.

## Review code quality independently

Even when the goals are met, inspect the diff in context. Compare before and after. Prioritize realistic failures in affected paths, including boundary values, authorization, data integrity, concurrency, retries, compatibility, performance and rollout. Check relevant threat mitigations and rollback assumptions. Assess design fit, complexity, duplication, naming and maintainability against project conventions. Explain the cost of each concern. Separate introduced defects from pre-existing limitations and optional improvements. Avoid speculative findings and style-only blockers.

## Verify automated behavior

- Search existing and changed tests. Inspect setup, actual execution path and assertions. Check removed or weakened tests. Match the test boundary to the promise. A unit test can prove a rule while persistence, HTTP or messaging guarantees may need an integration test.
- Ask which plausible regression would make the test fail. Check happy paths, boundaries and negative cases relevant to the spec. A test asserting an error response alone cannot establish that no write occurred. Mock interactions count only for the contract they actually demonstrate. Line coverage and test names alone prove no outcome.
- Run relevant project checks on the reviewed snapshot when permitted, starting with focused tests and expanding to affected suites, builds or static checks as warranted. Inspect test discovery, filters, skips and reports. Record commands, counts when available and failures. Distinguish skipped, cached, blocked or mismatched runs from fresh execution. Never credit results from a different tree.
- For weak or missing coverage, propose the smallest regression test with concrete setup, action and observable assertions. Explain what bug it would catch.

## Report in the conversation

Lead with a verdict, spec and diff scope. List findings by impact with severity, file and line, triggering scenario, expected versus actual behavior, consequence and suggested correction. Link to the requirement where applicable. State explicitly when no defects were found.

Include one row per outcome. Cite implementation locations and test names with the assertion each contributes. Keep implementation, coverage and execution independent.

| Goal or criterion | Expected behavior | Implementation evidence | Automated coverage | Execution |
| --- | --- | --- | --- | --- |
| ID | Observable result | Met / Partial / Missing / Unknown | Adequate / Weak / Missing / Unknown | Passed / Failed / Skipped / Unverified |

Summarize code quality separately. Finish with commands and results, remaining uncertainty and any post-launch checks. Use these verdicts, in order of precedence.

- **Needs changes** for a confirmed unmet requirement, material defect, relevant regression or missing or weak automated protection for required testable behavior.
- **Inconclusive** when evidence needed for a decision is unavailable, ambiguous or unexecuted. Explain what would resolve it.
- **Verified** when all pre-release requirements are satisfied, required behavioral tests demonstrably passed on the reviewed snapshot and no blocking quality findings remain.

Explain any inapplicable cells. Keep deferred production metrics visible without claiming they have been achieved.
