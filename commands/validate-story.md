---
description: Run structural validation on a story file
argument-hint: <story-file-path>
---

Run the story validator and interpret the results.

```
python "${CLAUDE_PLUGIN_ROOT}/scripts/validate_story.py" $ARGUMENTS
```

After the validator output:
1. Summarize blockers (exit code 2) and warnings (exit code 1) separately.
2. For each blocker, explain what needs to be fixed and which section of the story is affected.
3. For warnings, note them but clarify they are non-blocking.
4. Recommend the next action: fix the story, run targeted discovery for missing information, or proceed if no blockers exist.
