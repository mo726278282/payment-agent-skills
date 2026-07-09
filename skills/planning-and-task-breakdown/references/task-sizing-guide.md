# Task Sizing Guide

Background reference for the planning-and-task-breakdown Skill.

## Small tasks

Each task should:
- Touch one file or 2–3 closely related files.
- Be one clear change, not "refactor authentication module".
- Be independently testable, not dependent on other unfinished tasks.
- Have clear completion criteria.

## Ordered dependencies

Label dependencies between tasks:

```
Task 1: Create channel_type table record        ← no dependency
Task 2: Implement Channel Handler               ← depends on 1
Task 3: Register dispatch in controller         ← depends on 2
Task 4: Implement Collector                     ← depends on 1
Task 5: Add data extractor                      ← depends on 2
Task 6: Update verification pipeline mappings   ← depends on 1
```

## Acceptance criteria

Every task lists "what done looks like":

```
Task 2: Implement Channel Handler
  ✅ pre_login() passes HTTP API test
  ✅ send_otp() successfully delivers OTP
  ✅ verify_otp() validates correctly
  ✅ fetch_accounts() returns correct account list
```

## Parallel markers

Tag tasks that can run in parallel:

```
Task 4 (Collector) ∥ Task 2 (Handler)   ← parallelizable
Task 5 (Extractor) ∥ Task 6 (Mappings)  ← parallelizable
```
