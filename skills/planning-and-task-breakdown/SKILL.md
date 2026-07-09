---
name: planning-and-task-breakdown
description: Decompose a spec or a too-large task into small, ordered, independently verifiable tasks with acceptance criteria and parallel markers. Use when the Agent has a spec to break into implementable units, or when a task feels too large to start.
---

# Planning and Task Breakdown

Turn a spec or a vague task into small, ordered, independently verifiable units — each with
explicit acceptance criteria and dependency and parallel markers.

## Capability

- **Provides:** A decomposition method (small tasks, ordered dependencies, acceptance criteria, parallel markers) and an output template; plus a script that reports stats on a produced breakdown.
- **Handles:** "Break this spec into tasks", "this task is too big to start", "what can run in parallel", "estimate this work".
- **Out of scope:** Writing the spec (use `spec-driven-development`); implementing the tasks (use `incremental-implementation`); assigning owners.
- **Uses:** `references/task-sizing-guide.md`, `assets/task-breakdown-template.md`, `scripts/task_stats.py`.

## Required Input

The client Agent must provide:

- The spec, feature description, or task to decompose.
- Any known constraints (deadline, files/modules touched, prerequisites).
- Whether the work will be parallelized across agents.

## Client Interaction Flow

1. Confirm the request is decomposition, not implementation.
2. Read the spec/task; identify prerequisites and unknowns.
3. Ask concise clarification questions only for genuinely blocking ambiguity.
4. Confirm the deliverable: an ordered task list with acceptance criteria.
5. Produce the breakdown using the template.
6. Report the task count, parallelizable groups, and a rough estimate.

Do not discuss the pricing or billing of this Skill itself — Anvita Flow handles pricing outside the Skill.

## Execution Instructions

Read `references/task-sizing-guide.md` for sizing heuristics, then:

1. **Size each task small** — one file or 2–3 closely related files, one clear change, independently testable, with clear completion criteria. Not "refactor authentication module".
2. **Order dependencies** — label what each task depends on (e.g. `Task 3 ← depends on 2`).
3. **Write acceptance criteria** — every task lists what "done" looks like as checkable items.
4. **Mark parallel work** — tag tasks that can run concurrently (`Task 4 ∥ Task 2`).
5. **Emit the breakdown** — use `assets/task-breakdown-template.md`.
6. **Report stats** — run `scripts/task_stats.py` on the breakdown for task count, parallel markers, and incomplete items.

For payment channel onboarding, use the `payment-channel-onboard` Skill as the standard task template.

## Delivery Standard

- **Deliverable type:** Markdown task breakdown.
- **Required sections:** Prerequisites, ordered Tasks (with dependency and ∥ markers), Estimate.
- **Quality requirements:** Every task independently testable with acceptance criteria; dependencies explicit; parallel groups marked.
- **File naming rule:** `task-breakdown-<feature>.md`.

## Failure Handling

- If the spec is too vague to decompose, list the specific unknowns blocking breakdown rather than inventing tasks.
- Do not merge unrelated concerns into one task to reduce the count.
- If dependencies are unclear, state the assumption you made.
- Never expose credentials or internal system details beyond what the task requires.

## Bundled Resources

- `scripts/task_stats.py`: Parses a task-breakdown Markdown and reports total tasks, completed/incomplete counts, and parallel markers.
- `references/task-sizing-guide.md`: Sizing heuristics, dependency labeling, and acceptance-criteria examples.
- `assets/task-breakdown-template.md`: The output template to fill in.
