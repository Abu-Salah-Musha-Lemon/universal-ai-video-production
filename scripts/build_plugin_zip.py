#!/usr/bin/env python3
"""Build the portable Agent Plugin ZIP for ChatGPT/Codex-compatible hosts."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile
import json

ROOT = Path(__file__).resolve().parents[1]
VERSION = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
MANIFEST = ROOT / "plugin.json"
SKILLS = ROOT / "skills"
OUT = ROOT / "dist" / f"universal-ai-video-production-plugin-{VERSION}.zip"

if not MANIFEST.is_file():
    raise SystemExit("Root plugin.json is missing")
if not (SKILLS / "universal-ai-video-production" / "SKILL.md").is_file():
    raise SystemExit("Expected skill folder or SKILL.md is missing")
manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
if manifest.get("version") != VERSION:
    raise SystemExit("plugin.json version does not match VERSION")

excluded_parts = {".git", ".github", ".claude-plugin", ".agents", "dist", "__pycache__", "node_modules"}
excluded_suffixes = {".pyc", ".pyo"}
OUT.parent.mkdir(parents=True, exist_ok=True)
if OUT.exists():
    OUT.unlink()
with ZipFile(OUT, "w", ZIP_DEFLATED, compresslevel=9) as archive:
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(ROOT)
        if any(part in excluded_parts for part in rel.parts) or path.suffix in excluded_suffixes:
            continue
        if rel.as_posix() == "PACKAGE-MANIFEST.json":
            continue
        archive.write(path, rel.as_posix())

with ZipFile(OUT) as archive:
    names = set(archive.namelist())
    if "plugin.json" not in names:
        raise SystemExit("Built archive has no root plugin.json")
    if "skills/universal-ai-video-production/SKILL.md" not in names:
        raise SystemExit("Built archive has no skill entrypoint")
    if any(name.startswith("Universal-AI-Video-Production-v") for name in names):
        raise SystemExit("Archive unexpectedly contains an enclosing directory")
print(f"Built portable plugin: {OUT.relative_to(ROOT)} ({OUT.stat().st_size:,} bytes)")
