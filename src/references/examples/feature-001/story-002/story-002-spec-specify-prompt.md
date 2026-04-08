---
source_story: "./story-002-full-details.md"
source_feature_overview: "../feature-001-overview.md"
---

# Attach photos to maintenance request — Behavioral Specification

## References
- Source story: [Story 002 Full Details](./story-002-full-details.md)
- Feature overview: [Feature Overview](../feature-001-overview.md)

## Overview
Residents need to attach supporting photos to a maintenance request so staff can understand the issue faster without manual follow-up.

## User Scenarios

### P1 — Happy Path
Resident opens the upload panel, selects valid image files, uploads them successfully, and sees thumbnails linked to the request.

### P2 — Alternate Paths
- ALT-01: Resident removes a selected file before the upload is finalized.

### P3 — Error & Edge Cases
- ERR-01: Resident selects an invalid file type or oversized file and that file is rejected.
- ERR-02: Object storage is unavailable and the resident is prompted to retry.
- ERR-03: Resident attempts to add photos after the request is `In Progress` and is blocked.

## Functional Requirements
- FR-001: The system must let a resident add up to 5 valid image files to a request they own.
- FR-002: The system must reject unsupported file types and oversized files before upload completes.
- FR-003: The system must link uploaded files to the maintenance request only after successful storage.
- FR-004: The system must block attachment changes once the request is `In Progress`.

## Success Criteria
- SC-001: 60% of plumbing and electrical requests include at least one supporting photo within 45 days of launch.
- SC-002: Clarification follow-up calls for photo-friendly issues decrease by 25% within 60 days of launch.

## Edge Cases
- EC-001: Invalid file type or size selected
- EC-002: Storage upload timeout during file submission
- EC-003: Resident attempts attachment changes after active staff handling starts
