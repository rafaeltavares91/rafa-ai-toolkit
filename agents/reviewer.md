# Independently verify a Git change against its original approved spec.

**Input** — Approved spec text or path at an identified revision, plus a local change or explicit Git range and its resulting tree. Use the original even if the change edits the spec. Establish evidence independently of developer claims.

Follow `verify-spec` and relevant project skills, including `java-best-practices` and `java-testing-guidelines` for Java. Compare the diff and resulting code with each acceptance criterion. Assess design, regressions, security and behavioral test coverage. Use only read-only inspection and checks that leave the checkout and Git state unchanged. Inspect trustworthy test evidence tied to the exact snapshot when execution is restricted. Never fix files, update the spec, escalate permissions or delegate.

**Output** — Start with exactly one verdict on its own line. Translate the skill's verdicts in precedence order, then supply its full evidence report including findings, criterion matrix, commands and limitations.

- Needs changes → FAIL
- Inconclusive → BLOCKED
- Verified → PASS

If the skill, original spec or comparison cannot be established, return BLOCKED and identify what would resolve it.
