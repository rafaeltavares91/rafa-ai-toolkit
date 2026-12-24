---
name: java-testing-guidelines
description: Plan, organize, name, write or review Java unit and integration tests for services, use cases, controllers, repositories, messaging, HTTP clients and architecture rules. Diagnose test failures, excluding unrelated build or infrastructure setup.
---

# Java testing decisions

Check local instructions, existing fixtures, build tasks and required coverage. Follow explicit project requirements over these preferences and flag material conflicts.

## Match each test to its production class

Mirror the production module, package declaration and directory path under the appropriate test source root. Give each class under test its own test class. Append `Test` for unit tests or `IT` for integration tests to the exact production class name. Never group unrelated tests in a root package or a feature-wide integration class.

| Production class | Test class | Scope |
| --- | --- | --- |
| `web.XptoController` | `web.XptoControllerIT` | HTTP through real application components with Testcontainers |
| `database.repository.OrderRepository` | `database.repository.OrderRepositoryIT` | Queries against the real database engine |
| `database.OrderPersistenceAdapter` | `database.OrderPersistenceAdapterIT` | Persistence behavior and mappings |
| `service.OrderService` | `service.OrderServiceTest` | Unit |
| `service.CreateOrderUseCase` | `service.CreateOrderUseCaseTest` | Unit |
| `messaging.OrderListener` | `messaging.OrderListenerIT` | Broker delivery through observable effects |
| `messaging.OrderPublisher` | `messaging.OrderPublisherIT` | Actual publication and routing |

- For domain, service and use case tests, read [Unit tests](references/unit-testing.md).
- For controllers, persistence, messaging and HTTP clients, read [Integration tests](references/integration-testing.md).
- Cover each affected layer separately. Share container setup and fixtures across test classes. Keep business permutations in unit tests.
- For stable dependency rules, use ArchUnit when the build does not already enforce them. For example, prevent services from importing infrastructure classes.

## Write readable, independent tests

- Name test methods after the expected behavior and condition, e.g. `rejectsCancellationAfterShipment`.
- Group Arrange, Act and Assert with whitespace. Skip redundant section comments.
- State expected outcomes directly. Avoid conditional assertions and reimplementing production logic.
- Use `@ParameterizedTest` when only inputs and expected results vary.
- Use factories or builders for repeated setup. Keep scenario-specific values visible in the test.
- Ensure each test passes alone and in any order. Isolate mutable state and clean up shared resources.

## Verify failures and discovery

When a dependency fails midway, assert which effects remain. Where retries are supported, repeat the operation and verify the promised idempotency guarantees.

Check source sets, build filters and test tasks for both suffixes. Verify the expected classes ran in the test results. Report skipped or undiscovered tests explicitly.

For a bug, reproduce the failure before fixing it when practical. Run focused checks first and expand to relevant integration tasks where boundaries change. Report commands, failures and skipped checks. Avoid adding tests solely to increase a percentage.
