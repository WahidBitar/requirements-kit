---
description: Run structural validation on a feature package
argument-hint: <feature-directory-path>
---

Run the feature package validator and interpret the results.

```
python "${CLAUDE_PLUGIN_ROOT}/scripts/validate_feature_artifacts.py" $ARGUMENTS
```

After the validator output:
1. Summarize blockers (exit code 2) and warnings (exit code 1) separately.
2. For each blocker, explain what needs to be fixed: missing files, broken links, mismatched context blocks, or missing story folders.
3. For warnings, note them but clarify they are non-blocking.
4. Recommend the next action: fix the feature package, create missing artifacts, or proceed if no blockers exist.
