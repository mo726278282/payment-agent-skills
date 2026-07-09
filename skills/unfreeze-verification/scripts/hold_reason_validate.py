#!/usr/bin/env python3
"""Validate a hold_reason record and recompute can_finalize.

Reads a hold_reason JSON on stdin, confirms all four checks and their reason
strings are present, recomputes can_finalize as the AND of the four checks, and
flags any disagreement with a stored can_finalize. Deterministic — no network.

Usage:
  echo '{...}' | python3 hold_reason_validate.py
"""

import json
import sys

CHECKS = [
    ("collector_online", "reason_collector"),
    ("source_probe", "reason_probe"),
    ("data_consistency", "reason_consistency"),
    ("time_order", "reason_time"),
]


def validate(record: dict) -> dict:
    problems = []

    for check, reason in CHECKS:
        if check not in record:
            problems.append(f"missing check field: {check}")
        elif not isinstance(record[check], bool):
            problems.append(f"check must be boolean: {check}")
        if not record.get(reason):
            problems.append(f"missing reason for {check}: {reason}")

    computed = all(bool(record.get(c)) for c, _ in CHECKS)

    if "can_finalize" in record and record["can_finalize"] != computed:
        problems.append(
            f"can_finalize mismatch: stored={record['can_finalize']} computed={computed}"
        )

    failed = [c for c, _ in CHECKS if not record.get(c)]

    return {
        "order_id": record.get("order_id", "<unknown>"),
        "valid": not problems,
        "can_finalize": computed,
        "decision": "release" if computed else "keep HOLD",
        "failed_checks": failed,
        "problems": problems,
    }


def main() -> None:
    record = json.load(sys.stdin)
    result = validate(record)
    json.dump(result, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")
    sys.exit(0 if result["valid"] else 1)


if __name__ == "__main__":
    main()
