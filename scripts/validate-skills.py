#!/usr/bin/env python3
"""Validate the skills index; optionally pass an alternate index file."""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main():
    if len(sys.argv) > 2:
        print("Usage: python3 scripts/validate-skills.py [index.json]", file=sys.stderr)
        return 2
    index = Path(sys.argv[1]) if len(sys.argv) == 2 else ROOT / "SKILL-INDEX.json"
    try:
        data = json.loads(index.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        print(f"Invalid index {index}: {exc}", file=sys.stderr)
        return 1
    if not isinstance(data, dict) or not isinstance(data.get("skills"), list):
        print("Index must contain a skills array", file=sys.stderr)
        return 1

    errors = []
    ids = set()

    def check_path(value, label, main_file=False):
        if not isinstance(value, str) or not value.strip():
            errors.append(f"{label}: expected a nonempty path")
            return
        path = Path(value)
        resolved = (ROOT / path).resolve()
        if path.is_absolute() or not resolved.is_relative_to(ROOT):
            errors.append(f"{label}: path outside repository: {value}")
        elif not resolved.is_file():
            errors.append(f"{label}: file missing: {value}")
        if main_file and path.name != "SKILL.md":
            errors.append(f"{label}: main file must be named SKILL.md")

    for number, skill in enumerate(data["skills"], 1):
        label = f"skill {number}"
        if not isinstance(skill, dict):
            errors.append(f"{label}: expected an object")
            continue
        ident = skill.get("id")
        if not isinstance(ident, str) or not ident.strip():
            errors.append(f"{label}: id must be a nonempty string")
        elif ident in ids:
            errors.append(f"{label}: duplicate id: {ident}")
        else:
            ids.add(ident)
        label = f"{label} ({ident})"
        status = skill.get("status")
        if status not in ("pending", "approved"):
            errors.append(f"{label}: invalid status: {status!r}")
        files = skill.get("required_files")
        if not isinstance(files, list):
            errors.append(f"{label}: required_files must be an array")
        else:
            for path in files:
                check_path(path, f"{label} required_files")
        if "main_file" in skill or status == "approved":
            check_path(skill.get("main_file"), f"{label} main_file", status == "approved")
        if status == "approved":
            for field in ("source", "commit", "license"):
                value = skill.get(field)
                if not isinstance(value, str) or not value.strip():
                    errors.append(f"{label}: approved skill requires {field}")
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(f"Valid index: {len(data['skills'])} skill(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
