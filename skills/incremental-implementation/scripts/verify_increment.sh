#!/usr/bin/env bash
# Verify one increment before committing: run the test suite, then optional lint.
#
# The system must be green after every increment. This wrapper exits non-zero on the
# first failing step so a broken increment is never committed.
#
# Usage:
#   TEST_CMD='pytest tests/ -q' LINT_CMD='ruff check .' ./verify_increment.sh
#
# TEST_CMD defaults to pytest; LINT_CMD is optional (skipped if unset).
set -euo pipefail

TEST_CMD="${TEST_CMD:-pytest tests/ -q}"
LINT_CMD="${LINT_CMD:-}"

echo "=== Tests: ${TEST_CMD} ==="
eval "$TEST_CMD"

if [ -n "$LINT_CMD" ]; then
  echo "=== Lint: ${LINT_CMD} ==="
  eval "$LINT_CMD"
fi

echo "=== Increment green — safe to commit ==="
