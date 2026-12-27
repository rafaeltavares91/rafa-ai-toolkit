# Architecture

## Put decisions near the data they protect

Keep invariants in domain objects and use services to coordinate multiple objects or external calls. Introduce a value object when it prevents invalid states or confusion between similar values.

```java
public record Quantity(int value) {
    public Quantity {
        if (value < 1) {
            throw new IllegalArgumentException("Quantity must be positive");
        }
    }
}
```

Use this shape only when the business rule requires positive quantities. A stock adjustment may legitimately be negative. Keep transport validation at the boundary and ensure non-HTTP callers also respect domain invariants.

## Let use cases own their external dependencies

- **Dependency direction.** Keep services framework-independent. Never import infrastructure classes into services. Controllers and listeners call concrete services directly.
- Define ports in `service.port` only for external capabilities the use case needs, even with a single implementation. Use domain and plain Java types.
- Implement ports in infrastructure packages such as `client`, `cache` or `database`. Inject implementations through constructors and wire them outside the service. Prefer concrete classes elsewhere.

## Organize Spring bean configuration by responsibility

Keep the `@SpringBootApplication` class focused on startup. Put explicit `@Bean` methods in dedicated `@Configuration` classes under the application's `config` package. Group related beans by responsibility and reuse existing configuration classes where appropriate.

- `AwsConfig` defines AWS SDK clients such as `SnsClient` and `SqsClient`.
- `TracingConfig` defines the tracer provider and tracer.
- `SchedulingConfig` owns `@EnableScheduling` and the task scheduler.
- `ServiceConfig` wires framework-independent services to their ports.

When moving existing beans, preserve names, qualifiers, conditions and lifecycle settings. Check that Spring discovers the configuration and each bean is registered once.

## Separate persistence ports from repositories

- Name ports after the capability they provide, e.g. `OrderPersistencePort` or `LoadOrderPort`. Avoid bare plurals like `Orders` and vendor-based names like `PostgresOrders`.
- Implement the port in `OrderPersistenceAdapter`. Map domain and persistence types there and delegate database access to `OrderRepository` in `database.repository`.
- Prefer Spring Data repositories for routine CRUD in new Spring projects. Respect the existing persistence stack. Keep `JdbcClient` and custom SQL in repository implementations, preserving atomic operations such as conditional inserts and row locking.

## Keep infrastructure concerns at the boundaries

- **Transaction boundaries.** Group database changes that must succeed or fail together in one short transaction. Manage it in infrastructure and avoid remote calls inside it.
- **Explicit mapping.** Convert between domain types and DTOs, messages or persistence entities at each respective boundary. Keep these external representations out of services.
- **Error translation.** In port implementations, translate infrastructure exceptions into errors the service understands. Preserve the original cause.
