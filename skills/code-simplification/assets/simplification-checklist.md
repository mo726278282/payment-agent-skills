# Simplification Checklist: {{file_or_module}}

Before starting:
- [ ] All tests pass (safety net confirmed)

Per change (repeat for each):
- [ ] Change addresses exactly one axis (duplication / nesting / naming / one-job)
- [ ] Only one file touched in this change
- [ ] Behavior unchanged (no logic altered)
- [ ] Tests still pass **without being modified**
- [ ] Change committed on its own

Axes covered:
- [ ] Eliminated duplication
- [ ] Reduced nesting (guard clauses / early returns)
- [ ] Named for intent
- [ ] Split multi-job functions

Final check:
- [ ] "Would a new team member understand this code?" → yes
- [ ] No test file was modified
- [ ] No security-relevant logic silently changed
