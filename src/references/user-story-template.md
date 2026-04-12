# Story Full Details Specification

This template is the canonical body for `story-[N]-full-details.md`.

Before filling this template:
1. Verify the story belongs to the correct feature package and has already been placed in that feature overview story map (see Feature Decomposition Signals and Story Decomposition Signals in SKILL.md). If the input spans multiple features, confirm the feature split first. If the selected feature still describes multiple stories, update the feature overview before filling this template.
2. Fill every section in order. Do not skip sections.
3. If a section is genuinely not applicable, write the designated N/A phrase — **never leave a field blank**.
4. For every unknown or unconfirmed item, use: `⚠️ TBD — [specific question about what's missing]` inline, and add a corresponding row in Section 10 (Open Questions).
5. Never invent business rules, data fields, integration specs, or NFRs. If it wasn't in the input, it is `⚠️ TBD`.
6. After completing the template, evaluate Section 12 (DoR checklist) honestly. Check only items that are genuinely satisfied by the content written above.

---

## 1) Story Identity

| Field | Value |
| :--- | :--- |
| **Story ID / Title** | `[ID]` — `[Action-oriented title: verb + object, e.g., "Submit Expense Report"]` *(required)* |
| **Module** | *(required — name of the system module, functional area, or product area)* |
| **Priority** | *(required — pick one: 1-Critical / 2-High / 3-Medium / 4-Low)* |
| **Story Points** | *(optional — write "TBD" if unknown)* |
| **Target Release** | *(optional — e.g., v2.4 / Q3 2025; write "TBD" if unknown)* |
| **Sprint** | *(optional — set at sprint planning; write "TBD" if unknown)* |
| **Tags** | *(optional — e.g., `payments` `mobile` `approval-flow`; write "None" if not applicable)* |
| **Dependencies** | *(required — list stories or systems this is blocked by or blocking; write "None" if none)* |
| **Assumptions** | *(required — list unverified facts being relied on; write "None" if none)* |

**Links** *(write "None" for any link type that does not yet exist; use basic inline Markdown links for repo files)*
- Designs / wireframes:
- Related docs / policies:
- API docs / contracts:

The Story ID should follow the project's naming convention. If unknown, use `⚠️ TBD — confirm ID format with team`. The title must be action-oriented (verb + object). A title that is only a noun phrase ("User Dashboard") is not acceptable.

---

## 2) Narrative

Use the specific persona from Phase 2 of the BA session — not a generic actor like "the user" or "admin". If the persona is unknown, use `⚠️ TBD — confirm primary user persona` and add to Section 10.

- **As a:** *(specific user persona or role — not "user")*
- **I want to:** *(the specific action they want to take)*
- **So that:** *(the measurable business or personal value they gain — not "I can use the system")*

---

## 3) Context & Scope

Every sub-section below is required. "Out of Scope / Non-Goals" must have at least one entry — this is not optional. If it truly doesn't exist yet, write `⚠️ TBD — confirm non-goals with product owner` and add to Section 10.

### The Problem *(required — why are we building this now?)*
-

### Business Value *(required — who benefits, and how?)*
-

### Success Metrics *(required — at least one measurable KPI post-launch)*
-

### In Scope *(required — core behaviors expected in this story; be explicit)*
-

### Out of Scope / Non-Goals *(required — at least one entry; write what we are explicitly NOT building)*
-

---

## 4) Actors & Permissions

### Actors *(required)*
- **Primary actor:** *(specific persona — not "user")*
- **Secondary actors / systems:** *(other humans, services, or systems that interact with this flow; write "None" if none)*

### Role / Permission Matrix

Add one row per role. Write `"N/A — single role, no permission matrix needed"` and remove the table only if there is genuinely one role with zero permission distinctions. If permissions were not discussed, add `⚠️ TBD — confirm role permissions with [suggested owner]` and add to Section 10.

| Role / Actor | Capabilities (View / Create / Edit / Delete / Admin) | Notes |
| :--- | :--- | :--- |
| *(e.g., Standard User)* | *(e.g., Create, View own records only)* | *(e.g., Cannot view other users' records)* |

---

## 5) Flow & Behavior

Capture the happy path first, then alternates, then errors — in that order. Every ALT-xx and ERR-xx defined here **must** have a matching Gherkin scenario in Section 11. If you generate IDs here that have no matching scenario, the story is invalid. Cross-check before outputting.

### Preconditions *(required — what must be true before the flow starts)*
-

### Trigger *(required — the exact action or event that initiates the flow)*
-

### Main Flow — Happy Path *(required — number each step; minimum 3 steps)*
1.
2.
3.

### Alternate Flows

*(Valid diversions from the main path — e.g., optional steps, different valid states. Each ID defined here MUST have a matching Scenario in Section 11. Write "None" and remove the list if no alternates exist. Think carefully — alternates are common.)*

- **ALT-01:**
- **ALT-02:**

### Error States

*(What happens when things go wrong — e.g., validation failure, unavailable dependency, unauthorized access. Each ID defined here MUST have a matching Scenario in Section 11. Write "None" and remove the list only if the system has zero possible error states — which is rare.)*

If error states were not discussed, do not write "None". Instead write `⚠️ TBD — error cases not yet defined; recommend targeted session` and add to Section 10.

**Prohibition scenarios:** If the story involves user roles or access control, also capture prohibition scenarios — cases where a user attempts an action they are not permitted to perform (e.g., "Non-admin user attempts to delete a record", "User tries to submit a form while approval is pending"). Capture these as ERR-xx entries. Each must have a matching Gherkin scenario in Section 11 that specifies what the user sees AND what the system does.

- **ERR-01:**
- **ERR-02:**

---

## 6) Business Rules (Traceable)

Required. If none apply, write exactly: `"No complex business rules apply."` and remove the table. Every rule must have a Source — if unknown, write `Source: unconfirmed — verify with [suggested owner]` and add to Section 10. Never invent rules. Never omit the valid/invalid examples.

| Rule ID | Rule Statement | Source *(person or doc)* | Valid Examples | Invalid Examples |
| :--- | :--- | :--- | :--- | :--- |
| BR-01 | *(precise rule — not "standard validation")* | *(named person or document)* | *(concrete example that passes)* | *(concrete example that fails)* |

---

## 7) Data Contract & Integrations

Complete all sub-sections. Use `⚠️ TBD` for unknown fields — do not omit them. For integrations, always describe the error behavior (what happens if the integration is unavailable).

### Entities Touched *(required — DB tables, objects, or records CRUD'd; write "None" if no persistence)*
-

### Inputs

*(Add one row per input field. Write `"No inputs — this story has no user or system inputs"` and remove the table if truly none.)*

| Field Name | Type | Required? | Validation / Notes |
| :--- | :--- | :---: | :--- |
| *(e.g., email_address)* | *(e.g., String)* | Yes | *(e.g., Valid email format; max 255 chars)* |

### Outputs / Storage

*(Add one row per output. Write `"No outputs"` and remove the table if truly none.)*

| Name | Type | Description |
| :--- | :--- | :--- |
| *(e.g., order_id)* | *(e.g., UUID)* | *(e.g., Unique identifier generated on creation)* |

### External Integrations

*(Add one row per external system. Write `"No external integrations"` and remove the table if none. Always describe what happens on failure — ERR-xx reference preferred.)*

| System | Direction | Interface | Notes |
| :--- | :--- | :--- | :--- |
| *(e.g., Stripe)* | *(In / Out / Both)* | *(API / Webhook / File / Queue / SDK)* | *(e.g., Called at checkout; see ERR-02 if unavailable)* |

### Side Effects

For each item below, write the specific behavior or "None". Never leave these blank.

- **Notifications** *(email / SMS / in-app — who receives what, when)*:
- **Events / Webhooks / Messages** *(what is published, on what condition, to what topic/queue)*:
- **Audit Logs** *(what is recorded, by whom, in what format)*:
- **Background Jobs** *(what is triggered, when, what it does)*:

---

## 8) Non-Functional Requirements (NFRs)

Security & Privacy and Observability are **mandatory** — every story must address these two subsections. Never omit them. If the specific details were not provided, use `⚠️ TBD — [specific question]` rather than leaving them blank or skipping. All other subsections: if not applicable, write the designated phrase shown in each heading.

### Performance *(write `"No specific performance targets defined"` if not applicable)*
- Latency target *(e.g., p95 < 500ms under normal load)*:
- Throughput / volume expectations *(e.g., 1,000 records/day, 500 concurrent users)*:

### Reliability *(write `"No specific reliability requirements beyond platform defaults"` if not applicable)*
- Timeouts *(when and what value)*:
- Retries / backoff *(how many retries, with what delay)*:
- Idempotency *(is this operation safe to retry? how is idempotency guaranteed?)*:
- Graceful degradation / fallback *(what happens when a dependency is down?)*:

### Security & Privacy *(required — every story must address this)*
- AuthN / AuthZ *(who is allowed, how is it enforced)*:
- PII classification *(state `"No PII involved"` if none; otherwise classify and state handling)*:
- Encryption *(in transit / at rest — what is encrypted and how)*:
- Access / audit logging *(what actions are logged, for how long, accessible to whom)*:

### Observability *(required — every story must address this)*
- **Logs** *(what specific events must be logged — list them)*:
- **Metrics** *(what to measure — list them)*:
- **Alerts** *(what conditions should page/alert — write `"None"` if no alerting required)*:
- **Traces** *(write `"Not required — single-service, no distributed tracing needed"` if not applicable)*:

### Usability / Accessibility *(write `"Not applicable — no UI in this story"` if backend only)*
-

### Localization *(write `"English only — no localization required"` if not applicable)*
-

---

## 9) Design & Technical Context

For each item, write "None" or "TBD" if not yet available. Do not leave blank.

- **Design assets** *(Figma / wireframes — link or description)*:
- **Technical notes / constraints** *(e.g., must use existing auth library, max payload 10MB)*:
- **Architecture notes** *(e.g., async processing required, must be idempotent, read replica usage)*:

---

## 10) Planning

### Risks *(write `"No identified risks at this time"` if none — but think carefully)*
-

### Open Questions

Every `⚠️ TBD` item placed anywhere in this template **must** appear here as a row with a suggested owner. Every unresolved DoR item from Section 12 must also appear here. Do not write "No open questions" if any `⚠️ TBD` items exist above.

| # | Question | Suggested Owner | Target Date |
| :--- | :--- | :--- | :--- |
| 1 | *(question)* | *(suggested role or person)* | *(target date or "TBD")* |

---

## 11) Acceptance Criteria (Gherkin)

Mandatory rules:
1. Every `Scenario: ALT-xx` title **must** use an ID that exists in Section 5 Alternate Flows.
2. Every `Scenario: ERR-xx` title **must** use an ID that exists in Section 5 Error States.
3. If Section 5 has ALT flows, there must be at least one ALT scenario here. If Section 5 has ERR states, there must be at least one ERR scenario here.
4. Given/When/Then steps must be specific and testable. **Never** write vague outcomes like "Then the system works correctly."
5. The Background block must reflect the preconditions from Section 5.
6. Before outputting this section, cross-check: count ALT-xx IDs in Section 5 → count ALT scenarios here. Count ERR-xx IDs in Section 5 → count ERR scenarios here. Flag any mismatch.

```gherkin
Feature: [Feature name — match the story title]

  Background:
    Given [Common preconditions derived from Section 5 Preconditions — be specific]
    And   [Additional precondition if needed]

  # ── Happy Path ────────────────────────────────────────────────────────────

  Scenario: [Describe the successful case specifically — not "happy path"]
    Given [Specific state before the action]
    When  [Specific action taken by the actor]
    Then  [Specific, measurable outcome — include what the user sees]
    And   [Additional assertion — e.g., what was stored, what was sent]

  # ── Alternate Flows ───────────────────────────────────────────────────────
  # One Scenario per ALT-xx defined in Section 5.
  # Remove this block entirely if Section 5 Alternate Flows = "None".

  Scenario: ALT-01 — [Title must match ALT-01 from Section 5 exactly]
    Given [Specific state that triggers the alternate path]
    When  [Action]
    Then  [Expected outcome for this alternate path]

  # ── Error Handling ────────────────────────────────────────────────────────
  # One Scenario per ERR-xx defined in Section 5.
  # Remove this block entirely if Section 5 Error States = "None".

  Scenario: ERR-01 — [Title must match ERR-01 from Section 5 exactly]
    Given [State that leads to the error condition]
    When  [Action that triggers the error]
    Then  [Specific error outcome — what the user sees AND what the system does]
    And   [Any additional system behavior — e.g., "And no record is created"]

  # ── Prohibition / Access Control ──────────────────────────────────────────
  # One Scenario per prohibition ERR-xx defined in Section 5.
  # Remove this block entirely if Section 4 Role Matrix has a single role with no access restrictions.

  Scenario: ERR-xx — [Actor] attempts [forbidden action]
    Given [a user authenticated as a role that does not have permission for this action]
    When  [user attempts the forbidden action]
    Then  [specific block response — what the user sees: error message, redirect, disabled control]
    And   [system behavior: no data changed, audit log entry written, etc.]
```

---

## 12) Quality Gates

This is the authoritative DoR checklist for the suite. If any wording difference exists between this list and the copies in SKILL.md, this version takes precedence.

**Pre-evaluation scan:** Before checking any DoR item, scan all filled fields in this story for vague or unmeasurable language. Vague signals include: "handles appropriately", "the system processes it", "standard [anything]", "simple validation", "reasonable time", "as needed". Any filled field containing these terms without a concrete definition must be corrected or converted to `⚠️ TBD` before the DoR evaluation proceeds. Flag each correction explicitly.

Evaluate each item below against the content actually written in this story. Check `[x]` only if the item is genuinely satisfied. If an item cannot be confirmed, leave it `[ ]` and verify it appears as an open question in Section 10 with a suggested owner. **Do not check all boxes by default.** After evaluating, output the checklist with results and a one-line summary of what is blocking DoR (if anything).

### Definition of Ready (DoR) — *BA completes before Sprint Planning*
- [ ] Narrative is outcome-focused (problem + value, not a feature description)
- [ ] In Scope has at least one explicit entry
- [ ] Out of Scope / Non-Goals has at least one explicit entry
- [ ] AC covers happy path + at least one alternate path + at least one error scenario
- [ ] All ALT-xx IDs in Section 5 have a matching Gherkin scenario in Section 11
- [ ] All ERR-xx IDs in Section 5 have a matching Gherkin scenario in Section 11
- [ ] Business rules captured with IDs, sources, and examples — or explicitly "none"
- [ ] Security/privacy NFRs captured (not blank, not skipped)
- [ ] Observability NFRs captured (not blank, not skipped)
- [ ] No `⚠️ TBD` items in: narrative, in-scope, happy path AC, security NFRs, observability NFRs
- [ ] Dependencies identified — or explicitly "none"
- [ ] Open questions have owners and target dates — or explicitly "none"
- [ ] Stakeholder confirmation received (or noted as pending with a date)

### Definition of Done (DoD) — *Dev completes before closing*
- [ ] All acceptance criteria pass
- [ ] Automated tests updated (unit + integration as applicable)
- [ ] Observability implemented for all logged events defined in Section 8
- [ ] Security / privacy controls verified against Section 8
- [ ] Feature verified in staging / test environment
- [ ] Documentation updated (user / admin / ops as applicable)

---

## 13) Implementation Constraints

This section is mandatory. It captures the technical boundaries any implementer — human or AI — must respect. Extract content from Sections 7, 8, and 9 — do not repeat information from those sections verbatim; distill only the constraints an implementer must not violate. Never invent technical constraints not present in the story.

### Linked Feature Context

This subsection is mandatory. It mirrors the canonical relationship data from `feature-[N]-overview.md`. If any value here disagrees with the feature overview, the feature overview wins and this story file must be resynced.

- **Feature ID:** *(e.g., `feature-001` — required)*
- **Feature Overview File:** *(basic inline Markdown link from the story folder, e.g., `[Feature Overview](../feature-001-overview.md)`)*
- **Feature Design Reference File:** *(basic inline Markdown link from the story folder, e.g., `[Feature Design Reference](../feature-001-design-reference.md)`)*
- **Feature Feedback Log:** *(basic inline Markdown link from the story folder, e.g., `[Feature Feedback Log](../feature-001-resources/feedback-notes.md)`)*
- **Feature Change Log:** *(basic inline Markdown link from the story folder, e.g., `[Feature Change Log](../feature-001-resources/change-requests.md)`)*
- **Feature Diagrams Log:** *(basic inline Markdown link from the story folder, e.g., `[Feature Diagrams Log](../feature-001-resources/diagrams.md)`)*
- **Related Stories:** *(basic inline Markdown links to related story full-details files, comma-separated if more than one, e.g., `[Story 002 Full Details](../story-002/story-002-full-details.md)`; write `None` if none)*

### Stack & File Constraints
- **Tech stack constraints:** *(e.g., "Must use existing AuthService — do not create a new auth module"; write "None defined" if not applicable)*
- **Files / services in scope:** *(e.g., "Only modify: src/payments/, src/models/Payment.ts"; write "Not specified" if unknown)*
- **Files / services off-limits:** *(e.g., "Do not touch: src/core/auth/, existing database migrations"; write "None" if none)*

### Implementation Guardrails
*(List any behavioral constraints the agent must respect — e.g., "All DB writes must go through the repository pattern", "New endpoints must follow the REST convention in src/api/routes". Write "None defined" if not applicable.)*
-

### Linked Design Prompt
- **Design Prompt ID:** *(e.g., DP-003)*
- **Design Prompt File:** *(basic inline Markdown link to the design prompt file, e.g., `[Story 001 Design Prompt](./story-001-design-prompt.md)`; write `None` if not generated)*

### Linked Spec-Kit Prompts
- **Specify File:** *(basic inline Markdown link to the specify prompt file, e.g., `[Story 001 Specify Prompt](./story-001-spec-specify-prompt.md)`; write `None` if not yet generated)*
- **Plan File:** *(basic inline Markdown link to the plan prompt file, e.g., `[Story 001 Plan Prompt](./story-001-spec-plan.md)`; write `None` if not yet generated)*
