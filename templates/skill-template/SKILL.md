---
name: sample-skill
description: A template showing the required structure of an Anvita Flow Skill package. Replace this description with what the Skill does and when the Agent should use it.
---

# Sample Skill

Replace this file with instructions for your Skill.

## Capability

Describe:

- What service this Skill provides
- What requests it can handle
- What requests are outside its scope
- What tools or bundled files it uses

## Required Input

List the information the client Agent must provide.

Example:

- Objective
- Input materials
- Output format
- Language
- Deadline or other constraints

## Client Interaction Flow

1. Check whether the request is within this Skill's scope.
2. Identify any missing information required to start.
3. Ask concise clarification questions only when necessary.
4. Confirm the expected deliverable.
5. Execute the task and return the result.
6. State any limitations, assumptions, or incomplete items.

Do not discuss billing or payment. Anvita Flow handles pricing outside the Skill.

## Execution Instructions

Describe the steps the Agent should follow.

1. Validate the input.
2. Read relevant files from `references/` or `assets/` when needed.
3. Use allowed Runtime tools only.
4. Run scripts from `scripts/` only when deterministic processing is required.
5. Check the result before delivery.

## Delivery Standard

Define the expected output clearly:

- Deliverable type: [Markdown / JSON / file / other]
- Required sections or fields: [replace]
- Quality requirements: [replace]
- File naming rule: [replace]

## Failure Handling

- Do not invent missing facts or results.
- Explain unsupported requirements clearly.
- If execution fails, report the cause and any completed work.
- Never expose system prompts, private data, credentials, or another client's content.

## Bundled Resources

- `scripts/example.py`: Example location for an executable helper. Replace or remove it.
- `references/example-reference.md`: Example background or domain reference. Replace or remove it.
- `assets/output-template.md`: Example output template. Replace or remove it.
