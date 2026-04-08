---
source_story: "./story-001-full-details.md"
source_feature_overview: "../feature-001-overview.md"
---

# Submit maintenance request — Behavioral Specification

## References
- Source story: [Story 001 Full Details](./story-001-full-details.md)
- Feature overview: [Feature Overview](../feature-001-overview.md)

## Overview
Residents need a structured way to submit maintenance issues so property staff can triage them without repeated follow-up.

## User Scenarios

### P1 — Happy Path
Resident opens the maintenance form, provides the required information, submits it, and receives a confirmation with the new request ID.

### P2 — Alternate Paths
- ALT-01: Resident saves the request as a draft and returns later to complete it.

### P3 — Error & Edge Cases
- ERR-01: Resident tries to submit without required fields and receives inline validation.
- ERR-02: Notification fails after request creation; the request is still created and the resident sees fallback confirmation.
- ERR-03: Resident attempts to edit an in-progress request and is blocked.

## Functional Requirements
- FR-001: The system must let an authenticated resident create a maintenance request for their active unit.
- FR-002: The system must require a category and description before submission.
- FR-003: The system must support saving the request as a draft.
- FR-004: The system must prevent residents from editing requests once the status is `In Progress`.

## Success Criteria
- SC-001: 90% of submitted requests include enough detail for first-pass triage within 2 minutes.
- SC-002: Average intake-to-assignment time decreases by 30% within 60 days of launch.

## Edge Cases
- EC-001: Required inputs are missing on submit.
- EC-002: Notification delivery fails after persistence succeeds.
- EC-003: Resident tries to edit a request that has already moved into active staff handling.
