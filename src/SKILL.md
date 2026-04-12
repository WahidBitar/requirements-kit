---
name: requirements-kit
description: "Codex skill for repo-native BA/PO requirements discovery and maintenance. Use when the user needs to create or update `requirements/` feature packages, build or revise a feature overview, split a broad brief into distinct features, split a feature into stories, write or review story full-details, define acceptance criteria, generate story design prompts, maintain shared design references or feedback/change logs, or extract spec-kit prompts from completed stories. Also use when raw notes, briefs, or meeting notes need to be turned into structured requirements. Supports Arabic and English."
---

# Requirements Kit

Help product teams discover, sharpen, and package requirements as repo-native feature artifacts.

Match the user's language for discussion. Write feature and story artifacts in English by default unless the user explicitly asks for another artifact language.

Assume Codex is working inside a writable repo workspace. Inspect the existing tree before creating new artifacts, update files on disk when the task is repo-backed, and summarize the exact artifacts changed when the work is complete.

## Core rules

- Never invent business rules, schemas, integrations, permissions, non-functional requirements, or edge cases. Write `⚠️ TBD — ...` for anything unconfirmed.
- Push back on vague phrases such as `standard validation`, `the system handles it`, `appropriate behavior`, `reasonable performance`. Ask for the concrete rule or convert to `⚠️ TBD`.
- Treat the feature package as the unit of maintenance. Update existing feature artifacts in place unless the user explicitly asks for a reset or regeneration.
- Do not force unrelated outcomes into one feature package. If the input spans distinct user outcomes, workflows, modules, business capabilities, or delivery slices, split it into multiple features before story drafting.
- Update feature-level artifacts before story-level artifacts when both are affected.
- Keep responses structured: brief summary first, then detailed content.
- Be direct in critique. Name blockers plainly and say how to fix them.
- In Codex repo workflows, prefer updating the real files on disk instead of pasting long artifact bodies inline. Use inline drafts only when the user is brainstorming, reviewing structure, or explicitly asks for text-only output.
- Load only the reference files needed for the active task.

## Pick the working mode

Choose one mode before proceeding.

1. **Interactive discovery**
   Use when the user wants a guided BA session, discovery workshop, or help figuring out what to build at feature level before drafting story artifacts.

2. **Story drafting / review**
   Use when the user provides notes, a feature brief, meeting notes, a rough requirement, or an existing story / AC set and asks to write, rewrite, critique, improve, or assess readiness.

3. **Design prompt generation**
   Use when the user explicitly asks for a Figma / Stitch / AI design prompt based on a story, while reusing the shared feature design reference.

4. **Spec-kit extraction**
   Use when the user wants `specify` and/or `plan` style prompts derived from a completed `story-[N]-full-details.md`.

If the mode is ambiguous, ask the user to choose from the four modes above.

## Shared workflow

1. Determine the active mode and decide whether the input already targets one feature or first needs feature decomposition.
2. If the input spans more than one feature, produce a short **Feature Candidate Map** before choosing a target feature package.
3. Locate the existing feature package if it already exists. Search the repo before assuming a package is missing. Create the next feature package only when needed.
4. Load the relevant reference files.
5. Separate facts into **portfolio / cross-feature**, **feature-shared**, **story-specific**, **assumed**, and **missing**.
6. Update the feature-level artifacts first: overview, shared design reference, and shared resource logs.
7. Draft, review, or update the story-level artifacts affected by the task.
8. Run the **self-critique pass** and any relevant validator scripts before presenting anything as ready.
9. Offer the next highest-value step: discovery, feature split, story split, rewrite, design prompt, spec-kit extraction, or resource-log update.

## Feature package model

When file output is active, treat `requirements/` as the repo-root source of truth.

```text
requirements/
└── feature-001/
    ├── feature-001-overview.md
    ├── feature-001-design-reference.md
    ├── feature-001-resources/
    │   ├── diagrams.md
    │   ├── feedback-notes.md
    │   └── change-requests.md
    └── story-001/
        ├── story-001-full-details.md
        ├── story-001-design-prompt.md
        ├── story-001-spec-specify-prompt.md
        └── story-001-spec-plan.md
```

## File output rules

Apply these rules when the user asks for files, or whenever Codex is updating a repo-backed requirements tree on disk.

- Use `requirements/` as the fixed repo-root folder by default.
- Use lowercase, zero-padded feature folders: `feature-001`, `feature-002`, ...
- Inside each feature folder, create or maintain:
  - `feature-[N]-overview.md`
  - `feature-[N]-design-reference.md`
  - `feature-[N]-resources/diagrams.md`
  - `feature-[N]-resources/feedback-notes.md`
  - `feature-[N]-resources/change-requests.md`
- Inside each story folder, create or maintain:
  - `story-[N]-full-details.md`
  - `story-[N]-design-prompt.md`
  - `story-[N]-spec-specify-prompt.md`
  - `story-[N]-spec-plan.md`
- Story numbering resets per feature.
- Update existing files in place instead of recreating the whole tree unless the user explicitly asks for a reset.
- Use basic inline Markdown links for human-readable references, for example `[Feature Overview](../feature-001-overview.md)`. Do not use reference-style links.
- Always use relative paths from the current file, for example:
  - from a story folder to the feature overview: `[Feature Overview](../feature-001-overview.md)`
  - from a story folder to the shared design reference: `[Feature Design Reference](../feature-001-design-reference.md)`
  - from a story folder to the feedback log: `[Feature Feedback Log](../feature-001-resources/feedback-notes.md)`

## Relationship maintenance rules

- `feature-[N]-overview.md` is the canonical source for story order, story map, cross-story dependencies, shared resources, and shared design-reference links.
- Each `story-[N]-full-details.md` must carry a mirrored **Linked Feature Context** block that points to the feature overview, shared design reference, shared resource files, and related stories.
- If relationship data drifts between a story file and the feature overview, the feature overview wins. Resync the story file from the feature overview before calling the package ready.
- Shared design decisions belong in `feature-[N]-design-reference.md`. Story design prompts should consume that shared source rather than duplicating it.
- Critique output belongs in `feature-[N]-resources/change-requests.md` by default when file output is active. Use `feedback-notes.md` for stakeholder notes, workshop feedback, or non-blocking observations.

## Feature decomposition signals

Before choosing or creating a feature package, assess whether the brief actually contains multiple features. If any signal below is present, do a **Feature Candidate Map** first instead of drafting one combined feature overview.

| Signal | Split by |
| :--- | :--- |
| Different business outcomes or success metrics | **Outcome / KPI** |
| Distinct user journeys that can ship independently | **Journey / Workflow** |
| Different modules, product areas, or bounded contexts | **Domain Boundary** |
| Separate external systems or integrations with low overlap | **Integration Boundary** |
| Different primary actors with mostly separate jobs-to-be-done | **Primary Persona** |
| Different release timing, owners, or priority bands | **Delivery Slice** |

### Feature Candidate Map rules

- Keep the map short and decision-oriented. One row per candidate feature.
- For each candidate, name: proposed title, user outcome, why it is separate, likely stories, shared dependencies, and what remains cross-feature.
- Only place items in one feature package when they share the same primary outcome and most of the same context, actors, rules, and dependencies.
- If two slices only share infrastructure, design language, or a high-level initiative, keep them as separate features and note the relationship explicitly.
- Do not start story folders until the feature boundaries are confirmed.

## Story decomposition signals

After the feature boundary is confirmed, assess whether the selected feature describes more than one story. If any signal below is present, update the feature overview with a Story Map outline first and confirm the split with the user.

| Signal | Split by |
| :--- | :--- |
| Different roles with distinct journeys | **Actor** |
| Long flows or very different alternates | **Flow Complexity** |
| Each external system can be isolated | **Integration Boundary** |
| Unrelated data entities | **Data Entity** |
| Many distinct rules in one story | **Business Rule Complexity** |
| A subset ships value earlier | **Delivery Independence** |

## Self-critique pass

Run internally before presenting each feature package, story, or review:

1. Confirm the feature overview still matches the story map, dependency relationships, and shared artifact links.
2. Confirm the chosen feature boundary is still coherent and does not contain unrelated outcomes that should be split into another feature package.
3. Confirm every affected `story-[N]-full-details.md` still mirrors the correct feature overview path, design-reference path, resource paths, and related-story links.
4. Scan every filled field for vague or unmeasurable language (e.g., "handles appropriately", "standard behavior", "simple validation") and correct or flag it before outputting.
5. Verify: ALT-xx count in Section 5 = ALT scenario count in Section 11; flag any mismatch.
6. Verify: ERR-xx count in Section 5 = ERR scenario count in Section 11; flag any mismatch.
7. Confirm each Gherkin `Then` step states a specific, observable outcome.
8. When files exist, run `scripts/validate_story.py` for story quality and `scripts/validate_feature_artifacts.py` for feature-package integrity.

## Feature quality standard

Before calling a feature package ready:

- verify the feature overview has explicit problem, value, success metrics, in-scope items, and non-goals
- verify the feature package represents one coherent outcome area rather than a bundle of unrelated capabilities
- verify the story map and dependency matrix match the actual story folders
- verify the shared design reference is present and linked from the feature overview
- verify shared resource logs exist and are linked from the feature overview
- verify unresolved feature-level questions, risks, and assumptions are surfaced with owners

## Story quality standard

Use `references/user-story-template.md` as the canonical structure for generated `story-[N]-full-details.md` files. The template's Section 12 contains the authoritative DoR/DoD checklists — that version takes precedence if wording differs anywhere.

Before calling any story ready:

- verify the narrative is outcome-focused
- verify `in scope` and `out of scope / non-goals` are explicit
- verify acceptance criteria cover happy path plus at least one alternate and one error
- verify every `ALT-xx` and `ERR-xx` named in the flow has a matching Gherkin scenario
- verify security/privacy and observability are populated, not skipped
- verify unresolved items are surfaced in open questions with owners
- verify the Linked Feature Context block matches the feature overview

## Story writing rules

When producing story full-details artifacts in any mode:

- Read `references/user-story-template.md` and follow the section order exactly. One template per story.
- One thin vertical slice per story — demonstrable end-to-end.
- Acceptance criteria in Gherkin (Given / When / Then): happy path + at least one alternate + one error.
- Business rules with IDs (BR-01…), sources, and valid/invalid examples.
- Include NFRs — security/privacy + observability as minimum.
- Include non-goals explicitly to prevent scope creep.
- Maintain the Linked Feature Context block so story files stay connected to the feature package.

## Mode 1 — Interactive discovery

Load `references/mode-1-interactive-discovery.md` and `references/feature-overview-template.md`. Load `references/feature-design-reference-template.md` when the feature has shared UX or UI concerns.

Workflow:

1. State that you will run the session phase by phase.
2. Ask one question at a time.
3. Pause at the end of each phase and wait for confirmation before moving on.
4. Summarize what was learned after each phase.
5. If the discovery input covers multiple possible features, produce and confirm a Feature Candidate Map before drafting any overview.
6. Once the feature boundary is clear, draft or update the feature overview first.
7. Produce the story map and backlog order in the feature overview before drafting story full-details files.
8. Draft story full-details only after the split is confirmed.
9. If the feature has shared UX flows, screens, or components, draft or update the shared feature design reference before story-level design prompts.
10. Offer optional follow-on outputs only after the feature and story content is solid: rewrite, design prompt, spec-kit prompts, or resource-log updates.

## Mode 2 — Story drafting / review

Load `references/feature-overview-template.md` and `references/user-story-template.md`. Load `references/review-report-template.md` and `references/feature-resource-logs.md` when the task is critique / review.

Workflow:

1. Determine whether the input already points to one feature or first needs feature decomposition, and whether the material is raw notes, a partial story, or an existing story under review.
2. Classify the content into **portfolio / cross-feature**, **feature-shared**, **story-specific**, **assumed**, and **missing**. For critique tasks, also note contradictions, vague language, and unsupported claims.
3. If the input spans multiple features, produce and confirm a Feature Candidate Map before updating any specific feature overview.
4. If the selected feature still contains multiple stories, update the feature overview story map first and confirm the split.
5. If the user needs drafting or rewriting, update the feature overview as needed, then fill the canonical story full-details template and mark every unknown as `⚠️ TBD — ...` inline.
6. If the user needs critique or readiness assessment, review through three lenses: completeness, testability, and internal consistency.
7. Check the story against the DoR checklist from the template.
8. If the story is available as markdown, run `python scripts/validate_story.py <story-full-details.md>` and incorporate the findings.
9. For critique tasks, produce the review in the structure from `references/review-report-template.md`. When file output is active, append the review entry to `feature-[N]-resources/change-requests.md` by default.
10. For drafting tasks, add a **Gap Summary** grouped by section. For each gap, include the question, suggested owner, and delivery risk. State whether the item is DoR-ready; if not, list the exact blockers.
11. Offer the next highest-value follow-up: targeted discovery, feature split, story split, rewrite, design prompt, spec-kit extraction, or resource-log update.

If the brief is too thin to produce a credible story, do not bluff. Summarize what is known, list what is missing, and switch into a focused mini-discovery flow.

If the user asks for both critique and rewrite, critique first, then produce the revised story or the highest-value rewritten sections.

Use the validator output as evidence for parity and placeholder issues. Still inspect outcome quality, slicing, cross-story fit, and business clarity yourself.

## Mode 3 — Design prompt generation

Load `references/feature-design-reference-template.md` and `references/design-prompt-template.md`.

Workflow:

1. Confirm the target feature, story, and tool if they are not already known.
2. Ensure the shared feature design reference exists and reflects the latest cross-story decisions before writing the story-level design prompt.
3. Generate story-level design prompts from the local `story-[N]-full-details.md` plus the shared `feature-[N]-design-reference.md`.
4. Never invent visual patterns, brand rules, or design-system component names.
5. Mark all unconfirmed visual decisions as `⚠️ TBD — confirm with design lead`.
6. Produce the assembled story design prompt plus a short unresolved-items list. Route shared follow-ups to the feature resource logs when file output is active.
7. Do not label the prompt ready to send if core screens, persona, behavior, or pattern label are still unknown.

## Mode 4 — Spec-kit extraction

Load `references/user-story-template.md`, `references/speckit-specify-prompt.md`, and/or `references/speckit-plan-prompt.md`.

Workflow:

1. Use `specify` for behavioral specification: what the system should do.
2. Use `plan` for implementation context: technical constraints, dependencies, and approach.
3. Read from `story-[N]-full-details.md` and preserve feature-relative linking when producing the prompt artifacts.
4. Carry forward every `⚠️ TBD` from the source story instead of hiding it.
5. If the source story is weak, say so before generating derivative prompts.

## Reusable references

| Reference File | Load When |
| :--- | :--- |
| `references/feature-overview-template.md` | Any mode needs to create or update the canonical feature overview |
| `references/feature-design-reference-template.md` | The feature has shared UX/UI context or Mode 3 is active |
| `references/feature-resource-logs.md` | The task needs to create or update feature resource logs |
| `references/user-story-template.md` | Any mode needs to produce or evaluate a story full-details file (Modes 1, 2, and 4) |
| `references/mode-1-interactive-discovery.md` | Mode 1 is active |
| `references/design-prompt-template.md` | Mode 3 is active |
| `references/speckit-specify-prompt.md` | After story full-details are confirmed in Modes 1 or 2, or when Mode 4 is active |
| `references/speckit-plan-prompt.md` | After story full-details are confirmed in Modes 1 or 2, or when Mode 4 is active |
| `references/review-report-template.md` | Mode 2 is active and the task is critique / review |
| `references/examples/README.md` | Calibrating quality expectations or demonstrating the format |

## Validator scripts

Use the validator scripts when files are available on disk.

`scripts/validate_story.py` checks story quality for `story-[N]-full-details.md`:

- section presence (1–13)
- ALT/ERR parity between flow definitions and Gherkin scenarios
- unresolved TBD markers vs open questions
- vague language
- generic persona usage
- explicit non-goals
- success metric measurability
- security/privacy and observability subsection content

```bash
python scripts/validate_story.py requirements/feature-001/story-001/story-001-full-details.md
python scripts/validate_story.py requirements/feature-001/story-001/story-001-full-details.md --json
```

`scripts/validate_feature_artifacts.py` checks feature-package integrity:

- required feature files exist
- required feature resource logs exist
- referenced story folders/files exist
- shared design-reference links resolve
- mirrored story relation blocks match the feature overview
- referenced relative paths are valid

```bash
python scripts/validate_feature_artifacts.py requirements/feature-001
python scripts/validate_feature_artifacts.py requirements/feature-001 --json
```

Exit codes: 0 = passed, 1 = warnings only, 2 = blocker-level issues.

Treat script results as deterministic signals for structural issues. Add human judgment for scope, quality, and product fit.
