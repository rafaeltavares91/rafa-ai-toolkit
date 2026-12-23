# Coding style

## Visibility

- **Access modifiers.** Declare visibility explicitly. Use `public` for top-level types and externally called members. Prefer `private` for fields, helpers, internal constructors and nested implementation types. Avoid package-private access.
- **Spring controllers.** Make controllers, injection constructors, endpoint methods and request/response types `public`. Keep internal mapping helpers `private`.

## Readability

- **Naming.** Use English domain terms where the project allows it. Name methods after the action or decision they express. Follow the project formatter.
- **Control flow.** Use guard clauses for invalid inputs and early exits. Prefer a loop when a stream obscures branching or side effects.
- **Simplicity.** Give each method one job. Extract shared business rules when they change together. Avoid speculative abstractions. Comment on surprising constraints.

## Types and contracts

- **Type inference.** Use `var` when the initializer makes the type obvious. Keep it explicit when it clarifies a unit or unfamiliar return value.
- **Modern Java.** Use pattern matching and switch expressions when they simplify branching. Use sealed types for a deliberately closed set of variants. Respect the project's Java version.
- **Null safety.** Use `Optional<T>` for a single result that may legitimately be absent. Return empty collections for zero results. Preserve existing null contracts.
- **Collections.** Declare APIs with the narrowest suitable contract. Choose `List` for positional access, `Set` for uniqueness and `Map` for keyed lookup.
- **Immutability.** Prefer records for value carriers. Defensively copy mutable inputs. A final reference alone does not protect a collection.

```java
public record ImportBatch(List<String> rows) {
    public ImportBatch {
        rows = List.copyOf(rows);
    }
}
```

This assumes a non-null list with non-null elements. Use a regular class when identity or lifecycle requires it.

## Dependencies and state

- **Composition.** Prefer composition over inheritance for reuse. Keep required constructor-injected collaborators in final fields.
- **Concurrency.** Keep services stateless where possible. Keep request data local and coordinate access to unavoidable shared mutable state.
- **Date and time.** Use `java.time`. Choose `Instant` for a point in time, `LocalDate` for a calendar date and `Duration` for elapsed time. Inject `Clock` when behavior depends on the current time.

## Failures and resources

- **Exceptions.** Catch specific exceptions only where you can recover or translate them. Preserve the cause when wrapping failures in meaningful exceptions.
- **Resources.** Use try-with-resources for `AutoCloseable` resources the method owns. Leave borrowed resources open for their owner.
- **Logging.** Log a failure once with enough context to diagnose it. Exclude secrets and sensitive data.
