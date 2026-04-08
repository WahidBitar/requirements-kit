# Review Report Template

Use this structure when reviewing an existing story, acceptance criteria set, or rough requirement.

When file output is active, append the completed review as a dated entry in `feature-[N]-resources/change-requests.md` by default instead of creating a standalone review file. Keep the structure below inside that entry and use basic inline Markdown links for local artifact references.

## 0) Review Entry Metadata

- **Entry ID:** `CR-[NNN]`
- **Feature:** `feature-[NNN]`
- **Story:** `story-[NNN]` / `None`
- **Reviewed Artifact:** basic inline Markdown link to the artifact under review
- **Status:** `Open` / `Accepted` / `Deferred` / `Closed`
- **Severity:** `minor` / `major` / `blocker`

## 1) Verdict

- **Readiness:** `ready` / `ready with minor edits` / `not ready`
- **Reason:** one short paragraph explaining the verdict
- **Primary blocker summary:** one sentence naming the most important fix if the item is not fully ready

## 2) What is working

List only the parts that are already strong and should be preserved.

- outcome clarity
- slicing / scope
- rule traceability
- testability
- NFR coverage

Do not pad this section with generic praise.

## 3) Validator findings

If `scripts/validate_story.py` was run, summarize it here before your narrative critique.

| Check | Result | Notes |
| :--- | :--- | :--- |
| Structure | `pass` / `warn` / `fail` | *(e.g., sections complete, parity mismatch, placeholder issues)* |
| ALT / ERR parity | `pass` / `warn` / `fail` | *(specific IDs if relevant)* |
| TBD / Open Question hygiene | `pass` / `warn` / `fail` | *(whether unresolved items were surfaced properly)* |
| Vague language scan | `pass` / `warn` / `fail` | *(cite the weak phrases if found)* |

## 4) Incomplete or vague

List issues that weaken the artifact but may not fully block planning.

| Severity | Issue Type | Area | Problem | Evidence | Why it matters | Smallest fix | Suggested rewrite |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `minor` / `major` | *(e.g., hidden assumption, scope blur, weak metric, unclear rule)* | *(e.g., Narrative)* | *(specific issue)* | *(quote or section reference)* | *(specific delivery risk)* | *(smallest action to resolve)* | *(concrete improvement)* |

## 5) Blocking issues

List must-fix items that prevent sprint readiness.

| Severity | Issue Type | Blocking item | Evidence | Risk if skipped | Required action | Confidence |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `blocker` | *(e.g., missing decision, testability gap, permission ambiguity)* | *(specific blocker)* | *(where it appears or is missing)* | *(delivery/testing risk)* | *(clear fix)* | `high` / `medium` / `low` |

## 6) DoR checklist result

Copy the canonical DoR items from the user story template and mark each one as:
- `pass`
- `partial`
- `fail`

For every `partial` or `fail`, add the exact reason. End with a one-line blocker summary.

## 7) Rewrite recommendations

Provide concrete rewrites only for the most valuable fixes.

Suggested pattern:
- rewrite the narrative
- rewrite missing or vague AC
- add missing error scenario
- add missing open question row with owner
- split the story if it is too large

## 8) Optional next step

Offer one practical next action only:
- rewrite the blocked sections
- run a focused discovery pass
- split into smaller stories
- convert the improved story into a design prompt or spec-kit prompt
