# Feature Overview

This is the canonical source-of-truth document for a feature package.

**Output file:** `requirements/feature-[N]/feature-[N]-overview.md`

Before filling this template:

1. Use one overview per feature package.
2. Make sure the package represents one coherent outcome area. If the brief contains multiple distinct outcomes, workflows, or delivery slices, split them into separate feature packages first.
3. Keep story rows in backlog order.
4. Treat this file as canonical for story order, shared resources, shared design references, and cross-story relationships.
5. If any story file disagrees with this overview, update the story file to match this overview.
6. Use basic inline Markdown links for human-facing references, for example `[Story 001 Full Details](./story-001/story-001-full-details.md)`. Do not use reference-style links.
7. Never invent missing rules, dependencies, or scope. Use `⚠️ TBD — ...` for anything unconfirmed.

---

## 1) Feature Identity

| Field | Value |
| :--- | :--- |
| **Feature ID / Title** | `feature-[N]` — `[Feature title]` *(required)* |
| **Module / Product Area** | *(required)* |
| **Status** | *(required — e.g., Discovery / Draft / Ready for Review / Approved / In Delivery)* |
| **Priority** | *(required — pick one: 1-Critical / 2-High / 3-Medium / 4-Low)* |
| **Target Release** | *(optional — write `TBD` if unknown)* |
| **Primary Owner** | *(required — person or role)* |
| **Feature Folder** | `./` |

**Linked feature files**
- **Design reference:** [Feature Design Reference](./feature-[N]-design-reference.md)
- **Feedback log:** [Feedback Notes](./feature-[N]-resources/feedback-notes.md)
- **Change log / review log:** [Change Requests](./feature-[N]-resources/change-requests.md)
- **Diagrams log:** [Diagrams](./feature-[N]-resources/diagrams.md)

---

## 2) Goal & Value

### Problem *(required)*
- 

### Business Value *(required)*
- 

### Success Metrics *(required — at least one measurable KPI)*
- 

---

## 3) Scope

### In Scope *(required)*
- 

### Out of Scope / Non-Goals *(required — at least one entry)*
- 

---

## 4) Shared Context

### Shared Actors / Personas
- 

### Shared Dependencies
- 

### Shared Assumptions
- 

### Shared Constraints / NFR Context
- 

---

## 5) Story Map & Backlog

One row per story. Keep rows in priority / implementation order. `Story File` is required and should use a basic inline Markdown link. `Depends On` and `Related Stories` must use story IDs such as `story-001` or `None`.

| Story ID | Story Title | Outcome | Status | Depends On | Related Stories | Story File |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `story-001` | *(required)* | *(required)* | *(Draft / Ready / etc.)* | `None` | `None` | [Story 001 Full Details](./story-001/story-001-full-details.md) |

---

## 6) Cross-Story Dependency Matrix

List only real dependencies or sequencing relationships. If none exist, write `No cross-story dependencies.` and remove the table.

| Story | Depends On | Relationship | Notes |
| :--- | :--- | :--- | :--- |
| `story-002` | `story-001` | *(e.g., Reuses created record, builds on shared screen, requires previous persistence capability)* | *(optional)* |

---

## 7) Shared Rules & Constraints

### Shared Business Rules
- 

### Shared Integrations / Data Contracts
- 

### Shared Design / System Constraints
- 

---

## 8) Risks, Open Questions, and Assumptions

### Risks
- 

### Open Questions

| # | Question | Suggested Owner | Target Date |
| :--- | :--- | :--- | :--- |
| 1 | *(question)* | *(owner)* | *(date or `TBD`)* |

### Assumptions to Validate

| # | Assumption | Validation Plan | Owner | Target Date |
| :--- | :--- | :--- | :--- | :--- |
| 1 | *(assumption)* | *(how it will be validated)* | *(owner)* | *(date or `TBD`)* |

---

## 9) Shared Artifact Index

These paths are maintained from the feature folder. Use basic inline Markdown links for generated artifacts. If a derivative artifact has not been produced yet, write `None`.

| Artifact | Path | Notes |
| :--- | :--- | :--- |
| Feature design reference | [Feature Design Reference](./feature-[N]-design-reference.md) | *(required)* |
| Feedback notes | [Feedback Notes](./feature-[N]-resources/feedback-notes.md) | *(required)* |
| Change requests | [Change Requests](./feature-[N]-resources/change-requests.md) | *(required)* |
| Diagrams | [Diagrams](./feature-[N]-resources/diagrams.md) | *(required)* |

### Story Artifact Index

| Story ID | Full Details | Design Prompt | Specify Prompt | Plan Prompt |
| :--- | :--- | :--- | :--- | :--- |
| `story-001` | [Story 001 Full Details](./story-001/story-001-full-details.md) | [Story 001 Design Prompt](./story-001/story-001-design-prompt.md) | [Story 001 Specify Prompt](./story-001/story-001-spec-specify-prompt.md) | [Story 001 Plan Prompt](./story-001/story-001-spec-plan.md) |
