# Feature Overview

## 1) Feature Identity

| Field | Value |
| :--- | :--- |
| **Feature ID / Title** | `feature-001` — `Resident Maintenance Intake` |
| **Module / Product Area** | Resident Operations |
| **Status** | Ready for Review |
| **Priority** | 2-High |
| **Target Release** | Q2 2026 |
| **Primary Owner** | Product owner — Salma Nasser |
| **Feature Folder** | `./` |

**Linked feature files**
- **Design reference:** [Feature Design Reference](./feature-001-design-reference.md)
- **Feedback log:** [Feedback Notes](./feature-001-resources/feedback-notes.md)
- **Change log / review log:** [Change Requests](./feature-001-resources/change-requests.md)
- **Diagrams log:** [Diagrams](./feature-001-resources/diagrams.md)

## 2) Goal & Value

### Problem
- Residents currently submit maintenance issues through unstructured channels, which creates missing details, duplicate follow-up, and slow assignment.

### Business Value
- Property operations receives structured requests with consistent intake data, faster triage, and clearer issue history.

### Success Metrics
- 90% of requests include enough detail for first-pass triage within 2 minutes.
- Average intake-to-assignment time decreases by 30% within 60 days of launch.
- 60% of plumbing and electrical requests include at least one supporting photo within 45 days of the photo-upload story launch.

## 3) Scope

### In Scope
- Resident creates a structured maintenance request from the portal.
- Resident uploads supporting photos to a draft or newly created maintenance request.
- Property operations receives structured request data and supporting context without manual follow-up.

### Out of Scope / Non-Goals
- Technician scheduling
- Resident payment disputes
- Staff-side annotation tools for uploaded photos

## 4) Shared Context

### Shared Actors / Personas
- Authenticated resident associated with a single property unit
- Property operations coordinator
- Notification service
- Object storage service

### Shared Dependencies
- Resident portal authentication
- Property directory service
- Notification API
- Object storage service with pre-signed upload support

### Shared Assumptions
- Residents already have an active unit record in the portal.
- Maintenance categories are centrally configured.
- Uploaded photos are attached to a single maintenance request and are not reused across requests.

### Shared Constraints / NFR Context
- Resident data and uploaded media are treated as customer operational data.
- Shared form interactions must remain keyboard accessible and screen-reader friendly.
- Photo upload failures must not corrupt or delete an existing maintenance request.

## 5) Story Map & Backlog

| Story ID | Story Title | Outcome | Status | Depends On | Related Stories | Story File |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `story-001` | Submit maintenance request | Resident creates a structured request with enough information for first-pass triage | Ready for Review | `None` | `story-002` | [Story 001 Full Details](./story-001/story-001-full-details.md) |
| `story-002` | Attach photos to maintenance request | Resident adds supporting photos to improve issue clarity without blocking the base request flow | Draft | `story-001` | `story-001` | [Story 002 Full Details](./story-002/story-002-full-details.md) |

## 6) Cross-Story Dependency Matrix

| Story | Depends On | Relationship | Notes |
| :--- | :--- | :--- | :--- |
| `story-002` | `story-001` | Reuses the maintenance request identity and request details entry point | Photo upload is only valuable once a resident can create or save a maintenance request |

## 7) Shared Rules & Constraints

### Shared Business Rules
- Residents may act only on requests tied to their own unit.
- Requests already marked `In Progress` may not be edited by residents.

### Shared Integrations / Data Contracts
- Request creation publishes `maintenance.request.created`.
- Photo upload records must remain linked to a single `request_id`.

### Shared Design / System Constraints
- Reuse the same resident portal form shell and request details layout across stories.
- Keep attachment guidance and file-state feedback consistent across all maintenance-request surfaces.

## 8) Risks, Open Questions, and Assumptions

### Risks
- Notification or storage instability may reduce staff confidence if fallback messaging is vague.

### Open Questions

| # | Question | Suggested Owner | Target Date |
| :--- | :--- | :--- | :--- |
| 1 | Confirm whether HEIC images should be stored natively or transcoded to JPG after upload. | Engineering lead | 2026-04-20 |

### Assumptions to Validate

| # | Assumption | Validation Plan | Owner | Target Date |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Residents will usually upload photos from mobile devices. | Validate with analytics after launch and resident interviews during pilot. | Product owner | 2026-05-15 |

## 9) Shared Artifact Index

| Artifact | Path | Notes |
| :--- | :--- | :--- |
| Feature design reference | [Feature Design Reference](./feature-001-design-reference.md) | Shared source of design truth |
| Feedback notes | [Feedback Notes](./feature-001-resources/feedback-notes.md) | Workshop and stakeholder notes |
| Change requests | [Change Requests](./feature-001-resources/change-requests.md) | Critique and rewrite requests |
| Diagrams | [Diagrams](./feature-001-resources/diagrams.md) | Shared flow diagrams |

### Story Artifact Index

| Story ID | Full Details | Design Prompt | Specify Prompt | Plan Prompt |
| :--- | :--- | :--- | :--- | :--- |
| `story-001` | [Story 001 Full Details](./story-001/story-001-full-details.md) | [Story 001 Design Prompt](./story-001/story-001-design-prompt.md) | [Story 001 Specify Prompt](./story-001/story-001-spec-specify-prompt.md) | [Story 001 Plan Prompt](./story-001/story-001-spec-plan.md) |
| `story-002` | [Story 002 Full Details](./story-002/story-002-full-details.md) | [Story 002 Design Prompt](./story-002/story-002-design-prompt.md) | [Story 002 Specify Prompt](./story-002/story-002-spec-specify-prompt.md) | [Story 002 Plan Prompt](./story-002/story-002-spec-plan.md) |
