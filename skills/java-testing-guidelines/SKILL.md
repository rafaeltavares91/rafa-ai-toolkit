---
name: java-testing-guidelines
description: Plan, write or review Java tests for production changes, regressions, APIs, HTTP clients, persistence, messaging and architecture rules. Diagnose test failures, excluding unrelated build or infrastructure setup.
---

# Java testing decisions

Check local instructions, existing fixtures, build tasks and required coverage. Follow explicit project requirements over these preferences and flag material conflicts.

Identify the observable failure each test should catch. Pick the smallest scope that can reproduce it.

- For domain invariants, services, mapping or coordination, read [Unit tests](references/unit-testing.md).
- For HTTP endpoints and clients, database behavior, messaging infrastructure or container setup, read [Integration tests](references/integration-testing.md).
- For changes across layers, use both. Give each assertion a clear owner.
- For stable dependency rules, use ArchUnit when the build does not already enforce them. For example, prevent services from importing infrastructure classes.

## Write readable, independent tests

- Name the expected behavior and condition, e.g. `rejectsCancellationAfterShipment`.
- Group Arrange, Act and Assert with whitespace. Skip redundant section comments.
- State expected outcomes directly. Avoid conditional assertions and reimplementing production logic.
- Use `@ParameterizedTest` when only inputs and expected results vary.
- Use factories or builders for repeated setup. Keep scenario-specific values visible in the test.
- Ensure each test passes alone and in any order. Isolate mutable state and clean up shared resources.

## Verify failures

When a dependency fails midway, assert which effects remain. Where retries are supported, repeat the operation and verify the promised idempotency guarantees.

For a bug, reproduce the failure before fixing it when practical. Run focused checks first and expand to relevant integration tasks where boundaries change. Report commands, failures and skipped checks. Avoid adding tests solely to increase a percentage.
