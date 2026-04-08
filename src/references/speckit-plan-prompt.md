# Spec-Kit — Plan Prompt (Technical Plan Context)

Requires a completed User Story (from `references/user-story-template.md`) as input, and a corresponding `spec.md` generated via `references/speckit-specify-prompt.md`. This prompt extracts HOW the system will be built — data model, NFRs, architecture constraints.

---

## Purpose

Generate a `plan.md` file for the Spec-Kit `/speckit.plan` workflow. The output captures the technical implementation context of a User Story in a format ready for Spec-Kit consumption.

**File output path:** When file output is active, write this as `Story [N] - Plan.md` in the same feature folder as the source User Story and Specify file (see SKILL.md **File output rules**). Prepend YAML front-matter with `source_story` and `source_specify` pointing to the sibling files via relative paths.

**Spec-Kit repository path convention (if also using Spec-Kit CLI):** `specs/{feature-slug}/`
*(Replace `{feature-slug}` with a lowercase kebab-case name matching the Story ID or feature title — e.g., `specs/check-out-end-workday/`)*

---

## Source Sections

Extract content from these sections of the completed User Story:

| Story Section | Maps to plan.md Section | What to Extract |
|:---|:---|:---|
| **7 — Data Contract & Integrations** | Data Model, Integration Points | Fields, types, validations, external systems, APIs, events |
| **8 — Non-Functional Requirements** | Non-Functional Requirements | Performance, security/privacy, observability |
| **9 — Design & Technical Context** | Architecture Constraints | Technical notes, constraints, architecture decisions |
| **13 — Implementation Constraints** | Architecture Constraints | Stack & file constraints, implementation guardrails |

---

## Instructions

Reformat the extracted content as a Spec-Kit `plan.md` context document. Include the data contract from Section 7, integration points from Section 7 (External Integrations + Side Effects), and all NFR categories from Section 8. Reference the corresponding `spec.md` at the top so `/speckit.plan` has full context. Include Stack & File Constraints and Implementation Guardrails from Section 13 under Architecture Constraints.

If any source section in the story is marked `⚠️ TBD`, carry that flag into the corresponding output block.

---

## Output Template

```markdown
---
source_story: "./{User Story filename}.md"
source_specify: "./{Specify filename}.md"
---

# {Story Title} — Technical Plan Context

Spec: ./{Specify filename}.md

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
