# Increment Ordering and Principles

Background reference for the incremental-implementation Skill.

## Core principles

### Small commits

```
  Implement → Test → Verify → Commit
  └─────── one increment ───────┘
                                → Implement → Test → Verify → Commit
                                  └─────── next increment ────────┘
```

After each step: `git commit`. If something breaks, revert one commit — not a massive block.

### Keep the system working

Never leave the system in a broken state. After each step:

```bash
pytest tests/ -q  # all green
```

### One concern per step

One commit = one logical change. Don't change the Handler and the timeout logic in one commit.

## Typical increment order for channel onboarding

```
Commit 1: Database — INSERT channel_type record
Commit 2: Handler skeleton (pre_login)
Commit 3: Handler OTP flow (send_otp + verify_otp)
Commit 4: Handler account flow (fetch_accounts + set_active)
Commit 5: Controller dispatch registration
Commit 6: Collector implementation
Commit 7: Data extractor
Commit 8: Verification pipeline mappings
Commit 9: End-to-end validation
```

## Anti-patterns

- ❌ "Write everything first, then test" — 10 bugs, no idea which change broke what.
- ❌ "This commit has 3 unrelated changes" — can't revert independently.
- ❌ "I'll commit after I finish refactoring" — wrong direction halfway, no rollback point.
