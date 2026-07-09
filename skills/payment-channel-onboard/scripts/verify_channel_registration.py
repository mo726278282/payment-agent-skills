#!/usr/bin/env python3
"""Verify a payment channel is fully wired across every layer.

Reads a channel manifest as JSON on stdin and reports which required handler
methods, dispatch endpoints, and mapping-table entries are missing. Deterministic
check — no network access.

Manifest shape:
{
  "channel_name": "xyzbank",
  "channel_type_id": 42,
  "handler_methods": ["pre_login", "send_otp", "verify_otp", "fetch_accounts", "set_active"],
  "dispatch_endpoints": ["pre_login", "send_otp", "verify_otp", "fetch_accounts", "set_active"],
  "mappings": {"channel_type_id_to_name": true, "channel_name_to_source": true},
  "extractor_registered": true,
  "channel_type_row": true
}

Usage:
  echo '{...}' | python3 verify_channel_registration.py
"""

import json
import sys

REQUIRED_METHODS = ["pre_login", "send_otp", "verify_otp", "fetch_accounts", "set_active"]
REQUIRED_ENDPOINTS = ["pre_login", "send_otp", "verify_otp", "fetch_accounts", "set_active"]
REQUIRED_MAPPINGS = ["channel_type_id_to_name", "channel_name_to_source"]


def verify(manifest: dict) -> dict:
    problems = []

    methods = set(manifest.get("handler_methods", []))
    for m in REQUIRED_METHODS:
        if m not in methods:
            problems.append(f"handler method missing: {m}()")

    endpoints = set(manifest.get("dispatch_endpoints", []))
    for e in REQUIRED_ENDPOINTS:
        if e not in endpoints:
            problems.append(f"dispatch branch missing for endpoint: {e} (silent 404 risk)")

    mappings = manifest.get("mappings", {})
    for key in REQUIRED_MAPPINGS:
        if not mappings.get(key):
            problems.append(f"mapping table not updated: {key}")

    if not manifest.get("extractor_registered"):
        problems.append("data extractor not registered for this channel")
    if not manifest.get("channel_type_row"):
        problems.append("channel_type DB row missing")

    return {
        "channel_name": manifest.get("channel_name", "<unknown>"),
        "ready": not problems,
        "problems": problems,
    }


def main() -> None:
    manifest = json.load(sys.stdin)
    result = verify(manifest)
    json.dump(result, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")
    sys.exit(0 if result["ready"] else 1)


if __name__ == "__main__":
    main()
