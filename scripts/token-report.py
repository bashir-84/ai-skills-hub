#!/usr/bin/env python3
"""Report skill text sizes by index ID and explicitly selected references."""

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def skill_sections(path):
    match = re.fullmatch(r"---[ \t]*\n(.*?)\n---[ \t]*(?:\n|$)(.*)",
                         path.read_text(encoding="utf-8"), re.S)
    if not match:
        raise ValueError(f"{path}: missing front matter")
    header, body = match.groups()
    fields = []
    for key in ("name", "description"):
        field = re.search(rf"^{key}:[ \t]*(\S[^\n]*)$", header, re.M)
        if not field or field[1].lstrip().startswith(("|", ">")):
            raise ValueError(f"{path}: expected a single-line {key} value")
        fields.append(field[0])
    return "\n".join(fields), body


def counter():
    try:
        import tiktoken

        encoding = tiktoken.get_encoding("o200k_base")
    except (ImportError, OSError, ValueError):
        return "تخمینی — گرد کردن تعداد بایت UTF-8 تقسیم بر ۴ به بالا", (
            lambda value: (len(value.encode("utf-8")) + 3) // 4
        )
    return "tiktoken / o200k_base", lambda value: len(encoding.encode_ordinary(value))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ids", nargs="+", help="Skill IDs from SKILL-INDEX.json")
    parser.add_argument("--ref", action="append", nargs=2, default=[],
                        metavar=("ID", "PATH"), help="Path relative to that skill directory")
    args = parser.parse_args()
    try:
        index = json.loads((ROOT / "SKILL-INDEX.json").read_text(encoding="utf-8"))
        skills = {entry["id"]: entry["main_file"] for entry in index["skills"]}
        selected = dict.fromkeys(args.ids)
        references = {ident: set() for ident in selected}
        for ident, path in args.ref:
            if ident not in selected:
                raise ValueError(f"Reference supplied for unselected skill: {ident}")
            references[ident].add(path)
        method, count = counter()
        print(f"روش شمارش: {method} (حجم متن، نه مصرف نشست)")
        for ident in selected:
            if ident not in skills:
                raise ValueError(f"Unknown skill: {ident}")
            entry = (ROOT / skills[ident]).resolve()
            if not entry.is_relative_to(ROOT):
                raise ValueError(f"{ident}: main file outside repository")
            metadata, body = skill_sections(entry)
            paths = set()
            for path in references[ident]:
                ref = (entry.parent / path).resolve()
                if Path(path).is_absolute() or not ref.is_relative_to(entry.parent) or ref == entry:
                    raise ValueError(f"{ident}: invalid reference path: {path}")
                paths.add(ref)
            total = sum(count(path.read_text(encoding="utf-8")) for path in paths)
            label = " تخمینی" if method.startswith("تخمینی") else ""
            print(f"{ident} | name + description: {count(metadata)}{label}"
                  f" | SKILL.md body: {count(body)}{label}"
                  f" | selected references ({len(paths)}): {total}{label}")
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.exit(1, f"Error: {exc}\n")


if __name__ == "__main__":
    main()
