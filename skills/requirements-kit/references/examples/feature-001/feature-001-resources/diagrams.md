# Diagrams

## [DG-001] Resident Maintenance Intake Flow

- **Feature:** `feature-001`
- **Applies To:** `feature-level`
- **Purpose:** Show the shared request creation and follow-up photo flow.
- **Source:** BA draft

### Related Links
- [Feature Overview](../feature-001-overview.md)
- [Feature Design Reference](../feature-001-design-reference.md)
- [Story 001 Full Details](../story-001/story-001-full-details.md)
- [Story 002 Full Details](../story-002/story-002-full-details.md)

### Diagram
```mermaid
flowchart TD
  A[Resident clicks Report an issue] --> B[Resident completes request form]
  B --> C[System creates request]
  C --> D[Resident sees confirmation/details view]
  D --> E[Resident optionally adds photos]
  E --> F[System links photos to request]
```

### Notes
- Photo upload is intentionally modeled as a follow-up capability built on top of request creation.
