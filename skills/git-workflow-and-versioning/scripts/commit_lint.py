#!/usr/bin/env python3
"""Lint a commit message against the <type>: <description> convention.

Reads a commit message on stdin and checks the subject line uses an allowed type
prefix, has a description, and stays within a reasonable length. Warns on a body
that is not separated from the subject by a blank line. Deterministic — no network.

Usage:
  git log -1 --format=%B | python3 commit_lint.py
  echo 'feat: add new bank handler' | python3 commit_lint.py
"""

import json
import re
import sys

ALLOWED_TYPES = ["feat", "fix", "refactor", "test", "docs", "chore"]
SUBJECT = re.compile(r"^(?P<type>\w+): (?P<desc>.+)$")
MAX_SUBJECT_LEN = 72


def lint(message: str) -> dict:
    lines = message.rstrip("\n").split("\n")
    subject = lines[0] if lines else ""
    problems = []

    m = SUBJECT.match(subject)
    if not m:
        problems.append("subject must match '<type>: <description>'")
    else:
        if m.group("type") not in ALLOWED_TYPES:
            problems.append(
                f"unknown type '{m.group('type')}' (allowed: {', '.join(ALLOWED_TYPES)})"
            )
        if not m.group("desc").strip():
            problems.append("description is empty")

    if len(subject) > MAX_SUBJECT_LEN:
        problems.append(f"subject too long ({len(subject)} > {MAX_SUBJECT_LEN} chars)")

    if len(lines) > 1 and lines[1].strip():
        problems.append("body must be separated from subject by a blank line")

    return {"valid": not problems, "subject": subject, "problems": problems}


def main() -> None:
    result = lint(sys.stdin.read())
    json.dump(result, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")
    sys.exit(0 if result["valid"] else 1)


if __name__ == "__main__":
    main()
