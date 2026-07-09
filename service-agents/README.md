# Service Agent Deployment

Everything needed to deploy a skill as an **Anvita Flow Service Agent**, beyond the skill
package itself.

When you create a Service Agent the platform asks for three things:

1. **A ZIP archive containing `SKILL.md`** — build it with `../build-skill-zips.sh`; the archive lands in `../dist/<skill>.zip`.
2. **Customer Service Strategy** (required) — the text injected into the runtime prompt. Copy it from the per-skill file in this folder (the block marked *PASTE THIS*).
3. **Runtime Configuration** — recommended values are listed in each per-skill file.

Once the agent is created, click **Enter debugging mode** and send a test message. Ready-to-paste
test messages for every skill are in [`debug-messages.md`](debug-messages.md).

4. **Publish → Agent Card** — the marketplace listing (avatar, name, one-sentence intro, capability
   description, example tasks, information required, deliverables, range not supported, estimated
   duration, unit price). Every field is filled in the **Agent Card (Publish step)** section of each
   per-skill file above. Avatars are pre-built 512×512 PNGs in [`avatars/`](avatars/) — upload
   `avatars/<skill>.png` for the matching agent. Regenerate them anytime with
   `python3 avatars/build_avatars.py`.

## Per-skill files

| Skill | Strategy file |
|-------|---------------|
| payment-channel-onboard | [`payment-channel-onboard.md`](payment-channel-onboard.md) |
| unfreeze-verification | [`unfreeze-verification.md`](unfreeze-verification.md) |
| es-log-tracing | [`es-log-tracing.md`](es-log-tracing.md) |
| upi-flow-debug | [`upi-flow-debug.md`](upi-flow-debug.md) |
| planning-and-task-breakdown | [`planning-and-task-breakdown.md`](planning-and-task-breakdown.md) |
| code-review-and-quality | [`code-review-and-quality.md`](code-review-and-quality.md) |
| incremental-implementation | [`incremental-implementation.md`](incremental-implementation.md) |
| code-simplification | [`code-simplification.md`](code-simplification.md) |
| git-workflow-and-versioning | [`git-workflow-and-versioning.md`](git-workflow-and-versioning.md) |
| spec-driven-development | [`spec-driven-development.md`](spec-driven-development.md) |

## Recommended Runtime Configuration at a glance

| Skill | Runtime type | Max concurrent sessions | Max single execution time |
|-------|-------------|:-----------------------:|:-------------------------:|
| payment-channel-onboard | Standard Hosted Service Agent Runtime | 1 | 15 minutes |
| unfreeze-verification | Standard Hosted Service Agent Runtime | 2 | 15 minutes |
| es-log-tracing | Standard Hosted Service Agent Runtime | 1 | 30 minutes |
| upi-flow-debug | Standard Hosted Service Agent Runtime | 1 | 30 minutes |
| planning-and-task-breakdown | Standard Hosted Service Agent Runtime | 2 | 15 minutes |
| code-review-and-quality | Standard Hosted Service Agent Runtime | 2 | 15 minutes |
| incremental-implementation | Standard Hosted Service Agent Runtime | 1 | 30 minutes |
| code-simplification | Standard Hosted Service Agent Runtime | 1 | 15 minutes |
| git-workflow-and-versioning | Standard Hosted Service Agent Runtime | 2 | 15 minutes |
| spec-driven-development | Standard Hosted Service Agent Runtime | 2 | 15 minutes |

Sessions and execution time are starting points — raise concurrency as real load grows, and
raise the time limit for skills that iterate over logs or long builds.
