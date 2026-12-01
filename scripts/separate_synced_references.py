#!/usr/bin/env python3
"""Move newly added LinkCode-synced files into reference/, with a dry-run default.

Requires a local Git checkout. Does not infer authorship from timestamps.
Only files first ADDED on/after the cutoff are considered, and only if the
current file contains the exact 'Synced by: LinkCode' marker.
"""
from __future__ import annotations

import argparse
import subprocess
from pathlib import Path


def git(*args: str) -> str:
    return subprocess.check_output(["git", *args], text=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="execute the moves")
    parser.add_argument(
        "--since", default="2026-11-30T00:00:00+01:00",
        help="Git commit timestamp cutoff (default: 30 Nov 2026 Lagos time)",
    )
    args = parser.parse_args()
    root = Path(git("rev-parse", "--show-toplevel").strip())
    if Path.cwd().resolve() != root.resolve():
        parser.error("run from the repository root")
    if git("status", "--porcelain").strip():
        parser.error("working tree must be clean before moving files")

    output = git(
        "log", "--since=" + args.since, "--diff-filter=A",
        "--name-only", "--format=", "--", "python/",
    )
    candidates = sorted(set(output.splitlines()))
    movable = []
    for relative in candidates:
        if not relative.startswith("python/") or not relative.endswith(".py"):
            continue
        source = root / relative
        if not source.is_file():
            continue
        if "Synced by: LinkCode" not in source.read_text(encoding="utf-8"):
            continue
        destination = root / "reference" / Path(relative).name
        if destination.exists():
            raise SystemExit(f"Name collision: {destination}")
        movable.append((relative, str(destination.relative_to(root))))

    for source, target in movable:
        print(f"{source} -> {target}")
        if args.apply:
            (root / "reference").mkdir(exist_ok=True)
            subprocess.run(["git", "mv", "--", source, target], check=True)
    print(f"{len(movable)} eligible synced files; " +
          ("moved and staged" if args.apply else "dry run (no changes)"))
    if args.apply:
        print("Review with git diff --cached --stat, then commit and push.")


if __name__ == "__main__":
    main()
