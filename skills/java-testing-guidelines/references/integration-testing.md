# Integration tests

Start required dependencies with Testcontainers, including the project's database engine, migrations and messaging infrastructure. Use real application components. Stub only external systems that cannot reasonably run locally, such as third-party APIs.

## Controllers

Send HTTP requests through the running application. Exercise routing, validation, the real service and persistence. Assert the status, response contract and relevant state changes. For rejected requests, check the error contract and absence of unintended writes.

## Persistence

Test repositories and other persistence classes directly against the database. Seed matching and nonmatching rows, execute the actual queries and verify results or stored changes. Cover relevant filters, ordering, boundaries, constraints and locking. Check domain-to-entity mappings through the adapter. Controller coverage alone is insufficient.

Flush or commit when required to expose database behavior. For rollback guarantees, trigger a failure after a write and verify from a separate transaction that no partial changes survived.

## Messaging and listeners

Exercise messaging components through a containerized broker or a local emulator such as LocalStack for SNS/SQS. For publishers, consume from the destination and verify routing, headers and payload.

For listeners, send a representative message to the configured queue or topic. Let the running listener deserialize and process it through the real service. Await observable effects such as a database change or an outgoing message with a bounded timeout. Avoid direct listener calls, mocked handlers and fixed sleeps. Cover duplicates, retries or dead-letter routing when part of the contract.

## HTTP clients

Exercise the real client against a stub server or a test double such as Spring's `MockRestServiceServer`. Check the request method, URI, relevant headers and serialized body. Verify response mapping and how the client handles malformed payloads, error statuses and timeouts. Use a local server with delayed responses to test actual timeout settings.
