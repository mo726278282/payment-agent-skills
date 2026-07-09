---
name: code-review-and-quality
description: Review a change across five axes (correctness, readability, architecture, security, performance) plus payment-system-specific checks, and emit a structured report with a verdict. Use before merging any change — self-review, agent-output review, or peer review.
---

# Code Review and Quality

A five-axis review with payment-system-specific checks that produces a structured report and a
clear approve / needs-rework verdict.

## Capability

- **Provides:** A five-axis rubric, payment-specific checks (dual-path sync, handler duplication, logging, mapping tables), a report template, and a validator that confirms a report is complete.
- **Handles:** "Review this change", "is this ready to merge", "self-review before I push".
- **Out of scope:** Writing the fix (the review recommends; implementation is separate); approving purely stylistic preferences.
- **Uses:** `references/five-axes.md`, `assets/review-report-template.md`, `scripts/validate_review.py`.

## Required Input

The client Agent must provide:

- The diff or the changed files under review.
- Context: what the change is meant to do.
- Whether the change touches a payment channel, verification pipeline, or mapping tables.

## Client Interaction Flow

1. Confirm the request is a review, not implementation.
2. Collect the diff and its intent; identify what's missing to review.
3. Ask concise clarification questions only when intent is unclear enough to block judgement.
4. Confirm the deliverable: a five-axis report with a verdict.
5. Review across all axes plus the payment-specific checks.
6. Report findings by severity, recommendations, and the verdict.

Do not discuss the pricing or billing of this Skill itself — Anvita Flow handles pricing outside the Skill.

## Execution Instructions

**Approval standard:** approve a change when it definitely improves overall code health, even if
it isn't perfect. Don't block because it isn't exactly how you'd write it. Read
`references/five-axes.md` for the full rubric, then:

1. **Correctness** — logic, edge cases, null/exception paths, concurrency, transaction boundaries.
2. **Readability** — intent-revealing names, comments on complex logic, function length (< 50 lines).
3. **Architecture** — right layer, follows existing patterns, new dependencies justified.
4. **Security** — parameterized queries, no secrets in logs, input validation.
5. **Performance** — N+1 queries, oversized loads, missing indices.
6. **Payment-specific checks** — dual-path (TIMEOUT/HOLD_RETRY) sync, no handler duplication, `[TAG][STEP]` logging on new critical ops, both mapping tables updated on channel add.
7. **Emit the report** using `assets/review-report-template.md`, then validate it with `scripts/validate_review.py`.

## Delivery Standard

- **Deliverable type:** Markdown review report.
- **Required sections:** Summary, Findings table (severity + axis + issue), Recommendations, Verdict.
- **Quality requirements:** Each finding names its axis and severity; verdict is explicit (approve / needs rework); payment-specific checks addressed when relevant.
- **File naming rule:** `review-<change-title>.md`.

## Failure Handling

- Do not invent defects to justify a rework verdict; findings must point to specific lines/behavior.
- If the diff's intent is unclear, ask rather than guessing what "correct" means.
- If a payment-specific check can't be evaluated (e.g. the other path isn't in the diff), say so explicitly.
- Never expose credentials or secrets encountered in the diff.

## Bundled Resources

- `scripts/validate_review.py`: Checks a review-report Markdown has all required sections and an explicit verdict.
- `references/five-axes.md`: The full five-axis rubric plus the payment-system-specific checks.
- `assets/review-report-template.md`: The report template to fill in.
