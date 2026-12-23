---
name: java-testing-guidelines
description: Choose coverage, write or review Java tests, including tests accompanying production changes, regressions, Spring APIs, persistence and messaging. Use for Java test design and failures, excluding unrelated build or infrastructure setup.
---

# Java testing decisions

Check local instructions, existing fixtures, build tasks and required coverage. Follow explicit project requirements over these preferences and flag material conflicts.

Identify the observable failure each test should catch. Pick the smallest scope that can reproduce it.

- For domain invariants, services, mapping or coordination, read [Unit tests](references/unit-testing.md).
- For HTTP contracts, database behavior, messaging infrastructure or container setup, read [Integration tests](references/integration-testing.md).
- For changes across layers, use both. Give each assertion a clear owner.

For a bug, reproduce the failure before fixing it when practical. Run focused checks first and expand to relevant integration tasks where boundaries change. Report commands, failures and skipped checks. Avoid adding tests solely to increase a percentage.
