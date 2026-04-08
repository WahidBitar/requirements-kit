---
description: Start a guided 7-phase feature discovery session
argument-hint: [feature-name-or-brief]
---

Activate the requirements-kit skill in **Mode 1 — Interactive Discovery**.

Read the reference files:
- `${CLAUDE_PLUGIN_ROOT}/skills/requirements-kit/references/mode-1-interactive-discovery.md`
- `${CLAUDE_PLUGIN_ROOT}/skills/requirements-kit/references/feature-overview-template.md`

If the user provided context: $ARGUMENTS — use it as the initial feature brief. Summarize what is already known from it and pre-populate Phase 1 answers where possible.

If no arguments were provided, begin with the prep phase: ask the user what feature or problem area they want to discover.

Follow the 7-phase methodology exactly. Use the `AskUserQuestion` tool for all discovery questions and phase confirmations. Present one focused question at a time. After each phase summary, use `AskUserQuestion` to get explicit confirmation before proceeding to the next phase.

After all 7 phases, produce the feature overview first, then confirm the story map before drafting individual story files.
