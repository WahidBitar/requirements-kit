# Feature Resource Logs

Use this guide when creating or updating the appendable logs under `feature-[N]-resources/`.

Use basic inline Markdown links for local artifact references, for example `[Feature Overview](../feature-001-overview.md)`. Do not use reference-style links.

## Purpose

These files are shared feature-level logs, not one-shot deliverables:

- `feedback-notes.md` captures stakeholder feedback, workshop notes, and non-blocking observations.
- `change-requests.md` captures critique findings, rewrite requests, scope changes, and blocker-level follow-ups.
- `diagrams.md` captures Mermaid diagrams, external diagram links, and notes about what each diagram represents.

When file output is active, create these files once and append new entries over time.

---

## 1) `feedback-notes.md`

Recommended structure:

```markdown
# Feedback Notes

## [YYYY-MM-DD] [Source or Session]

- **Feature:** `feature-001`
- **Story:** `story-001` or `None`
- **Source:** *(stakeholder, workshop, call, async comment, etc.)*
- **Summary:** *(1-2 lines)*

### Related Links
- [Feature Overview](../feature-001-overview.md)
- [Feature Design Reference](../feature-001-design-reference.md)
- [Related Story Full Details](../story-001/story-001-full-details.md) or `None`

### Notes
- 

### Suggested Follow-Up
- 
```

Use this file for:

- workshop outcomes
- stakeholder comments
- UX feedback
- notes that may influence requirements later but are not yet formal change requests

---

## 2) `change-requests.md`

This is the default file-output target for story critique and rewrite requests.

Recommended structure:

```markdown
# Change Requests

## [CR-001] [YYYY-MM-DD] [Story or Feature Title]

- **Feature:** `feature-001`
- **Story:** `story-001` or `None`
- **Reviewed Artifact:** [Story 001 Full Details](../story-001/story-001-full-details.md)
- **Status:** `Open` / `Accepted` / `Deferred` / `Closed`
- **Severity:** `minor` / `major` / `blocker`

### Related Links
- [Feature Overview](../feature-001-overview.md)
- [Feature Design Reference](../feature-001-design-reference.md)

### Request Summary
- 

### Required Changes
- 

### Evidence / Context
- 

### Owner / Due Date
- **Owner:** 
- **Due Date:** 
```

Use this file for:

- critique findings from story review
- scope-change requests
- rewrite requests
- defects in the requirements package that must be corrected

---

## 3) `diagrams.md`

Recommended structure:

```markdown
# Diagrams

## [DG-001] [Diagram Title]

- **Feature:** `feature-001`
- **Applies To:** `story-001`, `story-002`, or `feature-level`
- **Purpose:** *(what this diagram explains)*
- **Source:** *(workshop, stakeholder, BA draft, etc.)*

### Related Links
- [Feature Overview](../feature-001-overview.md)
- [Feature Design Reference](../feature-001-design-reference.md)
- [Related Story Full Details](../story-001/story-001-full-details.md) or `None`

### Diagram
```mermaid
flowchart TD
  A[Start] --> B[Next]
```

### Notes
- 
```

Use this file for:

- Mermaid flow diagrams
- sequence diagrams
- architecture or integration sketches
- links to external diagram assets with explanation
