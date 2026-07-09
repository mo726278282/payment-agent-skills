#!/usr/bin/env python3
"""Validate that a review report is complete.

Reads a review-report Markdown on stdin and confirms it contains the required
sections (Summary, Findings, Recommendations, Verdict) and an explicit verdict
(approve or needs rework). Deterministic — no network access.

Usage:
  cat review-change.md | python3 validate_review.py
"""

import json
import sys

REQUIRED_SECTIONS = ["Summary", "Findings", "Recommendations", "Verdict"]


def validate(text: str) -> dict:
    lowered = text.lower()
    problems = []

    for section in REQUIRED_SECTIONS:
        if f"### {section.lower()}" not in lowered:
            problems.append(f"missing section: {section}")

    has_approve = "approve" in lowered
    has_rework = "needs rework" in lowered or "rework" in lowered
    if not (has_approve or has_rework):
        problems.append("no explicit verdict (expected 'Approve' or 'Needs rework')")

    return {
        "valid": not problems,
        "verdict_found": has_approve or has_rework,
        "problems": problems,
    }


def main() -> None:
    result = validate(sys.stdin.read())
    json.dump(result, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")
    sys.exit(0 if result["valid"] else 1)


if __name__ == "__main__":
    main()
