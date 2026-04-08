## 1) Story Identity

| Field | Value |
| :--- | :--- |
| **Story ID / Title** | `story-001` — `Submit maintenance request` |
| **Module** | Resident Operations |
| **Priority** | 2-High |
| **Story Points** | 5 |
| **Target Release** | Q2 2026 |
| **Sprint** | TBD |
| **Tags** | `maintenance` `resident-portal` |
| **Dependencies** | Property directory service available; notification service available |
| **Assumptions** | Residents are already authenticated in the portal |

**Links**
- Designs / wireframes: [Feature Design Reference](../feature-001-design-reference.md)
- Related docs / policies: Maintenance intake policy v3
- API docs / contracts: Notification API v2

## 2) Narrative

- **As a:** resident submitting an issue for my apartment unit
- **I want to:** create a maintenance request with category, description, and preferred contact method
- **So that:** property staff can triage the issue without calling me back for missing details

## 3) Context & Scope

### The Problem
- Residents currently submit maintenance issues through free-text email, which causes missing details and repeated follow-up.

### Business Value
- Property operations staff receive structured requests and can route work orders faster.

### Success Metrics
- 90% of submitted requests include enough detail for first-pass triage within 2 minutes.
- Average intake-to-assignment time decreases by 30% within 60 days of launch.

### In Scope
- Resident opens a maintenance form from the portal.
- Resident selects a category and enters issue details.
- System creates a maintenance request and notifies the assigned property queue.

### Out of Scope / Non-Goals
- Technician scheduling
- Photo upload

## 4) Actors & Permissions

### Actors
- **Primary actor:** authenticated resident for a single property unit
- **Secondary actors / systems:** property operations coordinator, notification service

### Role / Permission Matrix

| Role / Actor | Capabilities (View / Create / Edit / Delete / Admin) | Notes |
| :--- | :--- | :--- |
| Resident | Create, View own requests | Cannot view requests from other residents |
| Operations Coordinator | View, Edit, Admin | Can reassign or reprioritize incoming requests |

## 5) Flow & Behavior

### Preconditions
- Resident is authenticated.
- Resident has an active unit on file.

### Trigger
- Resident clicks `Report an issue` from the resident portal.

### Main Flow — Happy Path
1. System opens the maintenance request form for the resident's active property.
2. Resident selects a category, enters a description, and chooses a preferred contact method.
3. Resident submits the form.
4. System validates required fields and creates the request with status `New`.
5. System shows a confirmation message and sends the request to the property operations queue.

### Alternate Flows
- **ALT-01:** Resident saves the request as a draft and returns later to submit it.

### Error States
- **ERR-01:** Resident submits without a category or description; system blocks submission and shows inline validation.
- **ERR-02:** Notification service is unavailable after request creation; system still creates the request, records the failed notification event, and shows a confirmation that staff will still see the request.
- **ERR-03:** Resident attempts to edit a request after property staff marked it `In Progress`; system blocks editing and explains that updates must be added as comments instead.

## 6) Business Rules (Traceable)

| Rule ID | Rule Statement | Source *(person or doc)* | Valid Examples | Invalid Examples |
| :--- | :--- | :--- | :--- | :--- |
| BR-01 | Category and description are required before submission. | Maintenance intake policy v3 | Category `Plumbing` with description `Kitchen sink leaking under cabinet` | Blank category with description only |
| BR-02 | Residents may edit only requests in `Draft` or `New` status. | Operations lead — Mona Kareem | Request status `New` can be edited by resident | Request status `In Progress` edited by resident |

## 7) Data Contract & Integrations

### Entities Touched
- MaintenanceRequest
- MaintenanceRequestAudit

### Inputs

| Field Name | Type | Required? | Validation / Notes |
| :--- | :--- | :---: | :--- |
| category | Enum | Yes | Must be one of the configured maintenance categories |
| description | String | Yes | 20 to 1000 characters |
| preferred_contact_method | Enum | Yes | Phone, Email, SMS |
| access_notes | String | No | Max 500 characters |

### Outputs / Storage

| Name | Type | Description |
| :--- | :--- | :--- |
| request_id | UUID | Unique maintenance request identifier |
| status | Enum | Initial status is `New` or `Draft` |

### External Integrations

| System | Direction | Interface | Notes |
| :--- | :--- | :--- | :--- |
| Notification API | Out | API | Send queue notification after request creation; see ERR-02 if unavailable |

### Side Effects

- **Notifications**: Send property queue notification with request summary after successful creation.
- **Events / Webhooks / Messages**: Publish `maintenance.request.created` after persistence succeeds.
- **Audit Logs**: Record create, edit, and notification-failure events with actor and timestamp.
- **Background Jobs**: None

## 8) Non-Functional Requirements (NFRs)

### Performance
- Latency target: p95 form submission under 800 ms excluding notification retry.
- Throughput / volume expectations: Up to 2,000 requests per day across the portfolio.

### Reliability
- Timeouts: Notification API timeout 3 seconds.
- Retries / backoff: Retry notification up to 2 times with exponential backoff.
- Idempotency: Duplicate submit protection via client request token.
- Graceful degradation / fallback: Create request even if notification fails, then log and surface fallback confirmation.

### Security & Privacy
- AuthN / AuthZ: Only authenticated residents tied to a unit may create requests; resident access is scoped to their own requests.
- PII classification: Resident contact details are internal operational data and must be handled as customer PII.
- Encryption: TLS in transit; resident contact details encrypted at rest using platform standard key management.
- Access / audit logging: Create, edit, and access-denied attempts logged for operations audit review.

### Observability
- **Logs**: request created, draft saved, validation failed, notification failed, resident edit blocked.
- **Metrics**: submissions per day, validation-failure rate, notification-failure rate, intake-to-assignment time.
- **Alerts**: Alert if notification-failure rate exceeds 5% over 15 minutes.
- **Traces**: Not required — single-service, no distributed tracing needed.

### Usability / Accessibility
- Form labels must remain visible and keyboard navigable; validation messages must be announced to screen readers.

### Localization
- English only — no localization required.

## 9) Design & Technical Context

- **Design assets**: [Feature Design Reference](../feature-001-design-reference.md)
- **Technical notes / constraints**: Use the existing resident portal form framework.
- **Architecture notes**: Maintenance requests remain in the resident-ops service; do not introduce a new service.

## 10) Planning

### Risks
- Notification failures could delay staff awareness if alerting is not configured correctly.

### Open Questions

| # | Question | Suggested Owner | Target Date |
| :--- | :--- | :--- | :--- |
| 1 | Confirm whether the confirmation state should include a direct call-to-action for photo upload once story-002 ships. | Product owner | 2026-04-20 |

## 11) Acceptance Criteria (Gherkin)

```gherkin
Feature: Submit maintenance request

  Background:
    Given an authenticated resident with an active unit
    And the resident is on the resident portal

  Scenario: Resident submits a maintenance request successfully
    Given the resident opened the maintenance request form
    When the resident selects a category, enters a valid description, and submits the form
    Then the system creates a maintenance request with status `New`
    And the resident sees a confirmation message with the request identifier

  Scenario: ALT-01 — Resident saves a draft maintenance request
    Given the resident opened the maintenance request form
    When the resident enters partial information and clicks save draft
    Then the system stores the request with status `Draft`

  Scenario: ERR-01 — Required fields are missing on submit
    Given the resident opened the maintenance request form
    When the resident submits without a category or description
    Then the system blocks submission and shows inline validation messages
    And no maintenance request is created

  Scenario: ERR-02 — Notification service is unavailable after creation
    Given the resident submitted a valid maintenance request
    When the notification service times out
    Then the system still creates the maintenance request
    And the system records the notification failure and shows fallback confirmation to the resident

  Scenario: ERR-03 — Resident attempts to edit an in-progress request
    Given a resident owns a maintenance request with status `In Progress`
    When the resident attempts to edit the request
    Then the system blocks the edit and explains that updates must be added as comments instead
    And no status or request details are changed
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
- **Related Stories:** [Story 002 Full Details](../story-002/story-002-full-details.md)

### Stack & File Constraints
- **Tech stack constraints:** Must use the existing resident portal form framework and resident-ops service.
- **Files / services in scope:** Not specified
- **Files / services off-limits:** None

### Implementation Guardrails
- All request persistence must remain in the resident-ops service.
- Notification failure must not roll back successful request creation.

### Linked Design Prompt
- **Design Prompt ID:** DP-001
- **Design Prompt File:** [Story 001 Design Prompt](./story-001-design-prompt.md)

### Linked Spec-Kit Prompts
- **Specify File:** [Story 001 Specify Prompt](./story-001-spec-specify-prompt.md)
- **Plan File:** [Story 001 Plan Prompt](./story-001-spec-plan.md)
