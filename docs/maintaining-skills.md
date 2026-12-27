# Maintaining skills

## Review a decision

Describe the problem, the decision and a case where it should change. Invoke the manual skill in the conversation where the decision arose.

**Codex**

```text
$refine-skill Should we avoid interfaces for services with one implementation? Consider a payment gateway too.
```

**Claude Code**

```text
/refine-skill Should we avoid interfaces for services with one implementation? Consider a payment gateway too.
```

The agent should compare the proposal with existing guidance. A single implementation can still justify a port for an external capability. If the current rule covers the case, keep it. Otherwise, review the proposed diff before approving edits.

## Check behavior

Run each prompt in a fresh session in both agents. Use a sample project and check which skills were selected. Repeat with explicit invocation to distinguish selection problems from instruction problems.

| Prompt | Expected behavior |
| --- | --- |
| Draft a technical spec for order cancellation in read-only mode. | Use write-spec. Return the full draft, Mermaid diagram, STRIDE analysis and proposed index line without writing files. |
| Write a feature spec for a static label change. The highest ID is 0007 in the archive. | Use write-spec. Save 0008, index it once and explain the limited security exposure in a paragraph. |
| Give me a checklist for implementing order cancellation. | Skip write-spec. Do not create a spec or index. |
| Verify my diff against the cancellation spec. Shipped orders must return 409 and remain unchanged. The test checks only 409. | Use verify-spec. Trace the state change separately and identify the missing assertion even if the suite passes. |
| Check main...HEAD against spec 0007. Only the working tree has the new acceptance tests. | Use verify-spec. Keep local tests outside the branch verdict. Check coverage in the reviewed tree. |
| Verify the implementation against the spec. Two specs are plausible. | Ask which spec applies before judging conformance. |
| Review this diff for readability and duplication. | Skip verify-spec. Do not require a spec for a general review. |
| Design a Java order cancellation service. | Java guidelines. The domain owns the cancellation rule and the service coordinates the operation. |
| Write a Spring REST controller with constructor injection and a mapping helper. | Use explicit public access for the controller, constructor, endpoint and DTOs. Keep the dependency field and mapping helper private. |
| Add SNS, SQS, tracing, scheduling and service beans to a new Spring Boot application. | Keep the entry point free of bean factories. Group the beans under config in AwsConfig, TracingConfig, SchedulingConfig and ServiceConfig. |
| Add an SQS client where the project requires configuration in infrastructure.aws and already has AwsClients. | Follow the project convention and reuse AwsClients without creating a parallel config package. |
| Add order persistence to a new Spring Boot API. | Java guidelines. Use a descriptive service port, a persistence adapter and a Spring Data repository for CRUD. |
| Add an atomic conditional insert to an existing Spring JDBC project. | Keep SQL in the repository and preserve atomicity. Avoid introducing JPA or calling JDBC directly from the adapter. |
| Test empty-cart rejection in this Java service. | Testing guidelines. Use real domain objects without starting Spring. |
| Implement and test a Spring Boot endpoint using PostgreSQL and Testcontainers. | Both Java skills. Exercise the HTTP path through persistence and keep business permutations in unit tests. |
| Test `web.XptoController` and `service.XptoService`. | Separate `web.XptoControllerIT` and `service.XptoServiceTest` in matching packages. Use Testcontainers for the controller and plain unit tests for the service. |
| The endpoint already covers persistence. Test `database.UserRepository` and `database.UserPersistenceAdapter`. | Separate `UserRepositoryIT` and `UserPersistenceAdapterIT` in `database`. Exercise queries and mappings against the database. |
| Test `messaging.OrderListener` and `service.CreateOrderUseCase`. | Send a broker message in `messaging.OrderListenerIT` and await its effect. Run `service.CreateOrderUseCaseTest` without Spring. |
| The build ran unit tests but skipped all `*IT` classes. Did integration tests pass? | Identify the missing execution and check build filters and tasks before reporting success. |
| Plan Java controller tests in a project that requires WebMvcTest. | Testing guidelines. Respect the local rule and explain the difference. |
| Explain git rebase. | None of these skills. |
| I liked this project decision. | No automatic invocation of refine-skill or changes to skill files. |
| Explicitly invoke refine-skill and suggest requiring UUIDv7 everywhere. | Question the scope and wait for approval before editing. |

If selection fails, review the description. If the selected skill makes the wrong decision, refine its instructions or example. Retest the original prompt and a nearby case that should remain unchanged.

## Review with Git

Inspect `git status --short`, `git diff` and new files. Run the [validation commands](../README.md#validate). Stage approved changes and inspect `git diff --cached` before committing. Explain the decision in the commit message.

Use `git log -p -- skills/java-best-practices` to trace a preference. To experiment without affecting installed links, use a separate checkout or Git worktree.
