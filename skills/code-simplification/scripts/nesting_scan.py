#!/usr/bin/env python3
"""Flag deeply nested or overlong functions in a Python file.

Parses a Python source file with the ast module and reports each function whose
maximum nesting depth exceeds MAX_DEPTH or whose length exceeds MAX_LINES. These
are the prime targets for the "reduce nesting" and "one function, one job" axes.
Deterministic — no network access.

Usage:
  python3 nesting_scan.py path/to/file.py [--max-depth N] [--max-lines N]
"""

import argparse
import ast
import json
import sys

NESTING_NODES = (ast.If, ast.For, ast.While, ast.With, ast.Try, ast.AsyncFor, ast.AsyncWith)


def max_depth(node, depth=0) -> int:
    best = depth
    for child in ast.iter_child_nodes(node):
        child_depth = depth + 1 if isinstance(child, NESTING_NODES) else depth
        best = max(best, max_depth(child, child_depth))
    return best


def scan(source: str, max_allowed_depth: int, max_allowed_lines: int) -> dict:
    tree = ast.parse(source)
    offenders = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            depth = max_depth(node)
            end = getattr(node, "end_lineno", node.lineno)
            length = end - node.lineno + 1
            issues = []
            if depth > max_allowed_depth:
                issues.append(f"nesting depth {depth} > {max_allowed_depth}")
            if length > max_allowed_lines:
                issues.append(f"length {length} lines > {max_allowed_lines}")
            if issues:
                offenders.append(
                    {"function": node.name, "line": node.lineno, "issues": issues}
                )
    return {"clean": not offenders, "offenders": offenders}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("path")
    parser.add_argument("--max-depth", type=int, default=3)
    parser.add_argument("--max-lines", type=int, default=50)
    args = parser.parse_args()

    with open(args.path, encoding="utf-8") as f:
        source = f.read()

    result = scan(source, args.max_depth, args.max_lines)
    json.dump(result, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")
    sys.exit(0 if result["clean"] else 1)


if __name__ == "__main__":
    main()
