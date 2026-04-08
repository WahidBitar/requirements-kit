# Feature Design Reference

Use this file for shared human-readable design context that spans multiple stories in the same feature.

**Output file:** `requirements/feature-[N]/feature-[N]-design-reference.md`

This file is not the story-level AI prompt. It is the shared source that story-level design prompts should consume.

Before filling this template:

1. Reuse this file for cross-story flows, shared screens, shared components, and global design constraints.
2. Keep story-specific prompt wording out of this file unless it applies across multiple stories.
3. If a design detail applies to only one story, keep it in that story's `story-[N]-design-prompt.md`.
4. Use basic inline Markdown links for local markdown references, for example `[Feature Overview](./feature-[N]-overview.md)`. Do not use reference-style links.
5. Mark unconfirmed design decisions as `⚠️ TBD — confirm with design lead`.

---

## 1) Identity

| Field | Value |
| :--- | :--- |
| **Feature ID / Title** | `feature-[N]` — `[Feature title]` *(required)* |
| **Status** | *(Draft / Reviewed / Approved / Needs Update)* |
| **Source Overview File** | [Feature Overview](./feature-[N]-overview.md) |
| **Primary Design Owner** | *(person or role; `TBD` if unknown)* |

---

## 2) Shared UX Goals & Principles

- 

---

## 3) Cross-Story Flows

Describe the end-to-end flows, shared user journeys, or transitions that span more than one story.

- 

---

## 4) Shared Screens & Layouts

| Screen / Area | Used By Stories | Purpose | Notes |
| :--- | :--- | :--- | :--- |
| *(e.g., Request form shell)* | `story-001`, `story-002` | *(shared container or flow step)* | *(optional)* |

---

## 5) Shared Components & Patterns

| Component / Pattern | Used By Stories | Decision / Rule | Notes |
| :--- | :--- | :--- | :--- |
| *(e.g., Category selector)* | `story-001` | *(use dropdown with search)* | *(optional)* |

---

## 6) Content, Interaction & Accessibility Rules

### Content / Microcopy Rules
- 

### Interaction Rules
- 

### Accessibility / Responsiveness Rules
- 

---

## 7) Global Visual / System Constraints

### Visual Constraints
- 

### Design System / Component Constraints
- 

### Tooling Constraints
- 

---

## 8) Assets & External References

| Asset / Reference | Type | Path / Link | How to Use It |
| :--- | :--- | :--- | :--- |
| *(e.g., Current flow screenshot)* | *(PNG / Figma / PDF / URL)* | *(path or link)* | *(usage instruction)* |

---

## 9) Story Consumption Map

Use this section to show which shared design decisions each story consumes.

| Story ID | Consumes From This File | Story Output File | Notes |
| :--- | :--- | :--- | :--- |
| `story-001` | *(screens, components, or rules referenced)* | [Story 001 Design Prompt](./story-001/story-001-design-prompt.md) | *(optional)* |

---

## 10) Open Questions & Follow-Ups

| # | Question / Follow-Up | Owner | Target Date |
| :--- | :--- | :--- | :--- |
| 1 | *(question)* | *(owner)* | *(date or `TBD`)* |
