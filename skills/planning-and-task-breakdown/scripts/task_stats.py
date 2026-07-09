#!/usr/bin/env python3
"""Report stats on a task-breakdown Markdown document.

Reads a task-breakdown Markdown on stdin and counts checklist items, completed
vs. incomplete tasks, and parallel markers (the ∥ symbol). Deterministic — no
network access.

Usage:
  cat task-breakdown-feature.md | python3 task_stats.py
"""

import json
import re
import sys

CHECKBOX = re.compile(r"^\s*-\s*\[( |x|X)\]")


def analyze(text: str) -> dict:
    total = 0
    completed = 0
    parallel = 0
    for line in text.splitlines():
        m = CHECKBOX.match(line)
        if not m:
            continue
        total += 1
        if m.group(1).lower() == "x":
            completed += 1
        if "∥" in line:  # the ∥ parallel marker
            parallel += 1
    return {
        "total_items": total,
        "completed": completed,
        "incomplete": total - completed,
        "parallel_marked": parallel,
    }


def main() -> None:
    result = analyze(sys.stdin.read())
    json.dump(result, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main()
