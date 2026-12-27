---
name: java-best-practices
description: Apply Rafael's Java style and design preferences when implementing, refactoring, designing or reviewing Java production code. For test strategy or test-only changes, use java-testing-guidelines.
---

# Java design and implementation

Read the project's instructions, Java version, neighboring code and relevant tests. Follow local requirements over personal defaults and mention meaningful conflicts. Limit changes to the requested behavior.

- For implementation, access modifiers and readability, read [Coding style](references/coding-style.md).
- For business rules, service boundaries, Spring bean configuration, persistence, repository design, DTOs or dependencies, read [Architecture](references/architecture.md).
- When the task also involves tests, apply java-testing-guidelines if available.

Explain significant design choices in terms of the requirement they address. Avoid reorganizing existing modules or introducing a framework just to follow a preference. Run the project's relevant checks and report any gaps.
