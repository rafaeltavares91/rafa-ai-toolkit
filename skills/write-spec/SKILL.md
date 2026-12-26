---
name: write-spec
description: Draft or revise a concise engineering design spec before implementation. Use when the user wants a feature spec or technical design document for review. Skip ordinary task planning, implementation checklists and standalone API schemas.
---

# Write a technical spec

Read project instructions, nearby specs and the code affected by the request. Follow project conventions first. Resolve questions from available evidence and ask about missing decisions that would materially change the design. Label assumptions and proposed targets. Never invent measurements, reviewers or approvals.

## Prepare the draft

- For a revision, keep the existing ID and path. Preserve agreed decisions and flag any divergence between the design and current behavior.
- For a new spec, propose `specs/NNNN-feature-name.md` with a short kebab-case slug. Start at `0001` or increment the highest ID found in the index, active specs, archive and available Git history. Never fill gaps or reuse an ID.
- Use the [spec template](assets/spec-template.md) in order. Aim for one to three pages. Replace all prompts and the sample diagram with project details. Explain briefly when a design section does not apply.
- Always fill the threat model using the [STRIDE template](assets/threat-model.md). If there is no realistic security exposure, one paragraph explaining which inputs, permissions and trust boundaries remain unchanged is enough.
- Check that each goal has a test and a post-launch signal, that the diagram agrees with the interfaces, and that at least one credible alternative lost for a concrete reason.

## Deliver the spec

In read-only planning mode, return the proposed path, full Markdown draft and proposed index line in the response. Leave the repository untouched. Treat the number as provisional.

When writes are allowed and requested, recheck the number before saving. For a new spec, copy the template to the unused path and fill it in. Create `specs/README.md` if missing. Keep one linked line per spec, updating it in place on revision. Verify the link and status. For example,

```markdown
- [0001 — Order cancellation](0001-order-cancellation.md) — Draft
```

Keep the spec separate from implementation. Recommend a small spec-only pull request for review before coding. Publish only when authorized.

Start at **Draft**. Update the spec and index together as review and delivery are confirmed. Use **In review**, **Accepted**, then **Implemented**, or **Rejected** or **Superseded** with a link to the replacement when applicable. After shipping, leave the implemented spec in place or move it to `specs/archive/` and repair links according to project practice.
