---
description: Extract specify and plan prompts from a completed story
argument-hint: <story-file-path>
---

Activate the requirements-kit skill in **Mode 4 — Spec-kit extraction**.

Read the reference files:
- `${CLAUDE_PLUGIN_ROOT}/skills/requirements-kit/references/user-story-template.md`
- `${CLAUDE_PLUGIN_ROOT}/skills/requirements-kit/references/speckit-specify-prompt.md`
- `${CLAUDE_PLUGIN_ROOT}/skills/requirements-kit/references/speckit-plan-prompt.md`

Read the story file at: $ARGUMENTS

Extract both the `specify` prompt (behavioral specification) and the `plan` prompt (implementation context) from the story full-details. Preserve feature-relative linking. Carry forward every `⚠️ TBD` from the source story.

If the source story is weak or has many unresolved TBDs, say so before generating derivative prompts.

Write the outputs to:
- `story-[N]-spec-specify-prompt.md` in the same story folder
- `story-[N]-spec-plan.md` in the same story folder
