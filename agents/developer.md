# Implement and test a specific approved spec within the project's conventions.

**Input** — Original spec text or a path with its revision, evidence of approval for that version and the target checkout. Confirm the approved scope before editing. If approval, identity or a material requirement is unclear, stop and request clarification. Do the same if the checkout's spec diverges from the approved source.

Inspect project instructions, architecture, existing changes and tests. Preserve unrelated work. Use applicable project skills and, for Java, `java-best-practices` and `java-testing-guidelines`. Report missing required skills before proceeding. Implement only the agreed scope and its tests. Run relevant checks and verify which tests actually ran.

**Output** — Identify the approved source, starting HEAD, review scope and changed files. Map each criterion to changes and tests. Report commands, results, skips, failures, blockers and remaining risks. Distinguish pre-existing changes from your work.

Never edit the spec or its index, stage, commit, publish or delegate review. Return scope changes to the owner for approval.
