# Feature Design Reference

## 1) Identity

| Field | Value |
| :--- | :--- |
| **Feature ID / Title** | `feature-001` — `Resident Maintenance Intake` |
| **Status** | Draft |
| **Source Overview File** | [Feature Overview](./feature-001-overview.md) |
| **Primary Design Owner** | Design lead — Mariam Adel |

## 2) Shared UX Goals & Principles

- Make the resident feel confident that the issue has been captured correctly.
- Reduce staff follow-up by collecting structured context at the point of entry.
- Keep request creation and photo upload visually consistent so the flow feels like one continuous task.

## 3) Cross-Story Flows

- Resident opens the maintenance request flow from the portal dashboard.
- Resident completes the request form and sees a confirmation or saved-draft state.
- Resident can add supporting photos from the same request shell or the request details view without leaving the maintenance flow.

## 4) Shared Screens & Layouts

| Screen / Area | Used By Stories | Purpose | Notes |
| :--- | :--- | :--- | :--- |
| Request form shell | `story-001`, `story-002` | Shared container for request metadata and supporting content | Use persistent request summary card once a request exists |
| Request confirmation / details view | `story-001`, `story-002` | Confirm request creation and support follow-up actions | Photo upload entry point lives here after submission |

## 5) Shared Components & Patterns

| Component / Pattern | Used By Stories | Decision / Rule | Notes |
| :--- | :--- | :--- | :--- |
| Category selector | `story-001` | Use searchable dropdown with plain-language category labels | Keep helper text visible |
| Photo thumbnail grid | `story-002` | Show uploaded images as a two-column responsive grid with remove action in draft/new states only | Reuse status chip styles from request summary |
| Status banner / confirmation card | `story-001`, `story-002` | Use a persistent success state with request ID and next step guidance | Must handle notification fallback copy gracefully |

## 6) Content, Interaction & Accessibility Rules

### Content / Microcopy Rules
- Use resident-friendly wording such as `Report an issue` and `Add photos`.
- Error messages must tell the resident how to recover, not just that something failed.

### Interaction Rules
- Keep the primary action pinned at the bottom of the form on mobile.
- Surface validation inline at the field or thumbnail level.
- Do not block request creation if downstream notification fails.

### Accessibility / Responsiveness Rules
- Labels remain visible even when inputs are filled.
- Upload progress and validation errors must be announced to screen readers.
- Support mobile-first layouts with touch targets at least 44×44 px.

## 7) Global Visual / System Constraints

### Visual Constraints
- Reuse the resident portal card, form field, and status chip patterns.
- Avoid dense dashboard-style layouts for the resident request flow.

### Design System / Component Constraints
- Reuse the existing resident portal form framework and spacing scale.
- Do not introduce a new attachment pattern outside the existing request shell.

### Tooling Constraints
- If a design AI tool requires more detail, inline only the relevant shared rules from this file into the story prompt.

## 8) Assets & External References

| Asset / Reference | Type | Path / Link | How to Use It |
| :--- | :--- | :--- | :--- |
| Shared flow diagram | Mermaid | [Diagrams](./feature-001-resources/diagrams.md) | Use as the canonical cross-story flow reference |
| Feedback notes | Markdown | [Feedback Notes](./feature-001-resources/feedback-notes.md) | Apply confirmed UX feedback before sending story prompts |

## 9) Story Consumption Map

| Story ID | Consumes From This File | Story Output File | Notes |
| :--- | :--- | :--- | :--- |
| `story-001` | Request form shell, status banner, resident-friendly microcopy | [Story 001 Design Prompt](./story-001/story-001-design-prompt.md) | Request entry and confirmation states |
| `story-002` | Request details view, photo thumbnail grid, upload-state feedback rules | [Story 002 Design Prompt](./story-002/story-002-design-prompt.md) | Photo attach and upload error states |

## 10) Open Questions & Follow-Ups

| # | Question / Follow-Up | Owner | Target Date |
| :--- | :--- | :--- | :--- |
| 1 | Confirm whether uploaded photos should support inline cropping before upload in a future story. | Design lead | 2026-05-01 |
