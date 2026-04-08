---
source_story: "./story-002-full-details.md"
source_specify: "./story-002-spec-specify-prompt.md"
source_feature_overview: "../feature-001-overview.md"
---

# Attach photos to maintenance request — Technical Plan Context

## References
- Source story: [Story 002 Full Details](./story-002-full-details.md)
- Specify prompt: [Story 002 Specify Prompt](./story-002-spec-specify-prompt.md)
- Feature overview: [Feature Overview](../feature-001-overview.md)

Spec: [Story 002 Specify Prompt](./story-002-spec-specify-prompt.md)

## Data Model
- `MaintenanceRequestAttachment`: request_id, attachment_id, file_url, upload_status, caption
- `MaintenanceRequestAttachmentAudit`: actor, event_type, timestamp, attachment_id

## Integration Points
- Object storage upload API
- Event publication: `maintenance.request.photo_attached`
- Optional image-optimization job after successful upload

## Non-Functional Requirements

### Performance
- Upload validation feedback within 500 ms
- Upload progress begins within 2 seconds after file selection

### Security & Privacy
- Only request owners may upload or remove files
- Uploaded media treated as customer operational data
- TLS in transit and encrypted storage at rest

### Observability
- Log upload started, upload succeeded, upload failed, invalid file rejected, and blocked upload attempts
- Measure upload success/failure rates and invalid-file rejection rate
- Alert if upload failure rate exceeds 8% over 15 minutes

## Architecture Constraints
- Reuse the resident portal request shell and current upload integration pattern
- Do not create attachment records until storage upload succeeds
- Do not allow resident edits after request status becomes `In Progress`
