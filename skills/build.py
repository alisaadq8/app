#!/usr/bin/env python3
"""Validate every skill in this folder and build the files to install it.

    python3 skills/build.py

Writes, for each skill folder that has a SKILL.md:
  dist/claude/<name>.zip   upload to Claude (Settings > Skills)
  dist/gemini/<name>.txt   name, description and instructions to paste into a Gemini skill
"""
import re
import sys
import zipfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"


def read_skill(folder: Path):
    text = (folder / "SKILL.md").read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        raise ValueError("no YAML frontmatter")
    meta = yaml.safe_load(m.group(1))
    return meta, m.group(2).strip() + "\n"


def check(folder: Path, meta: dict):
    name, desc = meta.get("name", ""), meta.get("description", "")
    problems = []
    if name != folder.name:
        problems.append(f"name '{name}' differs from folder '{folder.name}'")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
        problems.append("name must be kebab-case, 64 characters or fewer")
    if not desc or len(desc) > 1024 or "<" in desc or ">" in desc:
        problems.append("description must be 1-1024 characters with no angle brackets")
    extra = set(meta) - {"name", "description", "license", "allowed-tools", "metadata", "compatibility"}
    if extra:
        problems.append(f"unexpected frontmatter keys: {sorted(extra)}")
    extra_meta = meta.get("metadata") or {}
    needed = ("ar-name",) if claude_only(meta) else ("ar-name", "gemini-description")
    for key in needed:
        if not extra_meta.get(key):
            problems.append(f"metadata.{key} is missing")
    return problems


def claude_only(meta: dict) -> bool:
    """Skills that drive Claude tools (Higgsfield) have no Gemini version."""
    return str((meta.get("metadata") or {}).get("claude-only", "")).lower() == "true"


def main():
    folders = sorted(p.parent for p in ROOT.glob("*/SKILL.md") if p.parent.name != "dist")
    failed = False
    (DIST / "claude").mkdir(parents=True, exist_ok=True)
    (DIST / "gemini").mkdir(parents=True, exist_ok=True)
    for folder in folders:
        meta, body = read_skill(folder)
        problems = check(folder, meta)
        if problems:
            failed = True
            print(f"FAIL {folder.name}: " + "; ".join(problems))
            continue
        with zipfile.ZipFile(DIST / "claude" / f"{folder.name}.zip", "w", zipfile.ZIP_DEFLATED) as z:
            for f in sorted(folder.rglob("*")):
                if f.is_file() and "__pycache__" not in f.parts:
                    z.write(f, f.relative_to(folder.parent))
        extra = meta["metadata"]
        gemini_file = DIST / "gemini" / f"{folder.name}.txt"
        if claude_only(meta):
            gemini_file.unlink(missing_ok=True)
        else:
            gemini_file.write_text(
                f"الاسم:\n{extra['ar-name']}\n\n"
                f"الوصف:\n{extra['gemini-description']}\n\n"
                f"التعليمات:\n{body}",
                encoding="utf-8",
            )
        print(f"ok   {folder.name}: {len(body.split())} words" + (" (Claude only)" if claude_only(meta) else ""))
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
