# Spec-Kit — Plan Prompt (Technical Plan Context)

Requires a completed `story-[N]-full-details.md` (from `references/user-story-template.md`) as input, and a corresponding `story-[N]-spec-specify-prompt.md` generated via `references/speckit-specify-prompt.md`. This prompt extracts HOW the system will be built — data model, NFRs, architecture constraints.

---

## Purpose

Generate a `story-[N]-spec-plan.md` file for the Spec-Kit `/speckit.plan` workflow. The output captures the technical implementation context of a story in a prompt-oriented format ready for Spec-Kit consumption.

**File output path:** When file output is active, write this as `story-[N]-spec-plan.md`, for example `story-001-spec-plan.md`, in the same story folder as the source story full-details file and specify prompt file (see SKILL.md **File output rules**). Prepend YAML front-matter with `source_story` and `source_specify` pointing to the sibling files via relative paths. In the human-readable body, use basic inline Markdown links rather than reference-style links. Preserve feature-relative linking from the story's Linked Feature Context block.

**Spec-Kit repository path convention (if also using Spec-Kit CLI):** `specs/{feature-slug}/`
*(Replace `{feature-slug}` with a lowercase kebab-case name matching the Story ID or feature title — e.g., `specs/check-out-end-workday/`)*

---

## Source Sections

Extract content from these sections of the completed story full-details file:

| Story Section | Maps to plan prompt section | What to Extract |
|:---|:---|:---|
| **7 — Data Contract & Integrations** | Data Model, Integration Points | Fields, types, validations, external systems, APIs, events |
| **8 — Non-Functional Requirements** | Non-Functional Requirements | Performance, security/privacy, observability |
| **9 — Design & Technical Context** | Architecture Constraints | Technical notes, constraints, architecture decisions |
| **13 — Implementation Constraints** | Architecture Constraints | Stack & file constraints, implementation guardrails |

---

## Instructions

Reformat the extracted content as a Spec-Kit plan prompt context document. Include the data contract from Section 7, integration points from Section 7 (External Integrations + Side Effects), and all NFR categories from Section 8. Reference the corresponding specify prompt at the top so `/speckit.plan` has full context. Include Stack & File Constraints, Implementation Guardrails, and Linked Feature Context from Section 13 under Architecture Constraints where relevant.

If any source section in the story is marked `⚠️ TBD`, carry that flag into the corresponding output block.

---

## Output Template

```markdown
---
source_story: "./story-001-full-details.md"
source_specify: "./story-001-spec-specify-prompt.md"
source_feature_overview: "../feature-001-overview.md"
---

# {Story Title} — Technical Plan Context

## References
- Source story: [Story Full Details](./story-001-full-details.md)
- Specify prompt: [Specify Prompt](./story-001-spec-specify-prompt.md)
- Feature overview: [Feature Overview](../feature-001-overview.md)

Spec: [Specify Prompt](./story-001-spec-specify-prompt.md)

## Data Model
{Data contract from Section 7 — fields, types, validations, required/optional flags}

## Integration Points
{External systems, APIs, events, and dependencies from Section 7}

## Non-Functional Requirements

### Performance
{From Section 8 performance NFRs}

### Security & Privacy
{From Section 8 security/privacy NFRs}

### Observability
{From Section 8 observability NFRs — logged events, metrics, alerts}

## Architecture Constraints
{From Section 9 technical notes + Section 13 Stack & File Constraints and Implementation Guardrails; write "None defined" if not applicable}
```
