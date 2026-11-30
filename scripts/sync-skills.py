#!/usr/bin/env python3
"""Sync the Hub test profile. Preview by default; apply with --apply.

A differing destination is safe to update only if it matches the last
committed central copy. Other differences require manual reconciliation.
Only indexed required files are managed; extra files are preserved.
"""

import argparse
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def checked(relative):
    path = Path(relative)
    if path.is_absolute() or ".." in path.parts:
        raise ValueError(f"Invalid Hub path: {relative}")
    current = ROOT
    for part in path.parts:
        current /= part
        if current.is_symlink():
            raise ValueError(f"Symlink is not allowed: {current.relative_to(ROOT)}")
    return current


def read_json(relative):
    return json.loads(checked(relative).read_text(encoding="utf-8"))


def plan():
    index = read_json("SKILL-INDEX.json")["skills"]
    profile = read_json("profiles/hub-test.json")["skills"]
    changes = []
    conflicts = []
    for ident in dict.fromkeys(profile):
        if not isinstance(ident, str) or not re.fullmatch(r"[a-z0-9][a-z0-9-]*", ident):
            raise ValueError(f"Invalid skill ID: {ident!r}")
        matches = [entry for entry in index if entry["id"] == ident]
        if len(matches) != 1 or matches[0]["status"] != "approved":
            raise ValueError(f"{ident}: expected one approved index entry")
        entry = matches[0]
        base = checked(Path("skills") / ident)
        destination = checked(Path(".agents/skills") / ident)
        for item in dict.fromkeys([entry["main_file"], *entry["required_files"]]):
            source = checked(item)
            if not source.is_relative_to(base) or not source.is_file():
                raise ValueError(f"{ident}: invalid or missing source file: {item}")
            target = checked((destination / source.relative_to(base)).relative_to(ROOT))
            label = target.relative_to(ROOT)
            content = source.read_bytes()
            if any(parent.exists() and not parent.is_dir() for parent in target.parents):
                conflicts.append((label, "parent is not a directory"))
            elif not target.exists():
                changes.append(("ADD", label, content))
            elif not target.is_file():
                conflicts.append((label, "destination is not a file"))
            else:
                existing = target.read_bytes()
                if existing == content:
                    continue
                baseline = subprocess.run(
                    ["git", "show", f"HEAD:{source.relative_to(ROOT).as_posix()}"],
                    cwd=ROOT, capture_output=True, check=False,
                )
                if baseline.returncode == 0 and baseline.stdout == existing:
                    changes.append(("UPDATE", label, content))
                else:
                    conflicts.append((label, "destination differs from the committed central copy"))
    return changes, conflicts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="Apply a conflict-free plan")
    args = parser.parse_args()
    try:
        changes, conflicts = plan()
        for action, path, _ in changes:
            print(f"{action} {path}")
        for path, reason in conflicts:
            print(f"CONFLICT {path}: {reason}")
        print(f"{'Apply' if args.apply else 'Dry-run'}: "
              f"{sum(action == 'ADD' for action, _, _ in changes)} additions, "
              f"{sum(action == 'UPDATE' for action, _, _ in changes)} updates, "
              f"{len(conflicts)} conflicts")
        if conflicts:
            return 1
        if args.apply:
            for action, relative, content in changes:
                target = checked(relative)
                target.parent.mkdir(parents=True, exist_ok=True)
                with target.open("xb" if action == "ADD" else "wb") as stream:
                    stream.write(content)
        return 0
    except (OSError, ValueError, TypeError, KeyError) as exc:
        parser.exit(1, f"ERROR: {exc}\n")


if __name__ == "__main__":
    raise SystemExit(main())
