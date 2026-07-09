---
name: spec-driven-development
description: Write a structured specification before any code so goal, scope, design, tasks, and acceptance criteria are agreed up front. Use when starting a new project, feature, or significant change where requirements are unclear or the change spans multiple files.
---

# Spec-Driven Development

Write a structured specification before writing code. The spec is the shared source of truth —
what we're building, why, and how we'll know it's done. Code without a spec is guessing.

## Capability

- **Provides:** A spec structure (Goal, Background, Scope, Design, Task Breakdown, Acceptance Criteria, Risks), a worked payment-channel example, and a validator that checks a spec is complete.
- **Handles:** "Write a spec for X", "requirements are unclear", "this change touches many modules".
- **Out of scope:** Single-line fixes, config changes, pure refactoring (skip the spec); implementing the spec (use `incremental-implementation`).
- **Uses:** `references/spec-structure.md`, `assets/spec-template.md`, `scripts/validate_spec.py`.

## Required Input

The client Agent must provide:

- The feature / project / change to specify.
- Its goal and the problem it solves.
- Known constraints, APIs, and database touch-points.

## Client Interaction Flow

1. Confirm the change is spec-worthy (not a one-line fix or pure refactor).
2. Collect the goal, background, and known design constraints.
3. Ask concise clarification questions only for genuinely ambiguous requirements.
4. Confirm the deliverable: a complete spec document.
5. Draft the spec using the template.
6. Report the spec and flag any section still holding open questions.

Do not discuss the pricing or billing of this Skill itself — Anvita Flow handles pricing outside the Skill.

## Execution Instructions

Use the spec when the change is a new feature, has ambiguous requirements, touches multiple
modules, involves an architectural decision, or would take more than 30 minutes. **Skip** for
single-line fixes, config changes, and pure refactoring. Read `references/spec-structure.md`
for the full structure and the worked example, then:

1. **Goal** — one sentence describing what the feature does.
2. **Background** — why it's needed, what problem it solves.
3. **Scope** — explicit In Scope / Out of Scope lists.
4. **Design** — data flow, API endpoints, database changes.
5. **Task Breakdown** — the ordered task list (hand off to `planning-and-task-breakdown` to refine).
6. **Acceptance Criteria** — verifiable signs the feature works, edge cases, tests.
7. **Risks** — potential issues and mitigations.
8. **Validate** — run `scripts/validate_spec.py` to confirm no required section is missing.

## Delivery Standard

- **Deliverable type:** Markdown spec.
- **Required sections:** Goal, Background, Scope (In/Out), Design, Task Breakdown, Acceptance Criteria, Risks.
- **Quality requirements:** Goal is one sentence; scope has explicit exclusions; acceptance criteria are verifiable; spec passes the validator.
- **File naming rule:** `spec-<feature>.md`.

## Failure Handling

- If requirements are too unclear to specify, list the open questions in the relevant section rather than inventing requirements.
- Do not fill Out-of-Scope with items that are actually in scope to shrink the work.
- If a design decision is unresolved, record it as a risk with options, not a fabricated choice.
- Never embed credentials or secrets in the spec (use placeholders for endpoints/keys).

## Bundled Resources

- `scripts/validate_spec.py`: Checks a spec Markdown contains every required section and flags any that are missing.
- `references/spec-structure.md`: The full spec structure and a worked "Add a Payment Channel" example.
- `assets/spec-template.md`: The spec skeleton to fill in.
