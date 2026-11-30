#!/usr/bin/env python3
"""Preview or import a GitHub skill at an immutable commit."""
import argparse
import io
import json
import os
import re
import shutil
import tarfile
import tempfile
import urllib.request
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("repository")
    p.add_argument("commit")
    p.add_argument("skill_path")
    p.add_argument("--apply", action="store_true")
    a = p.parse_args()
    try:
        match = re.fullmatch(r"https://github\.com/([\w.-]+)/([\w.-]+?)(?:\.git)?/?", a.repository)
        if not match or not re.fullmatch(r"[0-9a-fA-F]{40}", a.commit):
            raise ValueError("Provide a GitHub HTTPS repository URL and a full 40-character commit")
        path = PurePosixPath(a.skill_path)
        if path.is_absolute() or not path.parts or any(x in (".", "..") for x in path.parts) or str(path) != a.skill_path:
            raise ValueError("Provide a normalized repository-relative skill folder")
        ident = path.name
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", ident):
            raise ValueError("Skill folder name must be a lowercase skill ID")
        index_path = ROOT / "SKILL-INDEX.json"
        original = index_path.read_bytes()
        index = json.loads(original)
        target = ROOT / "skills" / ident
        if any(s["id"] == ident for s in index["skills"]) or target.exists() or target.is_symlink():
            raise ValueError(f"Conflict: {ident} already exists")
        url = f"https://api.github.com/repos/{match[1]}/{match[2]}/tarball/{a.commit}"
        request = urllib.request.Request(url, headers={"User-Agent": "AI-Skills-Hub"})
        with urllib.request.urlopen(request, timeout=60) as response:
            archive = response.read(64 * 1024 * 1024 + 1)
        if len(archive) > 64 * 1024 * 1024:
            raise ValueError("Source archive exceeds 64 MiB")
        files = {}
        licenses = {}
        with tarfile.open(fileobj=io.BytesIO(archive), mode="r:gz") as tar:
            for member in tar:
                parts = PurePosixPath(member.name).parts
                if len(parts) < 2:
                    continue
                rel = PurePosixPath(*parts[1:])
                inside = rel == path or path in rel.parents
                if inside and not (member.isfile() or member.isdir()):
                    raise ValueError(f"Unsupported source entry: {rel}")
                if member.isfile() and inside:
                    if ".." in rel.parts:
                        raise ValueError(f"Unsafe source entry: {rel}")
                    files[str(rel.relative_to(path))] = tar.extractfile(member).read()
                if member.isfile() and len(rel.parts) == 1 and rel.name.lower() in ("license", "license.md", "license.txt", "copying"):
                    licenses[rel.name] = tar.extractfile(member).read()
        if "SKILL.md" not in files:
            raise ValueError("Selected folder has no SKILL.md")
        if not licenses and not any(PurePosixPath(x).name.lower() in ("license", "license.md", "license.txt", "copying") for x in files):
            raise ValueError("No license found in package or repository root")
        for name, content in licenses.items():
            if name in files and files[name] != content:
                raise ValueError(f"License collision: {name}")
            files[name] = content
        print(f"Skill: {ident}\nSource: {a.repository}\nCommit: {a.commit}\nFiles:")
        for name in sorted(files):
            print(f"  {name}")
        if not a.apply:
            print("Preview only; pass --apply to import.")
            return
        entry = {"id": ident, "summary": "Pending review", "source": a.repository,
                 "commit": a.commit.lower(), "main_file": f"skills/{ident}/SKILL.md",
                 "license": "Pending review", "dependencies": ["Unknown; review required"],
                 "required_files": [f"skills/{ident}/{name}" for name in sorted(files)],
                 "status": "pending", "source_path": str(path)}
        with tempfile.TemporaryDirectory(prefix=".import-", dir=ROOT / "skills") as tmp:
            staging = Path(tmp) / ident
            staging.mkdir()
            for name, content in files.items():
                dest = staging / name
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(content)
            index["skills"].append(entry)
            new_index = Path(tmp) / "index.json"
            new_index.write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            if index_path.read_bytes() != original or target.exists():
                raise ValueError("Index or destination changed during import")
            os.rename(staging, target)
            try:
                os.replace(new_index, index_path)
            except BaseException:
                shutil.rmtree(target)
                raise
        print("Imported with status pending.")
    except (OSError, ValueError, KeyError, tarfile.TarError) as exc:
        p.exit(1, f"ERROR: {exc}\n")


if __name__ == "__main__":
    main()
