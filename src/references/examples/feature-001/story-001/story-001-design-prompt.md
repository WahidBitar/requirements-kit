# Story Design Prompt

## 1) Prompt Identity

- **Prompt ID:** `DP-001`
- **Feature ID / Path:** `feature-001`
- **Primary Story File:** `./story-001-full-details.md`
- **Related Story Files:** `../story-002/story-002-full-details.md`
- **Linked Feature Overview:** `../feature-001-overview.md`
- **Linked Feature Design Reference:** `../feature-001-design-reference.md`
- **Target Tool:** Tool-agnostic
- **Design Scope:** Multi-Screen Flow
- **Output File:** `./story-001-design-prompt.md`

## 2) Assembled Prompt

Design a resident portal maintenance-request flow that lets an authenticated resident report an issue for their unit. Reuse the shared request form shell and confirmation patterns from `../feature-001-design-reference.md`. Show a searchable category selector, issue description field, preferred contact method, optional access notes, inline validation, draft-save support, and a confirmation state with request ID. Keep the layout mobile-first, labels always visible, and validation accessible. Include the success state, draft-save state, missing-required-fields state, and notification-fallback confirmation state.
