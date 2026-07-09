---
name: code-simplification
description: Reduce code complexity while preserving exact behavior — eliminate duplication, reduce nesting, name for intent, and split multi-job functions. Use when refactoring, reviewing accumulated complexity, or when code works but is hard to read.
---

# Code Simplification

Reduce complexity while preserving exact behavior. The goal is not fewer lines — it's code that
is easier to read, understand, modify, and debug.

## Capability

- **Provides:** Four simplification axes (eliminate duplication, reduce nesting, name for intent, one function/one job), the behavior-preservation principles, and a nesting/length scanner.
- **Handles:** "Simplify this", "this works but is unreadable", "clean up before I extend it".
- **Out of scope:** Changing behavior or fixing bugs (use `code-review-and-quality`); changing tests (if tests need changing, behavior changed).
- **Uses:** `references/simplification-axes.md`, `assets/simplification-checklist.md`, `scripts/nesting_scan.py`.

## Required Input

The client Agent must provide:

- The code to simplify.
- Confirmation that tests exist and currently pass (the safety net).
- Any constraints (public API that must not change, etc.).

## Client Interaction Flow

1. Confirm the request is simplification, not a behavior change or bug fix.
2. Collect the code and confirm tests pass first.
3. Ask concise clarification questions only when a constraint is unclear.
4. Confirm the deliverable: behavior-identical, simpler code.
5. Apply one change at a time, running tests after each.
6. Report what was simplified and confirm behavior is unchanged.

Do not discuss the pricing or billing of this Skill itself — Anvita Flow handles pricing outside the Skill.

## Execution Instructions

The core test: **"Would a new team member understand this code?"** Read
`references/simplification-axes.md` for worked before/after examples, then:

1. **Confirm the safety net** — all tests pass before touching anything.
2. **Eliminate duplication** — extract shared infrastructure to a base class / helper (e.g. two channel handlers copy-pasting 400 lines → a `BaseHandler`).
3. **Reduce nesting** — replace nested `if` pyramids with early returns / guard clauses. Use `scripts/nesting_scan.py` to find the deepest offenders.
4. **Name for intent** — replace `d`, `r`, `p()` with names that state purpose.
5. **One function, one job** — split a function that checks, probes, and decides into separate responsibilities.
6. **Verify after each change** — run tests immediately; if a test needs changing, you changed behavior — stop.

## Delivery Standard

- **Deliverable type:** The refactored code plus a short note of what changed.
- **Required content:** Which axis each change addressed; confirmation tests still pass unchanged.
- **Quality requirements:** Behavior identical; tests unmodified and green; one change at a time.
- **File naming rule:** follow the existing file names — simplification edits in place.

## Failure Handling

- If a simplification would change behavior, do not apply it — flag it as a separate refactor needing its own review.
- Do not modify tests to make a change pass; that means behavior changed.
- If no tests exist, state that behavior-preservation could not be verified and recommend adding tests first.
- Never alter security-relevant logic (validation, crypto) under the banner of "simplification" without calling it out.

## Bundled Resources

- `scripts/nesting_scan.py`: Scans a Python file and flags functions exceeding a nesting-depth or line-length threshold — targets for the "reduce nesting" / "one job" axes.
- `references/simplification-axes.md`: The four axes with before/after examples and the guiding principles.
- `assets/simplification-checklist.md`: A per-change checklist to keep behavior preserved.
