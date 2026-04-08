---
description: Draft a story from notes, brief, or raw requirements
argument-hint: [notes-or-file-path]
---

Activate the requirements-kit skill in **Mode 2 — Story drafting** (draft path).

Read the reference files:
- `${CLAUDE_PLUGIN_ROOT}/skills/requirements-kit/references/feature-overview-template.md`
- `${CLAUDE_PLUGIN_ROOT}/skills/requirements-kit/references/user-story-template.md`

If $ARGUMENTS looks like a file path, read that file as the input source. Otherwise treat $ARGUMENTS as inline notes or a brief.

Workflow:
1. Determine the target feature. Locate an existing feature package under `requirements/` or create a new one.
2. Classify the input into feature-shared, story-specific, assumed, and missing.
3. If the input spans multiple stories, update the feature overview story map first and confirm the split with the user.
4. Draft the story full-details using the canonical template. Mark every unknown as `⚠️ TBD — ...`.
5. Run the self-critique pass and validator if the story file was written to disk.
6. Present a gap summary and offer the next highest-value follow-up.
