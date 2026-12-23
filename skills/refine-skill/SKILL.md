---
name: refine-skill
description: Explicitly propose a supervised improvement to a personal skill from a concrete decision, correction or recurring pattern. Use when the user invokes $refine-skill.
---

# Refine a personal skill

1. Identify the decision, its reason and a counterexample. Read relevant project instructions and the target skill including applicable references. Resolve the installed skill's symlink to find its maintained source. If the target is ambiguous, ask which skill the user means.
2. Compare the decision with existing guidance. Distinguish a personal preference from a project constraint or a one-off workaround. Recommend keeping local decisions local. If the rule already exists, explain where and stop unless a clarification would help.
3. Show a concise proposed diff, the affected file, any conflict and one example where the change would alter an agent's decision. Include a case where it should have no effect. Generalize private project details.
4. Stop before editing and ask for approval of the proposed diff. Invocation alone requests a proposal. If the user revises it, present the revised diff for approval.
5. After approval, check that the source still matches the proposal. Apply only the approved change in the maintained source. If the relevant content changed, reconcile and seek approval for any different edit. Follow repository instructions, validate the skill and report the result. Mention that linked installations reflect edits. Leave commits, publishing and installation to separate requests.
