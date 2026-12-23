# Integration tests

## HTTP endpoints

For Spring Boot APIs, prefer exercising the HTTP contract through the controller, real service and persistence. Use the project's Spring test setup, database engine and migrations. For PostgreSQL projects with Testcontainers, start PostgreSQL and apply the real migrations before exercising the endpoint. Keep external third-party services controlled.

For a create endpoint, submit a valid request, check the documented status and response, then verify the relevant persisted state. For a rejected request, check the error contract and absence of unintended writes. Leave exhaustive business permutations to focused unit tests. Respect a project's explicit slice-test policy.

## HTTP clients

Exercise the real client against a stub server or a test double such as Spring's `MockRestServiceServer`. Check the request method, URI, relevant headers and serialized body. Verify response mapping and how the client handles malformed payloads, error statuses and timeouts. Use a local server with delayed responses to test actual timeout settings.

## Persistence

Rely on application integration coverage for ordinary CRUD. Add a dedicated database test for custom queries, constraints, complex mappings, locking or transaction behavior that application tests cannot reliably isolate. For example, insert rows on both sides of a time cutoff and exactly at the boundary. Assert which rows the query returns. Flush or commit when the database enforces the behavior at that point.

For rollback guarantees, trigger a failure after the first write and verify from a separate transaction that no partial changes survived.

## Infrastructure and verification

Use real infrastructure through Testcontainers when its behavior matters and the project supports it. For SNS/SQS routing, exercise the project's LocalStack topology and observe delivery with a bounded wait. Avoid fixed sleeps.

Prefer the *IntegrationTest suffix for container-backed tests when compatible with test discovery. Inspect build filters before naming a class. If Docker or another dependency is unavailable, run the independent checks and report which behavior remains unverified.
