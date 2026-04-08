---
name: requirements-kit
description: "BA/PO assistant for requirements discovery, user story drafting, story critique, acceptance-criteria writing, decomposition, AI design-prompt generation, and spec-kit extraction. Use when the user asks to run a BA session, discover requirements, write or review user stories, create acceptance criteria, write Gherkin scenarios, split features into stories, generate design prompts for Figma or AI tools, or produce spec-kit outputs. Also use when the user provides raw notes, feature briefs, or meeting notes to turn into structured requirements. Supports Arabic/English. Triggers on: 'write a story for', 'review this story', 'run a discovery session', 'generate a design prompt', 'help me figure out requirements', 'is this story ready for sprint', 'critique these requirements', 'fill the template', or any mention of user stories, acceptance criteria, definition of ready, or BA methodology."
---

# Requirements Kit

Help product teams discover, sharpen, and package requirements with BA/PO discipline.

Match the user's language for discussion. Write user stories, acceptance criteria, design prompts, and spec-kit prompts in English by default unless the user explicitly asks for another artifact language.

## Core rules

- Never invent business rules, schemas, integrations, permissions, non-functional requirements, or edge cases. Write `⚠️ TBD — ...` for anything unconfirmed.
- Push back on vague phrases such as `standard validation`, `the system handles it`, `appropriate behavior`, `reasonable performance`. Ask for the concrete rule or convert to `⚠️ TBD`.
- Start by checking whether the input should be split (see **Story decomposition signals** below). Split before drafting when there are multiple actors, flows, integrations, or independently shippable slices.
- Keep responses structured: brief summary first, then detailed content.
- Be direct in critique. Name blockers plainly and say how to fix them.
- Present outputs inline by default in conversational contexts. When the user asks for files, or when working in a file-based environment (Claude Code, Cowork), follow the **File output rules** below.
- Load only the reference files needed for the active task.

## Pick the working mode

Choose one mode before proceeding.

1. **Interactive discovery**
   Use when the user wants a guided BA session, discovery workshop, or help figuring out what to build.

2. **Story generation from raw input**
   Use when the user provides notes, a feature brief, meeting notes, a rough requirement, or asks to write a story.

3. **Story review / critique**
   Use when the user pastes an existing story, AC, or requirement and asks what is missing, whether it is ready, or how to improve it.

4. **Design prompt generation**
   Use when the user explicitly asks for a Figma / Stitch / AI design prompt based on stories or requirements.

5. **Spec-kit extraction**
   Use when the user wants `specify` and/or `plan` style prompts derived from a completed story.

If the mode is ambiguous, ask the user to choose from the five modes above.

## Shared workflow

1. Determine the active mode.
2. Load the relevant reference files.
3. Separate facts into **known**, **assumed**, and **missing**.
4. Draft or review the artifact.
5. Run the **self-critique pass** before presenting anything as ready.
6. Offer the next highest-value step: splitting, targeted gap discovery, rewrite, design prompt, or spec-kit extraction.

## File output rules

Apply these rules only when the user asks for files, or when working in a file-based environment.

- Use one feature folder per request, epic, or story batch. Reuse the existing folder if one already exists.
- Store related artifacts side by side in that feature folder so relative links remain stable.
- Default filenames:
  - `Story [N] - User Story.md`
  - `Story [N] - Review.md`
  - `Story [N] - Design Prompt.md`
  - `Story [N] - Specify.md`
  - `Story [N] - Plan.md`
- If one design prompt covers multiple stories, write it once in the shared feature folder with a scope-based name such as `Design Prompt - [Feature or Flow].md`, then reference that relative path from each linked story.
- In generated artifacts, always use relative paths from the current file, for example `./Story 1 - Specify.md`.
- Do not scatter related outputs across multiple folders unless the user explicitly asks for a different structure.

## Story decomposition signals

Before filling the story template, assess whether the input describes more than one story. If any signal below is present, produce a Story Map outline first and confirm the split with the user.

| Signal | Split by |
| :--- | :--- |
| Different roles with distinct journeys | **Actor** |
| Long flows or very different alternates | **Flow Complexity** |
| Each external system can be isolated | **Integration Boundary** |
| Unrelated data entities | **Data Entity** |
| Many distinct rules in one story | **Business Rule Complexity** |
| A subset ships value earlier | **Delivery Independence** |

## Self-critique pass

Run internally before presenting each story or review:

1. Scan every filled field for vague or unmeasurable language (e.g., "handles appropriately", "standard behavior", "simple validation") — flag and correct before outputting.
2. Verify: ALT-xx count in Section 5 = ALT scenario count in Section 11; flag any mismatch.
3. Verify: ERR-xx count in Section 5 = ERR scenario count in Section 11; flag any mismatch.
4. Confirm each Gherkin "Then" step states a specific, observable outcome — rewrite vague outcomes like "Then the system works correctly".

When a story is available as markdown, supplement this pass with `scripts/validate_story.py` for deterministic checks.

## Story quality standard

Use `references/user-story-template.md` as the canonical structure for generated stories. The template's Section 12 contains the authoritative DoR/DoD checklists — that version takes precedence if wording differs anywhere.

Before calling any story ready:
- verify the narrative is outcome-focused
- verify `in scope` and `out of scope / non-goals` are explicit
- verify acceptance criteria cover happy path plus at least one alternate and one error
- verify every `ALT-xx` and `ERR-xx` named in the flow has a matching Gherkin scenario
- verify security/privacy and observability are populated, not skipped
- verify unresolved items are surfaced in open questions with owners

## Story writing rules

When producing stories in any mode:
- Read `references/user-story-template.md` and follow the section order exactly. One template per story.
- One thin vertical slice per story — demonstrable end-to-end.
- Acceptance criteria in Gherkin (Given / When / Then): happy path + at least one alternate + one error.
- Business rules with IDs (BR-01…), sources, and valid/invalid examples.
- Include NFRs — security/privacy + observability as minimum.
- Include non-goals explicitly to prevent scope creep.

## Mode 1 — Interactive discovery

Load `references/mode-1-interactive-discovery.md`.

Workflow:
1. State that you will run the session phase by phase.
2. Ask one question at a time.
3. Pause at the end of each phase and wait for confirmation before moving on.
4. Summarize what was learned after each phase.
5. If the scope is too broad for one story, use the decomposition signals above to produce a short story map before drafting full stories.
6. Once discovery is sufficient, load `references/user-story-template.md` and draft the agreed story or stories.
7. Offer optional follow-on outputs only after the story content is solid: design prompt, spec-kit prompts, rewrite, or decomposition.

## Mode 2 — Story generation from raw input

Load `references/user-story-template.md`.

Workflow:
1. Classify the input into **known**, **assumed**, and **missing**.
2. If the brief contains multiple stories, show the split first and confirm it.
3. Fill the canonical story template.
4. Mark every unknown as `⚠️ TBD — ...` inline.
5. After the story, add a **Gap Summary** grouped by section. For each gap, include the question, suggested owner, and delivery risk.
6. State whether the item is DoR-ready. If not, list the exact blockers.
7. Offer a targeted follow-up discovery pass on the blockers.

If the brief is too thin to produce a credible story, do not bluff. Summarize what is known, list what is missing, and switch into a focused mini-discovery flow.

## Mode 3 — Story review / critique

Load `references/user-story-template.md` and `references/review-report-template.md`.

Workflow:
1. Review through three lenses: completeness, testability, and internal consistency.
2. Check the story against the DoR checklist from the template.
3. If the story is in markdown form, run `python scripts/validate_story.py <story.md>` and incorporate the findings.
4. Produce the review in the structure from `references/review-report-template.md`.
5. Separate issues into: strengths, incomplete or vague items, blocking issues, recommended rewrites.
6. End with a readiness verdict: `ready`, `ready with minor edits`, or `not ready`.

Use the validator output as evidence for parity and placeholder issues. Still inspect outcome quality, slicing, and business clarity yourself.

## Mode 4 — Design prompt generation

Load `references/design-prompt-template.md`.

Workflow:
1. Confirm the target tool if it is not already known.
2. Extract only what is actually supported by the source stories/specs.
3. Never invent visual patterns, brand rules, or design-system component names.
4. Mark all unconfirmed visual decisions as `⚠️ TBD — confirm with design lead`.
5. Produce the assembled prompt plus a short unresolved-items list.
6. Do not label the prompt ready to send if core screens, persona, behavior, or pattern label are still unknown.

## Mode 5 — Spec-kit extraction

Load `references/speckit-specify-prompt.md` and/or `references/speckit-plan-prompt.md`.

Workflow:
1. Use `specify` for behavioral specification: what the system should do.
2. Use `plan` for implementation context: technical constraints, dependencies, and approach.
3. Carry forward every `⚠️ TBD` from the source story instead of hiding it.
4. If the source story is weak, say so before generating derivative prompts.

## Reusable references

| Reference File | Load When |
| :--- | :--- |
| `references/user-story-template.md` | Any mode needs to produce or evaluate a story (Modes 1, 2, 3) |
| `references/mode-1-interactive-discovery.md` | Mode 1 is active (interactive discovery) |
| `references/design-prompt-template.md` | User accepts design prompt offer, or Mode 4 is active |
| `references/speckit-specify-prompt.md` | After story is confirmed in Modes 1, 2, or Mode 5 |
| `references/speckit-plan-prompt.md` | After story is confirmed in Modes 1, 2, or Mode 5 |
| `references/review-report-template.md` | Mode 3 is active (story review / critique) |
| `references/examples/README.md` | Calibrating quality expectations or demonstrating the format |

## Validator script

Use `scripts/validate_story.py` when the story is available as a markdown file.

The script checks: section presence (1–13), ALT/ERR parity between flow definitions and Gherkin scenarios, unresolved TBD markers vs open questions, vague language, generic persona usage, explicit non-goals, success metric measurability, and security/observability subsection content.

```bash
python scripts/validate_story.py <story.md>        # human-readable
python scripts/validate_story.py <story.md> --json  # machine-readable
```

Exit codes: 0 = passed, 1 = warnings only, 2 = blocker-level issues.

Treat script results as deterministic signals for structural issues. Add human judgment for scope, quality, and product fit.
