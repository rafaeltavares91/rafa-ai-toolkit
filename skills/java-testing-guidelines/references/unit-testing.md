# Unit tests

## Domain

Construct real domain objects. Exercise their public behavior, including meaningful boundaries and rejected transitions. Assert the result or state callers observe. For an order cancellation rule, cover cancellation while pending and rejection after shipment. Avoid testing private helpers or trivial generated accessors.

## Services

Instantiate the service directly without starting Spring. Use the project's test stack, favoring JUnit, AssertJ and Mockito where already available. Use fixed inputs and a fixed Clock for time-dependent behavior.

Mock only external collaborators that need isolation. Use real domain objects and avoid deep stubs. Verify interactions only when they express a business guarantee.

For a checkout that must never charge an empty cart, the missing interaction is itself a business guarantee. An illustrative test with an existing fixture might look like this.

```java
@Test
public void rejectsEmptyCartBeforeCharging() {
    var cart = Cart.empty();

    assertThatThrownBy(() -> checkout.submit(cart))
        .isInstanceOf(EmptyCartException.class);

    verifyNoInteractions(paymentGateway);
}
```

If the contract forbids only charging, verify that specific operation instead. Avoid locking down incidental call order or every repository interaction.

## Messaging

Exercise payload conversion and handler decisions with representative messages. Cover malformed inputs or duplicates where the application owns that behavior. A mocked publisher can prove a publishing decision. Use a broker test for delivery semantics.
