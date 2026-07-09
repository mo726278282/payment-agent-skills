---
name: incremental-implementation
description: Deliver a change in thin vertical slices — implement one piece, test, verify, commit, then expand — keeping the system working at every step. Use for any multi-file change, feature build, or refactor.
---

# Incremental Implementation

Build in thin vertical slices: implement one piece, test it, verify it, commit, then expand —
so the system is always in a working, testable state.

## Capability

- **Provides:** A slice-and-commit discipline (small commits, keep-working invariant, one concern per step), a typical increment ordering, and a per-increment verification script.
- **Handles:** "Implement this feature", "refactor this module safely", "I'm about to write a lot of code before testing".
- **Out of scope:** Deciding what to build (use `spec-driven-development` / `planning-and-task-breakdown`); reviewing the result (use `code-review-and-quality`).
- **Uses:** `references/increment-ordering.md`, `assets/increment-plan-template.md`, `scripts/verify_increment.sh`.

## Required Input

The client Agent must provide:

- The task or task breakdown to implement.
- The test command for the project (or confirmation there are tests to run).
- Any ordering constraints (what must land before what).

## Client Interaction Flow

1. Confirm the request is implementation, not planning or review.
2. Collect the task breakdown and the test command.
3. Ask concise clarification questions only when the first slice can't be chosen.
4. Confirm the deliverable: a sequence of small, tested, committed increments.
5. Implement one slice at a time, verifying after each.
6. Report the increments landed and any that couldn't be completed.

Do not discuss the pricing or billing of this Skill itself — Anvita Flow handles pricing outside the Skill.

## Execution Instructions

Read `references/increment-ordering.md` for a typical ordering, then per slice:

1. **Pick one thin slice** — the smallest change that leaves the system working. Never more than ~100 lines before testing.
2. **Implement** it — one concern only. Don't change the Handler and the timeout logic in one step.
3. **Test** — run the suite (`scripts/verify_increment.sh` wraps test + optional lint). All green before moving on.
4. **Verify** — confirm the slice does what it should end-to-end, not just that tests pass.
5. **Commit** — one commit per logical change, so a break can be reverted to the last good point.
6. **Expand** — move to the next slice; repeat.

## Delivery Standard

- **Deliverable type:** A series of commits, each a working increment.
- **Required sections (if reporting):** the increment plan and the status of each increment.
- **Quality requirements:** System green after every increment; one concern per commit; no >100-line untested jump.
- **File naming rule (plan):** `increment-plan-<feature>.md`.

## Failure Handling

- If a slice can't be made to pass, stop and report — do not stack more changes on a broken base.
- Do not batch unrelated changes into one commit to "save time"; it destroys revertability.
- If tests don't exist for the touched area, note that verification was manual and why.
- Never commit credentials or secrets introduced during implementation.

## Bundled Resources

- `scripts/verify_increment.sh`: Runs the project test suite (and optional lint) so each increment is verified before commit.
- `references/increment-ordering.md`: Core principles and a typical increment ordering (e.g. for channel onboarding).
- `assets/increment-plan-template.md`: A checklist to track increments and their green/red status.
