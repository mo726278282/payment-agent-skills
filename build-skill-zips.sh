#!/usr/bin/env bash
# Package each skill into an Anvita Flow-ready ZIP archive.
#
# Every ZIP contains a single top-level <skill-name>/ folder with SKILL.md,
# scripts/, references/, and assets/ — the exact structure the platform expects
# when you "Select File" on the Service Agent upload. __pycache__/*.pyc are excluded.
#
# Usage:
#   ./build-skill-zips.sh            # build every skill
#   ./build-skill-zips.sh es-log-tracing upi-flow-debug   # build specific skills
#
# Output: dist/<skill-name>.zip
set -euo pipefail

ROOT="$(cd "$(dirname "$0")" && pwd)"
DIST="$ROOT/dist"
SKILLS_DIR="$ROOT/skills"

mkdir -p "$DIST"

if [ "$#" -gt 0 ]; then
  TARGETS=("$@")
else
  TARGETS=()
  for d in "$SKILLS_DIR"/*/; do
    TARGETS+=("$(basename "$d")")
  done
fi

for name in "${TARGETS[@]}"; do
  if [ ! -f "$SKILLS_DIR/$name/SKILL.md" ]; then
    echo "skip: $name (no SKILL.md)" >&2
    continue
  fi
  rm -f "$DIST/$name.zip"
  ( cd "$SKILLS_DIR" && zip -rq "$DIST/$name.zip" "$name" -x '*/__pycache__/*' '*.pyc' )
  echo "built dist/$name.zip"
done
