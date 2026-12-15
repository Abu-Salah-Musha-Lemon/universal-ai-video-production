#!/usr/bin/env python3
"""Build a portable ZIP containing only the Agent Skill folder."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "universal-ai-video-production"
VERSION = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
OUT = ROOT / "dist" / f"universal-ai-video-production-skill-{VERSION}.zip"

if not (SKILL / "SKILL.md").is_file():
    raise SystemExit("Skill folder or SKILL.md not found")
OUT.parent.mkdir(parents=True, exist_ok=True)
if OUT.exists():
    OUT.unlink()
with ZipFile(OUT, "w", ZIP_DEFLATED, compresslevel=9) as archive:
    for path in sorted(SKILL.rglob("*")):
        if path.is_file():
            archive.write(path, path.relative_to(SKILL.parent))
print(f"Built: {OUT.relative_to(ROOT)} ({OUT.stat().st_size:,} bytes)")
