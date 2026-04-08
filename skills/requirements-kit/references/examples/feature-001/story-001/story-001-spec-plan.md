---
source_story: "./story-001-full-details.md"
source_specify: "./story-001-spec-specify-prompt.md"
source_feature_overview: "../feature-001-overview.md"
---

# Submit maintenance request — Technical Plan Context

## References
- Source story: [Story 001 Full Details](./story-001-full-details.md)
- Specify prompt: [Story 001 Specify Prompt](./story-001-spec-specify-prompt.md)
- Feature overview: [Feature Overview](../feature-001-overview.md)

Spec: [Story 001 Specify Prompt](./story-001-spec-specify-prompt.md)

## Data Model
- `MaintenanceRequest`: category, description, preferred_contact_method, access_notes, status, request_id
- `MaintenanceRequestAudit`: actor, event_type, timestamp, request_id

## Integration Points
- Notification API after request creation
- Event publication: `maintenance.request.created`

## Non-Functional Requirements

### Performance
- p95 form submission under 800 ms excluding notification retry

### Security & Privacy
- Authenticated resident access only for own-unit requests
- Resident contact details treated as customer PII
- TLS in transit and encrypted storage at rest

### Observability
- Log request creation, draft saves, validation failures, notification failures, and blocked edits
- Measure submission volume, validation-failure rate, notification-failure rate, and intake-to-assignment time
- Alert if notification-failure rate exceeds 5% over 15 minutes

## Architecture Constraints
- Use the existing resident portal form framework and resident-ops service
- Do not roll back successful request creation when notification delivery fails
