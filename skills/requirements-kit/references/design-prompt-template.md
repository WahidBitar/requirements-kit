# UI/UX Design Prompt Template

This template structures the information needed to generate a high-quality AI design prompt for a single `story-[N]` while reusing shared design context from `feature-[N]-design-reference.md`. Cross-story screens, patterns, and global design rules belong in the feature design reference; the story-level design prompt should consume them rather than redefining them.

**Who fills this:**
- **BA/PO** drafts Sections 1–8 and 11 by extracting from the completed `story-[N]-full-details.md`, the feature overview, and the shared feature design reference.
- **Designer** reviews the BA draft, refines Sections 5–7 and 9–10 with visual expertise, and produces the final assembled prompt in Section 12.

**Before filling this template:**
1. Identify the target feature, the primary story, and any related story files that materially affect the design prompt.
2. Fill every section in order. If a section is not applicable, write the designated N/A phrase.
3. For unknown items, use: `⚠️ TBD — [specific question]` and note in Section 11.
4. Never invent visual specifications, brand guidelines, or interaction patterns not provided by the user or existing design system documentation.
5. Reuse shared decisions from `feature-[N]-design-reference.md` instead of duplicating them unless the target AI tool needs the detail inline.
6. After completing Sections 1–11, assemble the tiered prompts in Section 12 (Screen → Component → Micro-interaction) by combining the filled sections into copy-paste-ready blocks.
7. Review assembled prompts against Section 14 (Common Failure Modes) before sending to any AI tool.
8. Use basic inline Markdown links for local artifact references. Do not use reference-style links.

---

## 1) Prompt Identity

| Field | Value |
| :--- | :--- |
| **Prompt ID** | `DP-[NNN]` *(required — sequential within the project)* |
| **Feature ID / Path** | `feature-[NNN]` *(required — e.g., `feature-001`)* |
| **Primary Story File** | *(required — e.g., `[Story 001 Full Details](./story-001-full-details.md)`)* |
| **Related Story Files** | *(optional — e.g., `[Story 002 Full Details](../story-002/story-002-full-details.md)`; write `None` if none)* |
| **Linked Feature Overview** | *(required — e.g., `[Feature Overview](../feature-001-overview.md)`)* |
| **Linked Feature Design Reference** | *(required — e.g., `[Feature Design Reference](../feature-001-design-reference.md)`)* |
| **Design Title** | *(required — descriptive name, e.g., "Expense Report Submission Flow")* |
| **Target Tool** | *(required — pick one or more: Figma Make / Figma First Draft / Google Stitch / Tool-agnostic / Other: [specify] — see Appendix A for tool-specific constraints)* |
| **Design Scope** | *(required — pick one: Single Screen / Multi-Screen Flow / Component / Full Feature)* |
| **Output File** | *(auto-filled when file output is active — story-local inline link such as `[Story 001 Design Prompt](./story-001-design-prompt.md)`)* |
| **Status** | *(pick one: Draft / Ready for Designer Review / Designer Approved / Prompt Sent)* |

### Story–Prompt Context Map

Each design prompt file is story-local, but it may reference related stories when the UX spans shared screens, upstream/downstream flow steps, or shared states. Use this table to make the relationship explicit. Pull story details from the completed story full-details files and shared context from the feature design reference.

| Story ID | Role | Sections Used from Story | Shared Design Context Used | Notes |
| :--- | :--- | :--- | :--- |
| `story-001` | *(Primary / Related)* | *(e.g., §3 Context, §5 Flow, §7 Data)* | *(e.g., shared form shell, shared success state)* | *(optional)* |

---

## 2) Task — What to Design

This is the "T" in TC-EBC. State the design deliverable in one clear sentence. Be specific about the type of output — not just "design a screen" but what kind of screen, for what purpose.

**Design task:** *(required — one sentence, e.g., "Design a multi-step form for submitting expense reports with receipt upload, category selection, and approval status display.")*

**Output type:** *(required — pick one or more: Wireframe / High-fidelity mockup / Interactive prototype / Component library / Landing page / Dashboard / Form / Multi-screen flow)*

### Pattern Label *(required)*

AI design tools anchor their generation on recognized UI patterns. Leading the prompt with a **specific pattern label** improves output relevance — it tells the AI which structural template to start from. Always include a pattern label in the design task sentence above AND in the assembled prompt.

Some tools (e.g., Google Stitch's Vibe Design) also accept **objective-driven descriptions** — feelings, business goals, or style inspirations — alongside or instead of pattern labels. When the target tool supports vibe/objective-driven prompting (see Appendix A), also capture a brief "vibe statement" below.

If the screen doesn't match a common pattern, pick the closest one and add constraints to differentiate.

**Pattern label:** *(required — pick the closest match and write it exactly as the AI should see it)*

**Vibe / objective statement:** *(optional — e.g., "Calm, focused workspace feel — minimal distractions, clear hierarchy, confidence-inspiring for first-time users"; useful for tools that support vibe-driven design)*

**Common pattern labels that produce strong AI design output:**

| Category | Pattern Labels |
| :--- | :--- |
| **Admin / Settings** | "admin settings page", "admin dashboard", "configuration panel", "user management table" |
| **Data Display** | "data table with filters", "analytics dashboard", "reporting page", "detail view" |
| **Forms & Input** | "multi-step form", "checkout flow", "registration form", "search and filter page" |
| **Content & Marketing** | "landing page", "pricing page", "blog layout", "feature comparison page" |
| **Navigation & Structure** | "sidebar navigation layout", "wizard step", "tabbed interface", "card grid" |
| **Communication** | "notification center", "inbox", "chat interface", "activity feed" |
| **Mobile-specific** | "mobile settings screen", "mobile list view", "bottom sheet", "onboarding carousel" |

If the user describes a screen but doesn't use a pattern label, infer the best match from the table above and propose it. If the screen genuinely doesn't fit any common pattern, note this as a risk — most AI design tools perform poorly on non-standard layouts — and suggest decomposing into standard sub-patterns where possible.

---

## 3) Context — Who and Why

This is the "C" in TC-EBC. Extract from the primary story narrative/context plus any relevant shared context from the feature overview and feature design reference. Include the persona, the problem, and the success metric. This prevents the AI from generating generic designs disconnected from user needs.

**Primary user persona:** *(required — from Story Section 2 "As a"; include key characteristics that affect the design, e.g., "Field sales reps who primarily use mobile devices and submit reports while traveling")*

**Secondary users:** *(if applicable — from Story Section 4; write "None" if none)*

**Problem being solved:** *(required — from Story Section 3 "The Problem"; one sentence)*

**Key success metric:** *(required — from Story Section 3 "Success Metrics"; what measurable outcome should the design support?)*

**Domain context:** *(optional — industry, regulatory, or cultural context that affects design decisions, e.g., "Healthcare — HIPAA-compliant UI, no PHI visible in screenshots")*

---

## 4) Screens & Navigation

Extract from the primary story's Section 5 (Flow & Behavior) plus any shared cross-story flow context from the feature design reference. Map each flow step to a screen or screen state. This gives the AI a structural skeleton before it starts designing individual screens.

### Screen List *(required — one row per screen or distinct screen state)*

| Screen # | Screen Name | Flow Step(s) | Entry Point | Exit Point(s) |
| :--- | :--- | :--- | :--- | :--- |
| S-01 | *(e.g., Expense Form)* | *(e.g., Happy Path steps 1–3)* | *(e.g., Dashboard "New Expense" button)* | *(e.g., → S-02 on submit; → S-01 on validation error)* |

### Navigation Flow *(required — describe the screen-to-screen progression)*
*(Write a brief narrative or numbered flow showing how the user moves between screens. Reference screen IDs above.)*

### Key States per Screen *(optional but recommended)*

Identify distinct visual states for key screens — e.g., empty state, loading, populated, error, success. These map to ALT-xx and ERR-xx from the linked stories. If the linked stories have defined ALT/ERR flows with UI implications, list the corresponding screen state here.

| Screen # | State | Trigger | What the User Sees |
| :--- | :--- | :--- | :--- |
| *(e.g., S-01)* | *(e.g., Validation Error)* | *(e.g., ERR-01 from US-001)* | *(e.g., Inline error messages on invalid fields, submit button disabled)* |

---

## 5) UI Elements & Components

This is the "E" in TC-EBC. Be explicit about what UI elements appear on each screen. Pull input fields from the story full-details Section 7 (Data Contract — Inputs table). Pull action elements from Section 5 (Flow steps). Reuse any shared component decisions already captured in the feature design reference. The more specific you are here, the less the AI will guess or hallucinate components.

### Per-Screen Element List

**Screen S-01: [Name]**
- **Input fields:** *(list with types — e.g., "Date picker: expense_date (required); Dropdown: category (required, values: Travel, Meals, Office, Other); Text input: description (optional, max 500 chars)")*
- **Action elements:** *(e.g., "Primary button: Submit; Secondary button: Save Draft; Icon button: Attach Receipt")*
- **Display elements:** *(e.g., "Receipt thumbnail preview; Running total; Category breakdown chart")*
- **Navigation elements:** *(e.g., "Back arrow; Step indicator (Step 2 of 3); Tab bar")*

Repeat the per-screen block for each screen listed in Section 4. If the story's Data Contract (Section 7 Inputs table) has fields not yet assigned to a screen, flag them: `⚠️ TBD — field [field_name] from Story [ID] not yet assigned to a screen`.

### Design System Components *(if applicable)*

If the team uses a design system, reference specific component names here. If unknown, write `⚠️ TBD — confirm design system and component library with design lead`. Do not invent component names.

- **Design system:** *(e.g., Material Design 3 / Custom: [name] / None — use tool built-in)*
- **Specific components to use:** *(e.g., "Use MD3 filled text fields, FAB for primary action, bottom navigation bar")*
- **Components to avoid:** *(e.g., "No hamburger menus — use bottom tab navigation per mobile guidelines")*

---

## 6) Behavior & Interactions

This is the "B" in TC-EBC. Describe what happens when the user interacts with elements. Extract from Story Section 5 (Flow & Behavior) and Section 11 (Acceptance Criteria — the When/Then steps). Focus on behaviors that have visual implications — transitions, feedback, state changes, loading indicators.

### Interaction Specifications

| Element | User Action | Visual Response | Notes |
| :--- | :--- | :--- | :--- |
| *(e.g., Submit button)* | *(e.g., Tap)* | *(e.g., Button shows loading spinner; on success, navigate to S-02 confirmation; on error, show inline validation messages)* | *(e.g., Maps to Happy Path step 5 and ERR-01)* |

### Transition & Animation Notes *(optional)*
*(e.g., "Screen transitions should slide left-to-right for forward navigation. Use skeleton loading states for data fetches over 300ms.")*

### State Transition Model *(required for form-heavy or multi-step screens)*

A flat list of states (Section 4 "Key States per Screen") captures what states exist, but misses the transitions between them — which is where the most UI bugs originate. For any screen involving forms, multi-step flows, or save/submit actions, define a state transition model that shows how the screen moves from one state to another and what triggers each transition.

Extract states from the linked Story Section 5 (Flow — happy path steps, ALT-xx, ERR-xx) and Section 11 (Acceptance Criteria — Given/When/Then triggers). Every ALT-xx and ERR-xx with visual implications should appear as a state or transition.

If the screen is a simple read-only display with no user input or state changes, write: `"No state model needed — read-only display."` and remove the table.

| From State | Trigger | To State | Visual Change |
| :--- | :--- | :--- | :--- |
| *(e.g., Initial / Loading)* | *(e.g., Data loaded successfully)* | *(e.g., Viewing)* | *(e.g., Skeleton placeholders replaced with populated fields)* |
| *(e.g., Viewing)* | *(e.g., User modifies any field)* | *(e.g., Dirty)* | *(e.g., Save button becomes enabled; "Unsaved changes" indicator appears)* |
| *(e.g., Dirty)* | *(e.g., User clicks Save)* | *(e.g., Validating)* | *(e.g., Client-side validation runs on all fields)* |
| *(e.g., Validating)* | *(e.g., Validation fails)* | *(e.g., Dirty + Errors)* | *(e.g., Inline error messages appear on invalid fields; Save remains enabled)* |
| *(e.g., Validating)* | *(e.g., All inputs valid)* | *(e.g., Confirming)* | *(e.g., Confirmation modal appears with change summary)* |
| *(e.g., Confirming)* | *(e.g., User confirms)* | *(e.g., Saving)* | *(e.g., Modal closes; Save button shows loading spinner; form inputs disabled)* |
| *(e.g., Confirming)* | *(e.g., User cancels)* | *(e.g., Dirty)* | *(e.g., Modal closes; form returns to editable state with changes preserved)* |
| *(e.g., Saving)* | *(e.g., Save succeeds)* | *(e.g., Success)* | *(e.g., Success toast appears; form resets to Viewing state with new values)* |
| *(e.g., Saving)* | *(e.g., Save fails — ERR-xx)* | *(e.g., Error)* | *(e.g., Error banner appears; form returns to Dirty state; Save re-enabled)* |

The state model directly feeds into the tiered prompts in Section 12. Each unique "Visual Change" entry should be represented in either the Screen prompt (if it's a primary state) or a Micro-interaction prompt (if it's a transitional state like saving/loading). Flag any state that has no defined "Visual Change" as `⚠️ TBD — visual treatment not defined for this state`.

---

## 7) Visual & Style Constraints

This is the "C" (Constraints) in TC-EBC. Use **concrete values** — hex codes, pixel values, font names — not adjectives like "modern" or "clean". If brand guidelines exist, reference them. If no visual specifications have been provided, write `⚠️ TBD — confirm with design lead` for each unknown item rather than inventing a style.

### Color Palette
- **Primary:** *(e.g., #1A73E8)*
- **Secondary:** *(e.g., #E37400)*
- **Background:** *(e.g., #FFFFFF)*
- **Surface:** *(e.g., #F5F5F5)*
- **Error:** *(e.g., #D32F2F)*
- **Text primary:** *(e.g., #212121)*
- **Text secondary:** *(e.g., #757575)*

### Typography
- **Font family:** *(e.g., Inter / Roboto / System default)*
- **Heading sizes:** *(e.g., H1: 28px/700, H2: 22px/600, H3: 18px/600)*
- **Body text:** *(e.g., 14px/400, line-height 1.5)*
- **Caption / helper text:** *(e.g., 12px/400)*

### Spacing & Layout
- **Grid system:** *(e.g., 8px base grid, 12-column layout)*
- **Content width:** *(e.g., max 1200px centered on desktop)*
- **Spacing scale:** *(e.g., 4 / 8 / 12 / 16 / 24 / 32 / 48 px)*
- **Border radius:** *(e.g., 8px for cards, 4px for inputs)*

### Visual References *(optional but high-impact)*
- **Style inspiration:** *(e.g., "Minimal SaaS dashboard similar to Linear or Notion — generous whitespace, monochrome with one accent color")*
- **Anti-references:** *(e.g., "Not: dense enterprise UI like SAP; Not: playful/illustrated like Duolingo")*

Different AI design tools handle custom fonts and colors differently. Check the selected tool's profile in Appendix A for known limitations (e.g., some tools ignore custom fonts and require manual application after generation; others may import linked library tokens). When specifications cannot be rendered by the target tool, note them as post-generation manual adjustments.

---

## 8) Data & Content

Realistic data produces dramatically better design output than lorem ipsum. Extract field names and sample values from Story Section 7 (Data Contract). Provide 2–3 rows of realistic sample data for any tables or lists.

### Sample Data for Key Screens

**Screen S-01: [Name]**
```
[Provide realistic field values as the AI should render them, e.g.:]
expense_date: "2026-03-15"
category: "Travel"
description: "Client meeting — taxi from airport"
amount: "$47.50"
receipt: [attached_image.jpg]
status: "Draft"
```

Repeat for each screen. If the story references entities with relationships (e.g., a list of expense items within a report), show the full list structure with 2–3 sample rows. Do not use "Lorem ipsum" or "John Doe" — use plausible, contextual data.

### Content Requirements
- **Placeholder text policy:** *(e.g., "Use realistic English placeholder text, not lorem ipsum")*
- **Microcopy notes:** *(e.g., "Error messages should be specific and actionable: 'Enter a date within the last 90 days' not 'Invalid date'")*
- **Localization notes:** *(e.g., "Design must accommodate RTL text expansion of ~30% for Arabic" or "English only — no localization required")*

---

## 9) Accessibility & Responsiveness

Extract from Story Section 8 (NFRs — Usability/Accessibility and Localization). If the story says "Not applicable — no UI", this template should not have been created for that story. If accessibility requirements were not discussed, mark as `⚠️ TBD` — do not skip.

### Accessibility
- **WCAG target level:** *(e.g., WCAG 2.1 AA / AAA / Not specified — `⚠️ TBD`)*
- **Minimum contrast ratio:** *(e.g., 4.5:1 for normal text, 3:1 for large text)*
- **Focus indicators:** *(e.g., "Visible focus ring on all interactive elements")*
- **Screen reader notes:** *(e.g., "All form fields must have visible labels, not placeholder-only")*

### Responsive Behavior
- **Target devices:** *(required — e.g., "Mobile-first (375px), Tablet (768px), Desktop (1440px)")*
- **Breakpoint behavior:** *(e.g., "3-column grid on desktop collapses to single column on mobile; sidebar becomes bottom sheet on mobile")*
- **Device-specific notes:** *(e.g., "Touch targets minimum 44×44px on mobile")*

---

## 10) Attachments & References

AI design tools vary in their attachment and context capabilities — see Appendix A for limits per tool. Structured design files generally produce better results than screenshots. Some tools (e.g., Google Stitch) accept images, text, and code directly on an infinite canvas as context. List what should be attached and in what format.

| Attachment | Format | Purpose |
| :--- | :--- | :--- |
| *(e.g., Current expense form screenshot)* | *(e.g., Figma frame / PNG / PDF / code snippet)* | *(e.g., Reference for current layout — redesign, don't replicate)* |
| *(e.g., Design system library)* | *(e.g., Linked Figma library / DESIGN.md / style guide)* | *(e.g., Color tokens and component styles)* |

### Reference Usage Instructions
*(Tell the AI how to use the references, e.g., "Match the visual style of Attachment 1 but restructure the layout for mobile. Use Attachment 2 as the component source — do not create custom components.")*

---

## 11) Design Non-Goals

Required — at least one entry. Extract from Story Section 3 (Out of Scope / Non-Goals) and add any design-specific exclusions. Explicitly stating what NOT to design prevents the AI from over-generating and saves iteration time.

### What This Prompt Does NOT Cover
- *(e.g., "Admin/manager approval view — separate design prompt DP-002")*
- *(e.g., "Email notification templates — text-only, no UI design needed")*
- *(e.g., "Reporting dashboard — deferred to Phase 2")*

### Visual Anti-Patterns to Avoid
- *(e.g., "No carousels — use scrollable card lists instead")*
- *(e.g., "No modal dialogs for critical actions — use dedicated pages")*
- *(e.g., "No auto-playing animations")*

### Open Questions

Every `⚠️ TBD` item placed anywhere in this template must appear here. Do not write "No open questions" if any TBD items exist above.

| # | Question | Suggested Owner | Target Date |
| :--- | :--- | :--- | :--- |
| 1 | *(question)* | *(role or person)* | *(date or "TBD")* |

---

## 12) Assembled Prompts — Tiered Copy-Paste Output

**Why tiered prompts:** AI design tools generally produce better results with **modular, scoped prompts** than with one monolithic mega-prompt. Smaller, focused prompts reduce failures and retries across all tools. The tiered approach also maps naturally to an iterative refinement workflow: generate the screen structure first, then refine specific components, then polish interaction feedback.

**Assembly rules (apply to all tiers):**
1. Use the **TC-EBC structure** within each prompt: lead with Task, then Context, Elements, Behavior, Constraints.
2. **Omit template metadata** — the AI tool does not need to see "Section 5" labels. Write flowing, instruction-style prose.
3. Use **concrete values** throughout — hex codes, pixel sizes, field names. Remove all adjectives without backing data (no "clean", "modern", "intuitive" unless defined by a reference).
4. **Lead each Screen prompt with the pattern label** from Section 2. For tools that support vibe/objective-driven prompting, include the vibe statement as well.
5. Do not include `⚠️ TBD` items in assembled prompts — only include resolved specifications. Flag any TBD items that block prompt assembly in the Open Questions table (Section 11).
6. Check the target tool's **prompt length limits** in Appendix A. Tools with strict character limits require aggressive summarization — prioritize Task + Elements + primary Constraint.
7. Tools with generous prompt limits can use full detail — see Appendix A for per-tool guidance.
8. For **tool-agnostic** prompts, produce both a short version (≤500 chars) and a full version for each tier to maximize compatibility.
9. Reuse the linked feature design reference as the shared source of truth for cross-story screens, components, and visual rules. Inline only the subset needed for the story prompt to work.
10. Append attachment/context instructions at the end of the Screen prompt if Section 10 has entries.

---

### Tier 1 — Screen Prompt *(one per screen or closely related screen group)*

This is the primary generation prompt. It establishes the overall layout, information architecture, and core components. Combine: Section 2 (Task + Pattern Label + Vibe Statement), Section 3 (Context), Section 4 (Screens & Navigation), Section 5 (UI Elements — component list only), Section 7 (Visual Constraints — key values), Section 8 (Data — sample values), Section 9 (Accessibility + Responsive — headline requirements). Include the primary states from Section 6 (State Model) — at minimum: default/viewing state, validation error state, and success state.

**Target length:** See Appendix A for per-tool limits. Default: 80–200 words (full version); ≤500 characters (short version).

**Screen: S-01 — [Name]**

*Full version (tools with generous prompt limits — e.g., Figma Make, Google Stitch):*
```
[Assembled screen prompt goes here]
```

*Short version (tools with strict prompt limits — ≤500 characters):*
```
[Condensed version — Pattern label + key components + primary constraint only]
```

Repeat the Tier 1 block for each screen listed in Section 4. If multiple screens share the same layout pattern (e.g., three similar form pages in a wizard), you may combine them into one prompt with per-step variations noted.

---

### Tier 2 — Component Prompts *(one per high-risk or complex component)*

These refine specific UI areas after the screen is generated. Use the target tool's refinement/iteration feature (e.g., Figma's "Make changes", Stitch's canvas iteration) with a **selected area** — scope the prompt to just the component being refined. Write one prompt per component that needs more detail than the screen prompt provided. Prioritize components with: complex validation rules, multiple states, custom interaction patterns, or components where the AI's default rendering is likely to be generic.

Pull from: Section 5 (per-screen element details), Section 6 (Interaction Specifications + State Model rows for this component), Section 8 (sample data for this component).

**Target length:** 20–80 words per prompt. Keep focused — one component, one concern.

| # | Component / Area | Prompt | Apply To |
| :--- | :--- | :--- | :--- |
| C-01 | *(e.g., Time range picker)* | *(e.g., "Refine the selected time range field: two 24-hour time pickers (Start, End) with helper text. Show inline error when end ≤ start, highlighting both fields. Include focus-visible states and keyboard controls.")* | *(e.g., S-01, attendance period section)* |
| C-02 | *(e.g., Confirmation modal)* | *(e.g., "Show confirmation modal with change summary table: Setting | Before | After. Primary action 'Confirm changes', secondary 'Cancel'. Focus trap on open, return focus to trigger on close.")* | *(e.g., S-01, triggered by Save)* |

Not every component needs a Tier 2 prompt. Standard buttons, basic text inputs, and simple labels typically render well from the screen prompt alone. Focus Tier 2 on components where the story's business rules (BR-xx), validation rules, or alternate flows (ALT-xx) impose specific behavioral requirements that a generic rendering would miss.

---

### Tier 3 — Micro-Interaction Prompts *(one per feedback loop or state transition)*

These address the transitional states, feedback mechanisms, and edge cases from the State Model (Section 6). They are applied after Tiers 1 and 2 to polish the interaction feel. Each prompt should target one specific trigger–response pair. Use the target tool's refinement feature on a selected area.

Pull from: Section 6 (State Transition Model — the "Trigger → Visual Change" pairs), Section 8 (Content Requirements — microcopy for toasts, errors, confirmations).

**Target length:** 15–40 words per prompt. Absolute minimum scope — one trigger, one response.

| # | Trigger | Prompt | Apply To |
| :--- | :--- | :--- | :--- |
| M-01 | *(e.g., Save succeeds)* | *(e.g., "After confirm, show saving spinner on button, then success toast: 'Settings updated successfully'. Toast auto-dismisses after 5s. Return focus to Save button.")* | *(e.g., S-01, save flow)* |
| M-02 | *(e.g., Validation fails)* | *(e.g., "When numeric value is 0 or negative, show inline error beneath field, highlight field border red, keep Save disabled until fixed.")* | *(e.g., S-01, numeric inputs)* |
| M-03 | *(e.g., Reset to defaults)* | *(e.g., "On 'Reset to defaults' click, show confirmation modal explaining what resets. After reset, show info toast 'Defaults restored'.")* | *(e.g., S-01, reset flow)* |

Every state transition in the Section 6 State Model that has a defined "Visual Change" should be covered by either a Tier 1 prompt (if it's a primary state) or a Tier 3 prompt (if it's a transitional or feedback state). Cross-check: count State Model rows with visual changes → count Tier 1 states + Tier 3 prompts. Flag any gaps.

---

## 13) Prompt Quality Checklist

Evaluate each item below against the content actually written in this template. Check `[x]` only if genuinely satisfied. If an item fails, it must appear as an open question in Section 11.

### Template Completeness
- [ ] Task is stated in one clear sentence (Section 2)
- [ ] Pattern label is specified and matches a recognized UI pattern (Section 2)
- [ ] Primary user persona is specific, not generic (Section 3)
- [ ] All screens in the flow are listed with entry/exit points (Section 4)
- [ ] Every input field from linked User Stories is assigned to a screen (Section 5)
- [ ] Interactions with visual implications are specified (Section 6)
- [ ] State transition model is complete for form/input screens — every ALT-xx and ERR-xx with visual impact is represented (Section 6)
- [ ] Visual specs use concrete values, not adjectives (Section 7) — or are explicitly `⚠️ TBD`
- [ ] Realistic sample data is provided, not lorem ipsum (Section 8)
- [ ] Accessibility and responsive requirements are stated (Section 9) — or are explicitly `⚠️ TBD`
- [ ] At least one design non-goal is listed (Section 11)
- [ ] Story-to-prompt mapping is complete — no orphaned stories (Section 1)

### Assembled Prompt Quality
- [ ] Tier 1 (Screen) prompt leads with the pattern label (Section 12)
- [ ] Tier 2 (Component) prompts exist for every component with complex validation or multi-state behavior (Section 12)
- [ ] Tier 3 (Micro-interaction) prompts cover every state transition with a defined visual change (Section 12)
- [ ] Every State Model row with a "Visual Change" is covered by either a Tier 1 or Tier 3 prompt (Section 12 ↔ Section 6)
- [ ] No unresolved `⚠️ TBD` items appear in any assembled prompt (Section 12)
- [ ] All prompts are within the target tool's limits per Appendix A (Section 12)
- [ ] Common failure modes from Section 14 have been reviewed and mitigated where applicable

---

## 14) Common Failure Modes & Mitigations

Review this section before assembling prompts in Section 12. When generating or reviewing design prompts, flag any that are vulnerable to these failure modes and suggest the corresponding mitigation.

### AI Model / UX Failures

| Failure Mode | What Happens | Signal to Watch For | Mitigation |
| :--- | :--- | :--- | :--- |
| **Generic output misses requirements** | AI generates a visually acceptable screen that omits story-specific validations, states, or components | Confirmation modal missing; no error states shown; fields from data contract absent | Include explicit component list + required states in Tier 1 prompt; use Tier 2 prompts for validation-heavy components; cross-check against Section 5 elements |
| **Wrong pattern selection** | AI interprets the screen as a different type (e.g., generates a marketing page instead of an admin settings form) | Layout doesn't match the intended screen type; navigation structure is wrong | Lead Tier 1 prompt with the **pattern label** from Section 2; be explicit about layout structure |
| **Missing edge-case states** | AI renders the happy-path view only — no dirty state, no save-failure UI, no empty state, no loading skeleton | Only one visual state generated; no error messages visible; no loading indicators | Include a "States:" line in every Tier 1 prompt listing required states; use Tier 3 micro-interaction prompts for each state transition from the State Model |
| **Overwriting previous fixes** | Subsequent prompts undo earlier corrections | Color or layout changes revert; components disappear after a follow-up prompt | Scope follow-up prompts to **selected areas only**; be explicit about what NOT to change; if persistent, start fresh with a better Tier 1 prompt |

### Tooling / Runtime Failures

| Failure Mode | What Happens | Mitigation |
| :--- | :--- | :--- |
| **Prompt too long or complex** | AI returns an error, times out, or produces degraded output | Break into smaller prompts (Tier 1 → Tier 2 → Tier 3 sequence); reduce selection scope; check Appendix A for tool-specific prompt length limits |
| **Rate limit or network error** | AI refuses to generate or returns an error message | Wait and retry; if persistent, shorten the prompt and reduce the selection size |
| **Prompt blocked by content filter** | AI refuses the prompt as potentially policy-violating | Rewrite to use neutral, product-focused language; remove any medical, financial, or sensitive terminology from the prompt itself (describe functionally instead) |

When generating design prompts in any mode, scan the assembled prompts against this table before outputting them. If a prompt is vulnerable to a listed failure mode, add the mitigation proactively.

---

## Appendix A: Tool Profiles

When assembling prompts in Section 12, reference the profile for the tool selected in Section 1 (Target Tool). If the tool is not listed, use the "Custom / Other" profile and fill in the constraints based on the tool's documentation or the user's experience.

### How to Use Tool Profiles

1. The BA/Designer selects a **Target Tool** in Section 1.
2. When assembling prompts in Section 12, apply the constraints from that tool's profile below.
3. If multiple tools are targeted, assemble prompts for the most constrained tool first, then expand for more capable tools.

---

### Profile: Figma Make

| Constraint | Value |
| :--- | :--- |
| **Prompt length** | Generous — 80–200 words per tier recommended; handles detailed prompts well |
| **Input types** | Text prompt + up to 10 file attachments (Figma frames, images, PDFs) |
| **Screen generation** | One screen per prompt recommended for best results |
| **Iteration model** | "Make changes" — select an area, then prompt for refinement |
| **Design system support** | Linked Figma library colors may be imported; custom fonts require Google Fonts availability |
| **Custom fonts/colors** | Library colors imported; custom fonts may not render — apply manually after generation |
| **Export format** | Figma design file (native) |
| **Vibe/objective prompting** | Not natively supported — use pattern labels and explicit specifications |
| **Known strengths** | Strong with recognized UI pattern labels; good component fidelity from detailed prompts |
| **Known limitations** | Overwrites previous fixes during iteration; poor with non-standard layouts |
| **Best practice** | Lead with pattern label; use modular Tier 1→2→3 sequence; scope follow-up prompts to selected areas only |

---

### Profile: Figma First Draft

| Constraint | Value |
| :--- | :--- |
| **Prompt length** | Strict — ≤500 characters per prompt |
| **Input types** | Text prompt only (no file attachments) |
| **Screen generation** | One screen per prompt |
| **Iteration model** | Regenerate or switch to Figma Make for refinement |
| **Design system support** | Limited — ignores custom fonts and colors in the prompt |
| **Custom fonts/colors** | Ignored — must be applied manually after generation |
| **Export format** | Figma design file (native) |
| **Vibe/objective prompting** | Not natively supported |
| **Known strengths** | Fast first-pass generation; good for quick exploration of layout options |
| **Known limitations** | Cannot handle detailed prompts; no attachment support; ignores visual specs |
| **Best practice** | Prioritize Task + Elements + primary Constraint within 500 chars; use as starting point, then switch to Make for refinement |

---

### Profile: Google Stitch

| Constraint | Value |
| :--- | :--- |
| **Prompt length** | Generous — natural language descriptions; supports detailed prompts |
| **Input types** | Text, images, code snippets, screenshots, and competitor UI references — all placed directly on an infinite canvas as context |
| **Screen generation** | Up to 5 screens at once |
| **Iteration model** | Conversational iteration on canvas; Voice Canvas for spoken refinement; Design Agent reasons across full project context |
| **Design system support** | DESIGN.md file for maintaining consistent design language across projects |
| **Custom fonts/colors** | Check current Stitch documentation for latest support |
| **Export format** | HTML + CSS code; copy or export for development workflows |
| **Vibe/objective prompting** | **Natively supported** — Vibe Design accepts feelings, business goals, and style inspirations as primary input; generates multiple design directions to explore |
| **Known strengths** | Vibe Design for exploration; multi-screen generation; direct code export; MCP integration with coding assistants |
| **Known limitations** | Newer tool — design system/token integration less mature; generation limits (350 Standard / 50 Experimental per month) |
| **Prompt style** | Supports both **component-specific** prompts (traditional) and **vibe/objective-driven** prompts. Use vibe approach for early exploration, component-specific for precise refinement |
| **Best practice** | Start with Vibe Design for broad exploration → refine with component-specific prompts → export code; use DESIGN.md for cross-project consistency; leverage canvas for multi-modal context |

---

### Profile: Tool-Agnostic / Custom

| Constraint | Value |
| :--- | :--- |
| **Prompt length** | Produce both: full version (80–200 words) and short version (≤500 characters) |
| **Input types** | Text prompt at minimum; note any attachments for tools that support them |
| **Screen generation** | One screen per prompt for maximum compatibility |
| **Iteration model** | Tier 1→2→3 sequence; scope refinement prompts to specific areas |
| **Design system support** | Reference design system components by name; verify support with target tool |
| **Custom fonts/colors** | Include in prompt; note that manual application may be required post-generation |
| **Export format** | Varies by tool |
| **Vibe/objective prompting** | Include vibe statement from Section 2 if filled; tools that don't support it will ignore it harmlessly |
| **Best practice** | Write prompts that work with any tool; avoid tool-specific features in the prompt text; adapt at generation time |
