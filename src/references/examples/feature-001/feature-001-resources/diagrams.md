# Diagrams

## [DG-001] Resident Maintenance Intake Flow

- **Feature:** `feature-001`
- **Applies To:** `feature-level`
- **Purpose:** Show the shared request creation and follow-up photo flow.
- **Source:** BA draft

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
