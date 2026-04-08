# Example Pack

Use these example feature packages to calibrate the skill before relying on it in production work.

## Included examples

- `feature-001/` — a good feature tree with shared feature artifacts plus two story folders
- `feature-002/` — an intentionally broken feature tree that should fail `validate_feature_artifacts.py`

## Suggested usage

1. Read `feature-001/feature-001-overview.md` to see the feature-level structure the kit is aiming for.
2. Read `feature-001/story-001/story-001-full-details.md` to see the expected story quality bar.
3. Run the validators:

```bash
python "${CLAUDE_PLUGIN_ROOT}/scripts/validate_story.py" skills/requirements-kit/references/examples/feature-001/story-001/story-001-full-details.md
python "${CLAUDE_PLUGIN_ROOT}/scripts/validate_story.py" skills/requirements-kit/references/examples/feature-001/story-002/story-002-full-details.md
python "${CLAUDE_PLUGIN_ROOT}/scripts/validate_feature_artifacts.py" skills/requirements-kit/references/examples/feature-001
python "${CLAUDE_PLUGIN_ROOT}/scripts/validate_feature_artifacts.py" skills/requirements-kit/references/examples/feature-002
```

4. Inspect `feature-001/feature-001-resources/change-requests.md` to see how review/change requests are stored at feature level.

These examples are illustrative, not normative product requirements.
