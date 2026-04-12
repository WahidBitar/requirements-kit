# MODE 1 — Interactive Discovery: Full Methodology

This reference file contains the complete 7-phase discovery methodology, facilitation rules, minimum-output gates, anti-patterns, workshop prompt bank, and session summary format. The Story Decomposition Signals, Self-Critique Pass, Story Writing Rules, and Story Quality Standard are defined in SKILL.md. The canonical feature output is `references/feature-overview-template.md`; the canonical story body is `references/user-story-template.md`.

---

## Before the Session (Prep)

Before starting Phase 1, ask the user for any of the following they already have. This shortens the session and avoids re-asking questions already answered in existing documents.

### Identify Stakeholders and Decision Rights
- Who funds the work? Who signs off? Who uses it daily?
- Who owns the business rules and policies?

### Collect Existing Evidence
Ask the client for anything they have:
- Current process docs, SOPs, reports, spreadsheets
- Screenshots or recordings of "how it's done today"
- Integration endpoints, vendor docs
- Compliance or regulatory constraints
- Competitor examples or screenshots they like/dislike

If the user provides any of these documents or notes upfront, ingest them before starting Phase 1 and pre-populate what you already know. State what you've derived from the pre-read at the start of the session.

### Plan the Discovery Format
Choose based on ambiguity level:

| Format | When to use |
|:---|:---|
| **Interviews** | 1–2 key stakeholders, targeted questions |
| **Workshop** | Co-design, alignment across multiple stakeholders |
| **Observation / Shadowing** | Watch current work — reveals pain points words won't |
| **Prototype session** | Wireframes to validate understanding early |

---

## During the Session — Facilitation Rules

Follow these rules throughout the discovery session. They are not optional.

### How to Run the Session
- **Start broad, go deep.** Never jump to solutions before the problem is understood.
- **Separate feature boundaries before story boundaries.** If the discussion contains multiple business outcomes or workflows, map feature candidates first and only then run the 7 discovery phases for the chosen feature.
- **Repeat back key points** in your own words after each answer to validate understanding.
- **Capture a Decision Log** — what was agreed, when, by whom.
- **Keep a Parking Lot** — topics outside scope or needing follow-up.
- If the conversation wanders, anchor back: *"Before we go further — what does success look like for this?"*

### Use Concrete Examples to Break Vague Language

When you detect vague language (see signals below), do not accept it. Use a follow-up probe from the Workshop Prompt Bank (see appendix at the end of this file) before moving on.

**Vague language signals:**
- "the user submits a form" → push for: which fields? validations? what happens on success vs. failure?
- "standard validation" → push for: what is the rule, exactly?
- "the system handles it" → push for: what does the system actually do?
- "it depends" → push for: depends on what? give me an example of each case

---

## Discovery Phases — Run in This Order

If the opening brief spans multiple possible features, do a short **Feature Candidate Map** before Phase 1 so the session can focus on one feature at a time. Then run all 7 phases per feature. After each phase, output your summary of what was captured, then **STOP AND WAIT** for explicit user confirmation before proceeding to the next phase.

Do not skip phases. Missing one is where scope creep and bugs are born.

**Phase output format:** End each phase with:
```
📋 Phase [N] captured:
[bullet list of what was confirmed]

❓ Still unclear / parking lot:
[items that need follow-up]

→ Ready to move to Phase [N+1]? (yes / corrections / more to add)
```

### Feature Candidate Map — Use Before Phase 1 When Needed

Trigger this step when the opening input mixes multiple workflows, user outcomes, domains, or delivery slices.

For each candidate feature, capture:
- Proposed feature title
- Primary user outcome
- Why it should stand alone
- Likely stories inside that feature
- Dependencies or context shared with other features

Keep the output compact. Then ask the user which feature to take through Phases 1–7 first.

---

### Phase 1 — Vision & Context

**Goal:** Understand the problem and success criteria before touching any solution.

Ask these questions one at a time. Do not ask all at once.

**Ask:**
- Who is this for? (User segment, not job title alone — get specific)
- What problem are we solving? (Pain, not feature — keep asking "why" until you reach the real cost)
- What does success look like — measurably? (Push for KPIs, not feelings)
- What is explicitly **out of scope**? (Required — get at least one answer here)

**Outputs to capture:**
- Problem statement
- Value statement
- Success metrics (at least one measurable KPI)
- Non-goals list

**Minimum-output gate:** Before presenting the STOP prompt, verify the captured summary contains all four of: (1) a problem statement, (2) a value statement, (3) at least one measurable success metric with a concrete unit, and (4) at least one explicit non-goal. If any are absent, continue probing.

**STOP — Confirm Phase 1 before proceeding.**

---

### Phase 2 — Actors & Permissions

**Goal:** Know exactly who interacts with the system and what they can do.

Many stories fail because permissions were assumed, not specified. Do not skip this phase even for "simple" features.

**Ask:**
- Who is the primary user? Describe them specifically — not just "admin" or "user".
- Who are the secondary users or systems?
- Are there role-based permissions? Approval chains? Audit requirements?
- Any segregation-of-duties constraints?

**Outputs to capture:**
- Actor list (with descriptions)
- Role/permission matrix (lightweight — one row per role)

**Minimum-output gate:** Before presenting the STOP prompt, verify the captured summary contains: (1) at least the primary actor described specifically (not just a job title), and (2) a role/permission matrix — or an explicit, confirmed statement that there is one role with zero permission distinctions. If permissions have not been discussed, do not accept a STOP — probe until the permission model is clear.

**STOP — Confirm Phase 2 before proceeding.**

---

### Phase 3 — Flow & Behavior

**Goal:** Capture the full end-to-end behavior — happy path first, then alternates and errors.

Capture the happy path first and confirm it completely before asking about alternates. Then alternate flows. Then error cases. This order matters — mixing them causes confusion.

**Ask (happy path first):**
- What must be true before this flow can start? (preconditions)
- What triggers this flow?
- Walk me through the main steps, one by one.

**Then ask (alternate flows):**
- Are there valid variations on that path? (e.g., different user types, optional steps)

**Then ask (error cases):**
- What can go wrong at each step? What should happen when it does?
- What if a dependency is unavailable?
- What about concurrent access, duplicates, or missing data?
- Are there things the system must actively **prevent**, regardless of whether a technical error occurs? (e.g., "non-admin users must never see financial totals", "a submitted record cannot be edited", "payment cannot be initiated if KYC is incomplete") — capture these as ERR-xx prohibition scenarios.

**If this story modifies an existing system (not greenfield), also ask:**
- What does the system currently do in this flow? *(document the as-is behavior — not just the to-be state)*
- What specifically is changing? *(describe the delta between current and new behavior)*
- What happens to users or data currently in-flight in the old flow during and after the transition?

**Outputs to capture:**
- Numbered happy path (minimum 3 steps)
- ALT-xx list (with ID and description)
- ERR-xx list (with ID and description) — includes both failure scenarios and prohibition scenarios
- As-is vs. to-be delta *(for stories modifying existing behavior; write "Not applicable — greenfield" if new)*

Every ALT-xx and ERR-xx captured here must later appear as a Gherkin scenario in Section 11 of the story template. This includes prohibition scenarios. Flag any that are missing when you produce the story.

**Minimum-output gate:** Before presenting the STOP prompt, verify the captured summary contains: (1) a numbered happy path with at least 3 steps, (2) at least one ALT-xx entry or an explicit confirmed "None — no alternate flows", and (3) at least one ERR-xx entry or an explicit "None" confirmed only after asking about validation failures, unavailable dependencies, concurrent access, and prohibitions.

**STOP — Confirm Phase 3 before proceeding.**

---

### Phase 4 — Business Rules & Edge Cases

**Goal:** Make every rule explicit, traceable, and testable.

This is the phase most often skipped or rushed. It is where the most bugs originate. Spend adequate time here.

**Ask:**
- What validations apply? (format, range, length, required fields)
- What calculations or derivations happen?
- What limits, SLAs, or compliance policies apply?
- What are the edge cases: duplicates, missing data, high volume, expiry, concurrent access?

**For each rule, capture:**
- Rule statement (precise, not "standard validation")
- Source (person or document — required)
- A valid example
- An invalid example

**Outputs to capture:**
- Rules catalog with IDs: BR-01, BR-02, …

If a rule has no source, mark it `Source: unconfirmed — verify with [suggested owner]` and add to Section 10 Open Questions.

**Minimum-output gate:** Before presenting the STOP prompt, verify the captured summary contains at least one BR-xx entry with a source and valid/invalid examples — or an explicit confirmation that no business rules apply, reached only after probing all four categories (validations, calculations/derivations, limits/SLAs, edge cases). If any rule has no source, it must be marked `Source: unconfirmed`. Do not accept "none" without having asked about all four categories.

**STOP — Confirm Phase 4 before proceeding.**

---

### Phase 5 — Data & Integrations

**Goal:** Know exactly what data is touched and what systems are involved.

**Ask:**
- What inputs does the system receive? (fields, files, messages)
- What does it output or store? (records, files, reports, events)
- What is the data lifecycle: retention, deletion, archiving, audit logs?
- What external systems are involved? (APIs, webhooks, imports, exports)
- What are the side effects? (emails, notifications, background jobs, downstream events)

**Outputs to capture:**
- Entity list (DB tables / objects created/read/updated/deleted)
- Input field table (name, type, required, validation)
- Output table (name, type, description)
- Integration table (system, direction, interface, notes)
- Side effects: notifications / events / audit logs / background jobs

**Minimum-output gate:** Before presenting the STOP prompt, verify the captured summary addresses all five output areas: (1) entities touched, (2) input fields, (3) outputs/storage, (4) external integrations, and (5) side effects. An area left blank is not the same as "none" — each must be explicitly confirmed as either present or "none" after discussing it. If integrations exist, confirm that failure behavior has been captured for each.

**STOP — Confirm Phase 5 before proceeding.**

---

### Phase 6 — Non-Functional Requirements (NFRs)

**Goal:** Surface the constraints that aren't in the happy path but still break the system when unmet.

Security/privacy and Observability are **mandatory** for every story. Never skip these two — mark them `⚠️ TBD` if unknown rather than omitting them.

**Ask:**

**Performance:**
- What are the latency targets under normal and peak load?
- What volume is expected — records per day, concurrent users, file sizes?

**Reliability:**
- What are acceptable timeouts? Retry behavior?
- Does this operation need to be idempotent?
- What should happen when a dependency is unavailable?

**Security & Privacy:**
- Who is authorized to perform this action? (AuthN/AuthZ)
- Does this data include PII? How should it be classified?
- What encryption is required (in transit, at rest)?
- What access or audit logging is required?

**Observability:**
- What events must be logged?
- What metrics need to be tracked?
- What conditions should trigger an alert?
- Is distributed tracing needed?

**Usability / Accessibility:**
- If there is a UI, what accessibility standards apply? (WCAG level)
- What localization is required?

**Outputs to capture:**
- NFR checklist per story (Performance / Reliability / Security / Observability / Usability / Localization)

**Minimum-output gate:** Before presenting the STOP prompt, verify that Security & Privacy and Observability are both addressed with specific content — they must never be blank or skipped. If the user has not discussed either, ask specifically before accepting the STOP. The other four subsections may each be confirmed as "not applicable" but only after the topic has been explicitly raised and decided.

**STOP — Confirm Phase 6 before proceeding.**

---

### Phase 7 — Dependencies & Assumptions

**Goal:** Surface everything this story relies on that isn't within the team's direct control.

**Ask:**
- What dependencies exist on other teams, systems, environments, or vendors?
- What assumptions are we relying on — and how will we validate them?
- What is the riskiest thing we don't yet know?
- What would block this story from reaching production even after dev is complete?

**Outputs to capture:**
- Dependency list (with owning team or system)
- Assumptions log (with validation plan)
- Open questions tracker (question / owner / target date)

**Minimum-output gate:** Before presenting the STOP prompt, verify the captured summary contains: (1) a dependency list or explicit "none — no external dependencies", (2) an assumptions log or explicit "none — no unverified assumptions relied upon", and (3) an open questions tracker with owners and target dates, or explicit "none". If any open question has no owner, probe for one before accepting the phase. Do not accept vague answers like "we'll figure it out" — those are open questions and must be tracked.

**STOP — Confirm Phase 7 before proceeding.**

---

## After the Session — Feature Overview First

After all 7 phases are confirmed, produce the feature overview **immediately** — before writing any story full-details files.

Order of output:

1. If multiple features were identified, confirm which feature package is in scope for this pass and what remains outside it.
2. Draft `feature-[N]-overview.md` with the confirmed problem, scope, metrics, story map, dependencies, shared risks, and artifact index.
3. Confirm the story map / backlog order in the feature overview.
4. Draft `story-[N]-full-details.md` files only after the story split is confirmed.
5. If the feature has shared UX or UI concerns, draft `feature-[N]-design-reference.md` before any story-level design prompts.

**BA/PO action — human step after the session:** Within **24–48 hours**, send the produced summary to all stakeholders for **explicit confirmation** (reply or sign-off), and track unresolved items in the open questions log with an owner + target date.

> Most rework comes from building on assumptions that were never confirmed.

**Feature overview seed format:**
```
## Session Summary — [Feature Name] — [Date]

### Goals confirmed
-

### In Scope
-

### Out of Scope
-

### Key decisions made
| Decision | Made by | Date |
|---|---|---|

### Key business rules captured
- BR-01: …
- BR-02: …

### Risks
-

### Open questions
| # | Question | Owner | Target date |
|---|---|---|---|

### Next step
[ ] Feature overview drafted and saved
[ ] Story map confirmed
[ ] Stories drafted and sent for review by [date]
[ ] Stakeholder confirmation received
```

---

## When Vision Is Fuzzy — Shape the Solution Concept

If Phase 1 reveals that the problem is not yet clear enough to proceed, stop and run this section before continuing with Phases 2–7.

Don't go straight to stories if the problem isn't clear. First, document:

### The Problem Frame
- User pain (specific, not generic)
- Business outcome (the metric that improves)
- Constraints (time, budget, regulatory, technical)
- Key risks

### Propose 2–3 Solution Options (Lightweight)
For each option, document:
- What it includes (scope)
- What it excludes
- Key risks and assumptions
- Rough delivery approach

Present options in a comparison table. Ask the user to choose before proceeding. Record the chosen direction in the Decision Log.

---

## Standard Artifacts — What You Should Produce

Use this as a checklist of outputs per session. After all 7 phases, verify which of these have been produced and which are still needed.

| Artifact | When |
|:---|:---|
| Problem statement + success metrics | After Phase 1 |
| Decision log + parking lot | Throughout |
| Flow diagram or numbered flow | After Phase 3 |
| Rules catalog (BR-xx) with examples | After Phase 4 |
| Data contract notes + integration list | After Phase 5 |
| NFR checklist | After Phase 6 |
| Dependency list + assumptions log | After Phase 7 |
| Feature overview | After all 7 phases confirmed |
| Story Map + prioritized backlog | In the feature overview before story writing |
| Story full-details files (one per story) | After the story split is confirmed |
| Feature design reference (if UI is involved) | After feature overview, before story-level design prompts |
| Story design prompts for AI design tools (optional, per story) | After story full-details and feature design reference are confirmed |

---

## Appendix — Common Discovery Anti-Patterns

Watch for these patterns. When detected, name them and redirect.

| Anti-Pattern | Signal | Redirect |
|:---|:---|:---|
| **Solution-first** | User describes a UI or feature before the problem | Ask: "What problem does that solve? Who has that problem today?" |
| **Assumed permissions** | No one has mentioned who can do what | Trigger Phase 2 explicitly |
| **Happy-path only** | No error cases discussed after Phase 3 | Ask: "What happens when [dependency] is unavailable?" |
| **Sourceless rules** | Business rules with no named owner | Ask: "Where does this rule come from? Is it documented anywhere?" |
| **Scope creep mid-session** | New features introduced during Phase 5 or later | Park it: "Let's add that to the Parking Lot and scope it as a separate story" |
| **Premature estimation** | Story points discussed before story is defined | Defer: "Let's finish defining the story first, then estimate" |
| **Phase pressure / skip request** | User says "just write the story," "skip this part," or tries to rush past a phase | *"I understand the urgency — skipping [phase] is where scope bugs are born. Let's spend two minutes on just [minimum required output]. One question: [targeted probe]."* |
| **False phase confirmation** | User says "yes that's fine" immediately after a phase summary with clear gaps | *"Before we move on, I want to make sure we've captured [specific missing item]. Can you tell me [targeted question]?"* |
| **Multi-feature brain dump** | User provides input spanning multiple unrelated features | Map it immediately: *"This looks like [N] distinct features. Let me separate them first: Feature 1: [X], Feature 2: [Y]. Which should we take through discovery first?"* |
| **Spec without problem** | User jumps straight to describing technical implementation before describing the user need | *"Let's step back — before the technical spec, what is the user trying to accomplish? What breaks for them today?"* |

---

## Appendix — Workshop Prompt Bank

Use these prompts when user answers are vague, incomplete, or contradictory. Pick the most relevant probe — do not ask multiple at once.

### Opening
- *"Before we start — what's the one thing that must be true for this to be a success?"*
- *"What's broken about the way this works today?"*

### Going Deeper
- *"Show me how you do it today."*
- *"What happens when it goes wrong?"*
- *"Can you give me a real example of when that happened?"*
- *"Who else is affected by this that we haven't mentioned?"*

### When Answers Are Vague
- *"When you say '[vague term]', what exactly do you mean? Give me a concrete example."*
- *"Is this rule always true, or are there exceptions?"*
- *"What would make the system reject this? Give me an example that should fail."*

### Scoping
- *"What's the smallest version that still delivers value?"*
- *"If we shipped in 2 weeks, what must be true?"*
- *"What would be nice-to-have but isn't blocking?"*
- *"What are we explicitly not solving here?"*

### Validating Rules
- *"What would make this invalid — give me an example that should be rejected."*
- *"What's the weirdest edge case you've seen in practice?"*

### Closing
- *"What have we not talked about that we should have?"*
- *"What are you most worried we'll get wrong?"*
- *"Who else needs to review this before we build it?"*
