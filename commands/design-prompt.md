---
description: Generate an AI design prompt from a completed story
argument-hint: <story-file-path>
---

Activate the requirements-kit skill in **Mode 3 — Design prompt generation**.

Read the reference files:
- `${CLAUDE_PLUGIN_ROOT}/skills/requirements-kit/references/feature-design-reference-template.md`
- `${CLAUDE_PLUGIN_ROOT}/skills/requirements-kit/references/design-prompt-template.md`

Read the story file at: $ARGUMENTS

Determine the parent feature from the story's path or Linked Feature Context block. Ensure the shared feature design reference exists and is current before writing the story-level design prompt.

Generate the story design prompt from the story full-details plus the shared feature design reference. Never invent visual patterns or design-system component names. Mark unconfirmed visual decisions as `⚠️ TBD — confirm with design lead`.

Do not label the prompt ready if core screens, persona, behavior, or pattern labels are still unknown.
