## 1) Story Identity

| Field | Value |
| :--- | :--- |
| **Story ID / Title** | `story-002` — `Attach photos to maintenance request` |
| **Module** | Resident Operations |
| **Priority** | 3-Medium |
| **Story Points** | 3 |
| **Target Release** | Q2 2026 |
| **Sprint** | TBD |
| **Tags** | `maintenance` `attachments` `mobile` |
| **Dependencies** | `story-001`; object storage service available |
| **Assumptions** | Residents upload photos from a mobile device in most cases |

**Links**
- Designs / wireframes: [Feature Design Reference](../feature-001-design-reference.md)
- Related docs / policies: Media upload policy v2
- API docs / contracts: Object storage upload API v1

## 2) Narrative

- **As a:** resident who already created or saved a maintenance request
- **I want to:** attach photos to that request
- **So that:** property staff can understand the issue faster without asking me for more visual context

## 3) Context & Scope

### The Problem
- Many residents describe physical issues well enough to open a request, but staff still need photos to understand severity, location, or visible damage.

### Business Value
- Supporting photos reduce clarification calls and improve first-pass routing quality for maintenance staff.

### Success Metrics
- 60% of plumbing and electrical requests include at least one supporting photo within 45 days of launch.
- Average clarification follow-up calls for photo-friendly issues decreases by 25% within 60 days of launch.

### In Scope
- Resident opens the photo-upload entry point from a draft, new, or recently submitted maintenance request.
- Resident uploads one or more valid image files and sees thumbnail feedback.
- System stores image metadata and links the uploaded files to the maintenance request.

### Out of Scope / Non-Goals
- Image annotation or markup tools
- Video uploads

## 4) Actors & Permissions

### Actors
- **Primary actor:** authenticated resident who owns the maintenance request
- **Secondary actors / systems:** property operations coordinator, object storage service

### Role / Permission Matrix

| Role / Actor | Capabilities (View / Create / Edit / Delete / Admin) | Notes |
| :--- | :--- | :--- |
| Resident | View, Create, Delete own photos before active staff handling | Cannot modify another resident's request or photos |
| Operations Coordinator | View, Admin | May view attachments during triage but does not upload on behalf of the resident in this story |

## 5) Flow & Behavior

### Preconditions
- Resident is authenticated.
- Resident owns the maintenance request.
- The request status is `Draft`, `New`, or `Submitted`.

### Trigger
- Resident clicks `Add photos` from the request form or request details view.

### Main Flow — Happy Path
1. System opens the photo-upload panel for the selected maintenance request.
2. Resident selects one or more valid image files.
3. System validates the files and uploads them to storage.
4. System links the uploaded files to the maintenance request.
5. System shows thumbnail previews and confirms that the photos were attached successfully.

### Alternate Flows
- **ALT-01:** Resident removes a selected photo before the upload is finalized.

### Error States
- **ERR-01:** Resident selects a file with an unsupported type or a file larger than the allowed size; system blocks the upload and shows file-level validation.
- **ERR-02:** Object storage is unavailable during upload; system keeps the request unchanged, logs the failure, and shows a retry message.
- **ERR-03:** Resident attempts to add photos to a request already marked `In Progress`; system blocks the action and explains that attachments are no longer editable.

## 6) Business Rules (Traceable)

| Rule ID | Rule Statement | Source *(person or doc)* | Valid Examples | Invalid Examples |
| :--- | :--- | :--- | :--- | :--- |
| BR-01 | Uploaded files must be JPG, PNG, or HEIC and no larger than 10 MB each. | Media upload policy v2 | JPG file, 4.2 MB | PDF file, 12 MB |
| BR-02 | Residents may attach up to 5 photos per maintenance request in this release. | Product owner — Salma Nasser | 3 photos on one request | 6 photos on one request |
| BR-03 | Residents may add or remove photos only while the request status is `Draft`, `New`, or `Submitted`. | Operations lead — Mona Kareem | `New` request with 2 uploaded photos | `In Progress` request updated by resident |

## 7) Data Contract & Integrations

### Entities Touched
- MaintenanceRequestAttachment
- MaintenanceRequestAttachmentAudit

### Inputs

| Field Name | Type | Required? | Validation / Notes |
| :--- | :--- | :---: | :--- |
| request_id | UUID | Yes | Must belong to the authenticated resident |
| photo_file | Binary | Yes | JPG, PNG, or HEIC; max 10 MB |
| caption | String | No | Max 140 characters |

### Outputs / Storage

| Name | Type | Description |
| :--- | :--- | :--- |
| attachment_id | UUID | Unique attachment identifier |
| file_url | String | Stored media URL or object reference |
| upload_status | Enum | `Uploaded` or `Failed` |

### External Integrations

| System | Direction | Interface | Notes |
| :--- | :--- | :--- | :--- |
| Object storage service | Out | API | Stores uploaded files and returns object reference; see ERR-02 if unavailable |

### Side Effects

- **Notifications**: None
- **Events / Webhooks / Messages**: Publish `maintenance.request.photo_attached` when upload and attachment link succeed.
- **Audit Logs**: Record upload success, upload failure, attachment deletion, and blocked resident attempts with actor and timestamp.
- **Background Jobs**: Optional image optimization job after successful upload.

## 8) Non-Functional Requirements (NFRs)

### Performance
- Latency target: Upload validation feedback appears within 500 ms; upload progress begins within 2 seconds after selection.
- Throughput / volume expectations: Up to 5 images per request and up to 1,500 uploaded images per day across the portfolio.

### Reliability
- Timeouts: Storage upload timeout 10 seconds per file.
- Retries / backoff: Retry upload once after a transient failure if the resident explicitly retries.
- Idempotency: Duplicate attachment creation is prevented with client upload tokens tied to the request.
- Graceful degradation / fallback: Keep existing request data unchanged, log failure, and show a retry path when storage is unavailable.

### Security & Privacy
- AuthN / AuthZ: Only authenticated residents who own the request may upload or remove photos for that request.
- PII classification: Uploaded images may contain customer environment details and are treated as customer operational data.
- Encryption: TLS in transit; uploaded media encrypted at rest using platform-managed keys.
- Access / audit logging: Upload, delete, and access-denied attempts are logged for operations audit review.

### Observability
- **Logs**: upload started, upload succeeded, upload failed, invalid file rejected, resident upload blocked by status.
- **Metrics**: upload success rate, upload failure rate, average images per request, invalid-file rejection rate.
- **Alerts**: Alert if upload failure rate exceeds 8% over 15 minutes.
- **Traces**: Trace resident request to storage upload call when distributed tracing is available.

### Usability / Accessibility
- Upload progress, thumbnail states, and file-level validation must remain keyboard navigable and screen-reader accessible.

### Localization
- English only — no localization required.

## 9) Design & Technical Context

- **Design assets**: [Feature Design Reference](../feature-001-design-reference.md)
- **Technical notes / constraints**: Reuse the resident portal request shell and existing attachment upload component if compatible.
- **Architecture notes**: Attachments remain linked to the resident-ops request domain model; do not create a separate resident media service in this story.

## 10) Planning

### Risks
- Upload instability on mobile networks may create repeated retries and resident frustration if status feedback is unclear.

### Open Questions

| # | Question | Suggested Owner | Target Date |
| :--- | :--- | :--- | :--- |
| 1 | Confirm whether HEIC files should be transcoded after upload or preserved in original format. | Engineering lead | 2026-04-20 |

## 11) Acceptance Criteria (Gherkin)

```gherkin
Feature: Attach photos to maintenance request

  Background:
    Given an authenticated resident owns a maintenance request in status `Draft`, `New`, or `Submitted`
    And the resident is on the request form or request details view

  Scenario: Resident attaches valid photos successfully
    Given the resident opened the photo-upload panel
    When the resident selects two valid image files and confirms upload
    Then the system uploads the files and links them to the maintenance request
    And the resident sees thumbnail previews for the attached photos

  Scenario: ALT-01 — Resident removes a selected photo before finalizing upload
    Given the resident selected one or more valid image files
    When the resident removes one selected file before confirming upload
    Then the system excludes that file from upload and leaves the remaining selected files available

  Scenario: ERR-01 — Resident selects an invalid file
    Given the resident opened the photo-upload panel
    When the resident selects a PDF file larger than the allowed size
    Then the system blocks that file from uploading and shows file-level validation
    And no attachment record is created for that file

  Scenario: ERR-02 — Object storage is unavailable during upload
    Given the resident selected a valid image file
    When the upload request to object storage times out
    Then the system keeps the maintenance request unchanged and shows a retry message
    And the system records the upload failure for support monitoring

  Scenario: ERR-03 — Resident attempts to add photos to an in-progress request
    Given the resident owns a maintenance request with status `In Progress`
    When the resident attempts to open the photo-upload panel
    Then the system blocks the action and explains that attachments are no longer editable
    And no upload starts
```

## 12) Quality Gates

### Definition of Ready (DoR) — *BA completes before Sprint Planning*
- [x] Narrative is outcome-focused (problem + value, not a feature description)
- [x] In Scope has at least one explicit entry
- [x] Out of Scope / Non-Goals has at least one explicit entry
- [x] AC covers happy path + at least one alternate path + at least one error scenario
- [x] All ALT-xx IDs in Section 5 have a matching Gherkin scenario in Section 11
- [x] All ERR-xx IDs in Section 5 have a matching Gherkin scenario in Section 11
- [x] Business rules captured with IDs, sources, and examples — or explicitly "none"
- [x] Security/privacy NFRs captured (not blank, not skipped)
- [x] Observability NFRs captured (not blank, not skipped)
- [x] No `⚠️ TBD` items in: narrative, in-scope, happy path AC, security NFRs, observability NFRs
- [x] Dependencies identified — or explicitly "none"
- [x] Open questions have owners and target dates — or explicitly "none"
- [ ] Stakeholder confirmation received (or noted as pending with a date)

### Definition of Done (DoD) — *Dev completes before closing*
- [ ] All acceptance criteria pass
- [ ] Automated tests updated (unit + integration as applicable)
- [ ] Observability implemented for all logged events defined in Section 8
- [ ] Security / privacy controls verified against Section 8
- [ ] Feature verified in staging / test environment
- [ ] Documentation updated (user / admin / ops as applicable)

## 13) Implementation Constraints

### Linked Feature Context
- **Feature ID:** `feature-001`
- **Feature Overview File:** [Feature Overview](../feature-001-overview.md)
- **Feature Design Reference File:** [Feature Design Reference](../feature-001-design-reference.md)
- **Feature Feedback Log:** [Feature Feedback Log](../feature-001-resources/feedback-notes.md)
- **Feature Change Log:** [Feature Change Log](../feature-001-resources/change-requests.md)
- **Feature Diagrams Log:** [Feature Diagrams Log](../feature-001-resources/diagrams.md)
- **Related Stories:** [Story 001 Full Details](../story-001/story-001-full-details.md)

### Stack & File Constraints
- **Tech stack constraints:** Reuse the existing resident portal request shell and object-storage upload integration pattern.
- **Files / services in scope:** Not specified
- **Files / services off-limits:** None

### Implementation Guardrails
- Do not create attachment records until the file upload completes successfully.
- Do not allow resident attachment edits after the request reaches `In Progress`.

### Linked Design Prompt
- **Design Prompt ID:** DP-002
- **Design Prompt File:** [Story 002 Design Prompt](./story-002-design-prompt.md)

### Linked Spec-Kit Prompts
- **Specify File:** [Story 002 Specify Prompt](./story-002-spec-specify-prompt.md)
- **Plan File:** [Story 002 Plan Prompt](./story-002-spec-plan.md)
