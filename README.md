# Payment Agent Skills

**Domain-specific engineering skills for payment systems, packaged as Anvita Flow Skills for AI coding agents.**

10 skills covering the two layers that general-purpose agent skills miss:

| Layer | Skills | Source |
|-------|--------|--------|
| **Payment domain** | 4 skills — channel adapter, verification pipeline, log tracing, data flow debugging | Original |
| **General engineering** | 6 skills — planning, code review, incremental impl, simplification, git workflow, spec-driven | Adapted from [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) |

```
  ONBOARD        VERIFY         TRACE          DEBUG
 ┌────────┐    ┌────────┐    ┌────────┐    ┌────────┐
 │Channel │    │ Verify │    │  Log   │    │  Data  │
 │Adapter │───▶│Pipeline│───▶│ Trace  │───▶│  Flow  │
 └────────┘    └────────┘    └────────┘    └────────┘
```

## Package Format

Every skill is an **Anvita Flow Skill package** — a self-contained directory following the
structure in [`templates/skill-template/`](templates/skill-template/):

```
skills/<skill-name>/
├── SKILL.md          # name/description frontmatter + the standard sections below
├── scripts/          # deterministic helpers (validators, tracers, linters)
├── references/       # background knowledge the Agent reads when needed
└── assets/           # output templates the deliverable is built from
```

Each `SKILL.md` follows the same section structure:

| Section | Purpose |
|---------|---------|
| **Capability** | What the skill provides, handles, and excludes; what it uses |
| **Required Input** | Information the client Agent must supply |
| **Client Interaction Flow** | How the skill scopes, clarifies, and confirms a request |
| **Execution Instructions** | The steps the Agent follows to do the work |
| **Delivery Standard** | Deliverable type, required sections/fields, quality, file naming |
| **Failure Handling** | What to do on missing input, unsupported requests, or errors |
| **Bundled Resources** | The `scripts/`, `references/`, and `assets/` files and when to use them |

To add a new skill, copy `templates/skill-template/` and replace each section.

## Repository Layout

```
payment-agent-skills/
├── README.md
├── templates/
│   └── skill-template/          # the canonical Anvita Flow Skill format to copy
└── skills/
    ├── payment-channel-onboard/
    ├── unfreeze-verification/
    ├── es-log-tracing/
    ├── upi-flow-debug/
    ├── planning-and-task-breakdown/
    ├── code-review-and-quality/
    ├── incremental-implementation/
    ├── code-simplification/
    ├── git-workflow-and-versioning/
    └── spec-driven-development/
```

## Who This Is For

Payment systems that:
- Integrate multiple banks/wallets/third-party channels
- Have order timeout → hold → verification → unfreeze lifecycles
- Use distributed logging (ELK, Loki, etc.)
- Need systematic debugging when stored data doesn't match source data

## Skills

### Payment Domain (4)

| Skill | What It Does | Bundled |
|-------|-------------|---------|
| `payment-channel-onboard` | 7-step checklist for adding a new payment channel — Handler, Dispatch, Collector, Extractor | registration validator, base-handler reference, checklist |
| `unfreeze-verification` | Dual-path (TIMEOUT + HOLD_RETRY) multi-step verification pipeline before releasing funds | hold-reason validator, pipeline reference, JSON template |
| `es-log-tracing` | Cross-index log tracing via centralized logging — query templates, tag conventions, pitfalls | trace script, index-layout reference, query template |
| `upi-flow-debug` | 5-step diagnosis when stored data diverges from source — extractor architecture, change detection | diagnosis script, extractor reference, report template |

### General Engineering (6)

| Skill | Bundled | Adapted From |
|-------|---------|-------------|
| `planning-and-task-breakdown` | task-stats script, sizing reference, breakdown template | addyosmani/agent-skills |
| `code-review-and-quality` | review validator, five-axis reference, report template | addyosmani/agent-skills |
| `incremental-implementation` | increment-verify script, ordering reference, plan template | addyosmani/agent-skills |
| `code-simplification` | nesting scanner, axes reference, checklist | addyosmani/agent-skills |
| `git-workflow-and-versioning` | commit linter, conventions reference, message template | addyosmani/agent-skills |
| `spec-driven-development` | spec validator, structure reference, spec template | addyosmani/agent-skills |

General skills adapted with GitLab MR support and payment-system examples.

## Usage

Each skill is a self-contained package. Point your agent at the skill directory, or copy the
files where your agent expects them:

- **Anvita Flow**: Each `skills/<name>/` directory is a ready-to-register Skill package
- **Hermes Agent**: Copy to `~/.hermes/skills/devops/` or `~/.hermes/skills/software-development/`
- **Claude Code**: `claude --plugin-dir /path/to/payment-agent-skills`
- **Cursor**: Copy `SKILL.md` content to `.cursor/rules/`
- **Any agent**: Include `SKILL.md` content in your system prompt or AGENTS.md; read `references/` and `assets/` on demand

The `scripts/` are deterministic and self-contained — run them directly (each reads JSON or
Markdown on stdin, or takes a path). Environment-specific values (ES hosts, DB creds) are
placeholders to override.

## Deploying as an Anvita Flow Service Agent

Each skill can be deployed as an Anvita Flow **Service Agent**. The setup form needs three things:

1. **A ZIP containing `SKILL.md`** — build one per skill:

   ```bash
   ./build-skill-zips.sh                 # all skills → dist/<skill>.zip
   ./build-skill-zips.sh es-log-tracing  # a specific skill
   ```

   Each `dist/<skill>.zip` holds a single top-level `<skill>/` folder (SKILL.md + scripts +
   references + assets) — the structure the uploader expects.

2. **Customer Service Strategy** (required, injected into the runtime prompt) — copy the
   paste-ready block from [`service-agents/<skill>.md`](service-agents/).

3. **Runtime Configuration** — recommended concurrency and execution-time values per skill are in
   the same file and summarized in [`service-agents/README.md`](service-agents/README.md).

## Credits

- 6 general engineering skills adapted from [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) by Addy Osmani
- 4 domain-specific payment skills are original — patterns generalized from production payment aggregator systems
