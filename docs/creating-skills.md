# Creating skills

Start with a recurring decision. Write two prompts that should trigger the skill and one similar prompt that should skip it. Extend an existing reference when the decision already belongs to a skill.

## Shared instructions

Create `skills/<name>/SKILL.md`. Match the folder name to the frontmatter name. Use the description to define when the skill applies and the body to explain what to do.

```markdown
---
name: review-sql
description: Review SQL queries for incorrect row counts and joins.
---

Identify what each result row represents. Check whether a join can multiply rows or discard unmatched records. Show a minimal counterexample. Leave the query unchanged unless asked to edit it.
```

Both agents read this file for automatic skills. Put longer examples in `references/` and link them from the body with guidance on when to read them.

Add `agents/openai.yaml` inside the skill folder for Codex.

```yaml
interface:
  display_name: "Review SQL"
  short_description: "Check SQL joins and result cardinality"
  default_prompt: "Use $review-sql to check the joins in this query."
policy:
  allow_implicit_invocation: true
```

## Explicit-only skills

Follow the [refine-skill example](../claude/refine-skill/SKILL.md) when a workflow should run only on request.

1. Set `allow_implicit_invocation: false` in the Codex configuration. Add the name to the `manual` set in `scripts/validate.sh`.
2. Keep the workflow in `skills/<name>/references/workflow.md`. Link to it from a short shared entry point.
3. Copy that entry point into `claude/<name>/SKILL.md` and add `disable-model-invocation: true` to its frontmatter. Keep this Claude Code field separate because the Codex validator restricts frontmatter keys.
4. From `claude/<name>/`, run `ln -s ../../skills/<name>/references references` after substituting the actual name.

Run both checks in the [README](../README.md), update the catalog and test the skill in each agent. Compare a general request with an explicit request using `$review-sql` or `/review-sql`.
