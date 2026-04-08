---
description: Critique and assess readiness of a story file
argument-hint: <story-file-path>
---

Activate the requirements-kit skill in **Mode 2 — Story review** (critique path).

Read the reference files:
- `${CLAUDE_PLUGIN_ROOT}/skills/requirements-kit/references/user-story-template.md`
- `${CLAUDE_PLUGIN_ROOT}/skills/requirements-kit/references/review-report-template.md`
- `${CLAUDE_PLUGIN_ROOT}/skills/requirements-kit/references/feature-resource-logs.md`

Read the story file at: $ARGUMENTS

Run the validator to get structural findings:
```
python "${CLAUDE_PLUGIN_ROOT}/scripts/validate_story.py" $ARGUMENTS
```

Review the story through three lenses: completeness, testability, and internal consistency. Check it against the DoR checklist from the template. Incorporate the validator findings.

Produce the review in the structure from the review report template. Append the review entry to the feature's `change-requests.md` if the feature package exists.

Offer the next highest-value follow-up: targeted discovery, rewrite, split, design prompt, or spec-kit extraction.
