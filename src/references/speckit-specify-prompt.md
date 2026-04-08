# Spec-Kit — Specify Prompt (Behavioral Specification)

Requires a completed User Story (from `references/user-story-template.md`) as input. This prompt extracts WHAT the system does and WHY — behavioral requirements only, no technology choices.

---

## Purpose

Generate a `spec.md` file for the Spec-Kit `/speckit.specify` workflow. The output captures the behavioral specification of a User Story in a format ready for Spec-Kit consumption.

**File output path:** When file output is active, write this as `Story [N] - Specify.md` in the same feature folder as the source User Story (see SKILL.md **File output rules**). Prepend YAML front-matter with `source_story` pointing to the User Story file via relative path.

**Spec-Kit repository path convention (if also using Spec-Kit CLI):** `specs/{feature-slug}/`
*(Replace `{feature-slug}` with a lowercase kebab-case name matching the Story ID or feature title — e.g., `specs/check-out-end-workday/`)*

---

## Source Sections

Extract content from these sections of the completed User Story:

| Story Section | Maps to spec.md Section | What to Extract |
|:---|:---|:---|
| **2 — Narrative** | Overview | One-sentence problem statement |
| **3 — Context & Scope** | Functional Requirements, Success Criteria, Edge Cases | In-scope behaviors, success metrics, out-of-scope boundary conditions |
| **5 — Flow & Behavior** | User Scenarios (P1, P2, P3), Edge Cases | Happy path, ALT-xx paths, ERR-xx paths |
| **6 — Business Rules** | Functional Requirements | Rules cross-referenced with in-scope behaviors |

---

## Instructions

Reformat the extracted content as a Spec-Kit `spec.md`. Produce:
- **User Scenarios:** P1 = happy path (from Section 5 main flow), P2 = alternate paths (from Section 5 ALT-xx entries), P3 = error and edge cases (from Section 5 ERR-xx entries, including prohibition/access-control scenarios)
- **Functional Requirements (FR-001…):** One FR per in-scope behavior from Section 3; cross-reference applicable business rules from Section 6
- **Success Criteria (SC-001…):** From Section 3 success metrics — must be measurable with a concrete unit
- **Edge Cases:** From Section 5 ERR-xx boundary conditions and Section 3 out-of-scope entries that describe adjacent behavior

Language must be behavioral and technology-agnostic. Strip all data schema, NFR, and architecture content — those go in `references/speckit-plan-prompt.md`. Every item must describe observable system behavior.

If any source section in the story is marked `⚠️ TBD`, carry that flag into the corresponding output block.

---

## Output Template

```markdown
---
source_story: "./{User Story filename}.md"
---

# {Story Title} — Behavioral Specification

## Overview
{One-sentence problem statement derived from Section 2 narrative}

## User Scenarios

### P1 — Happy Path
{Main success flow from Section 5}

### P2 — Alternate Paths
{ALT-xx paths from Section 5 — one item per ALT entry}
- ALT-01: ...
- ALT-02: ...

### P3 — Error & Edge Cases
{ERR-xx paths from Section 5, including prohibition/access-control scenarios — one item per ERR entry}
- ERR-01: ...

## Functional Requirements
{One FR per in-scope behavior — derive from Section 3 in-scope list and Section 6 business rules}
- FR-001: ...
- FR-002: ...

## Success Criteria
{Measurable outcomes — derive from Section 3 success metrics}
- SC-001: ...

## Edge Cases
{Boundary behaviors — derive from Section 3 out-of-scope boundary conditions and Section 5 ERR-xx}
- EC-001: ...
```
