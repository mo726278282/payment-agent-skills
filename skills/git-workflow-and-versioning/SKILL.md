---
name: git-workflow-and-versioning
description: Apply consistent Git practices — trunk-based branches, one-logical-change commits, a typed commit-message format, and MR/PR creation. Use when committing, branching, resolving conflicts, or organizing parallel work.
---

# Git Workflow and Versioning

Git is the safety net: commits are save points, branches are sandboxes, history is
documentation. This Skill enforces consistent branching, commit discipline, and MR/PR flow.

## Capability

- **Provides:** Trunk-based branching conventions, branch-naming and commit-type rules, a typed commit-message format, a GitLab MR (and GitHub PR) recipe, and a commit-message linter.
- **Handles:** "How should I structure this branch/commit", "write a commit message", "open an MR", "organize parallel work".
- **Out of scope:** Making the code change itself; force-pushing shared history; secret management beyond "don't commit secrets".
- **Uses:** `references/workflow-conventions.md`, `assets/commit-message-template.txt`, `scripts/commit_lint.py`.

## Required Input

The client Agent must provide:

- What the change is (to pick type + description).
- The target host (GitLab self-hosted, GitHub, etc.) and base branch.
- Any issue/ticket reference.

## Client Interaction Flow

1. Confirm the request is about Git workflow, not implementing the change.
2. Collect the change description, host, and base branch.
3. Ask concise clarification questions only when the type or target is unclear.
4. Confirm the deliverable: branch name, commit message(s), and/or MR command.
5. Produce them following the conventions.
6. Report the commands and note anything the Agent must run manually.

Do not discuss the pricing or billing of this Skill itself — Anvita Flow handles pricing outside the Skill.

## Execution Instructions

Read `references/workflow-conventions.md` for the full conventions, then:

1. **Branch** — trunk-based: `main` always deployable; branches live ≤ 3 days. Name `fix/…`, `feat/…`, or `refactor/…`.
2. **Commit discipline** — one commit = one logical change. Not "Fix Navi UPI + update timeout + refactor BaseHandler".
3. **Message format** — `<type>: <short description>` with optional body and `Ref: ISSUE-123`. Types: `feat` / `fix` / `refactor` / `test` / `docs` / `chore`. Use `assets/commit-message-template.txt`.
4. **Lint the message** — run `scripts/commit_lint.py` on the message to confirm the format.
5. **Open the MR/PR** — from the branch targeting the base; for GitLab self-hosted use the API recipe in the reference. Store tokens in config, never in code.

## Delivery Standard

- **Deliverable type:** Branch name, commit message(s), and the MR/PR command.
- **Required content:** Correctly typed commit message; branch name following convention; base and source branches set.
- **Quality requirements:** One logical change per commit; message passes the linter; no secrets in commands.
- **File naming rule:** n/a (Git artifacts).

## Failure Handling

- If a change spans multiple logical concerns, split it into separate commits rather than one mixed message.
- Do not fabricate an issue reference; omit `Ref:` if none exists.
- If the host or base branch is unknown, ask rather than assuming github.com.
- Never place tokens or credentials in commit messages, commands, or MR descriptions.

## Bundled Resources

- `scripts/commit_lint.py`: Validates a commit message against the `<type>: <description>` convention and allowed types.
- `references/workflow-conventions.md`: Trunk-based flow, branch naming, commit discipline, and the GitLab MR / GitHub PR recipes.
- `assets/commit-message-template.txt`: The commit-message skeleton to fill in.
