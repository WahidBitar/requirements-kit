# Example Pack

Use these files to calibrate the skill before relying on it in production work.

## Included examples

- `good-story.md` — a reasonably strong story that should pass blocker checks in `scripts/validate_story.py`
- `bad-story.md` — an intentionally weak story that should trigger blocker and warning findings
- `review-of-bad-story.md` — a sample critique using `references/review-report-template.md`

## Suggested usage

1. Read `good-story.md` to see the minimum quality bar the kit is aiming for.
2. Read `bad-story.md` to see the failure patterns the kit is expected to catch.
3. Run the validator against both stories:

```bash
python scripts/validate_story.py references/examples/good-story.md
python scripts/validate_story.py references/examples/bad-story.md
```

4. Compare the findings against `review-of-bad-story.md`.

These examples are illustrative, not normative product requirements.
