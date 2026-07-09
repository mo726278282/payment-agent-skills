#!/usr/bin/env python3
"""Validate that a spec contains every required section.

Reads a spec Markdown on stdin and checks for the required top-level sections and
the In/Out scope subsections. Deterministic — no network access.

Usage:
  cat spec-feature.md | python3 validate_spec.py
"""

import json
import sys

REQUIRED_SECTIONS = [
    "## Goal",
    "## Background",
    "## Scope",
    "## Design",
    "## Task Breakdown",
    "## Acceptance Criteria",
    "## Risks",
]
REQUIRED_SUBSECTIONS = ["### In Scope", "### Out of Scope"]


def validate(text: str) -> dict:
    lowered = text.lower()
    problems = []

    for section in REQUIRED_SECTIONS:
        if section.lower() not in lowered:
            problems.append(f"missing section: {section}")
    for sub in REQUIRED_SUBSECTIONS:
        if sub.lower() not in lowered:
            problems.append(f"missing subsection: {sub}")

    return {"valid": not problems, "problems": problems}


def main() -> None:
    result = validate(sys.stdin.read())
    json.dump(result, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")
    sys.exit(0 if result["valid"] else 1)


if __name__ == "__main__":
    main()
