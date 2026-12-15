#!/usr/bin/env python3
"""Run repository-level checks for Universal AI Video Production."""
from pathlib import Path
import hashlib
import json
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "universal-ai-video-production"
VERSION = "1.0.0"
AUTHOR = "Abu Salah Musha Lemon"
errors: list[str] = []

required = [
    ROOT / "README.md", ROOT / "LICENSE", ROOT / "NOTICE.md", ROOT / "VERSION",
    ROOT / "THIRD_PARTY_NOTICES.md", ROOT / "INSTALL.md", ROOT / "TESTING.md",
    ROOT / "CONTRIBUTING.md", ROOT / "CITATION.cff",
    ROOT / ".claude-plugin" / "plugin.json",
    SKILL / "SKILL.md", SKILL / "evals" / "evals.json",
    SKILL / "references", SKILL / "templates", SKILL / "scripts" / "media_qa.py",
]
for path in required:
    if not path.exists():
        errors.append(f"Missing required path: {path.relative_to(ROOT)}")

if (SKILL / "SKILL.md").exists():
    text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    frontmatter = text.split("---", 2)[1] if text.startswith("---\n") and text.count("---") >= 2 else ""
    for token in [f'author: "{AUTHOR}"', f'version: "{VERSION}"', "name: universal-ai-video-production", "description:"]:
        if token not in frontmatter:
            errors.append(f"SKILL.md frontmatter missing: {token}")

for path in [ROOT / ".claude-plugin" / "plugin.json", SKILL / "evals" / "evals.json"]:
    if path.exists():
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            if data.get("version") != VERSION:
                errors.append(f"Version mismatch in {path.relative_to(ROOT)}")
        except Exception as exc:
            errors.append(f"Invalid JSON in {path.relative_to(ROOT)}: {exc}")

if (ROOT / "VERSION").exists() and (ROOT / "VERSION").read_text(encoding="utf-8").strip() != VERSION:
    errors.append("VERSION file does not match repository version")

# Check evaluation data shape and IDs.
evals_path = SKILL / "evals" / "evals.json"
if evals_path.exists():
    try:
        data = json.loads(evals_path.read_text(encoding="utf-8"))
        cases = data.get("evals", [])
        ids = [case.get("id") for case in cases]
        if len(cases) < 10:
            errors.append("At least 10 behavioural evaluation cases are required")
        if len(ids) != len(set(ids)):
            errors.append("Evaluation IDs are not unique")
        for case in cases:
            if not all(k in case for k in ("id", "prompt", "expected_output", "assertions")):
                errors.append(f"Malformed evaluation case: {case.get('id')}")
    except Exception as exc:
        errors.append(f"Could not validate evals.json: {exc}")

# Check local Markdown links across repository docs and skill references.
for md in ROOT.rglob("*.md"):
    if any(part in {".git", "dist", "node_modules"} for part in md.parts):
        continue
    body = md.read_text(encoding="utf-8", errors="replace")
    for target in re.findall(r"!?\[[^\]]*\]\(([^)]+)\)", body):
        target = target.strip().split(" ", 1)[0].strip("<>")
        if target.startswith(("http://", "https://", "#", "mailto:", "data:")):
            continue
        relative = target.split("#", 1)[0]
        if not relative:
            continue
        resolved = (md.parent / relative).resolve()
        if not resolved.exists():
            errors.append(f"Broken local link in {md.relative_to(ROOT)}: {target}")

# The sample MP4 and original source archives must not be accidentally included.
for forbidden in ("MS-Word-MCQ-Align.mp4", "Bangla tech explainer editing-v1.zip", "skills-main.zip", "video.zip"):
    if (ROOT / forbidden).exists():
        errors.append(f"Source/media archive should not be committed: {forbidden}")

manifest_path = ROOT / "PACKAGE-MANIFEST.json"
if manifest_path.exists():
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        if manifest.get("author") != AUTHOR or manifest.get("version") != VERSION:
            errors.append("PACKAGE-MANIFEST.json author/version mismatch")
        if not manifest.get("files"):
            errors.append("PACKAGE-MANIFEST.json file inventory is empty")
    except Exception as exc:
        errors.append(f"Could not parse PACKAGE-MANIFEST.json: {exc}")

if errors:
    print("Repository validation failed:")
    for error in errors:
        print(f" - {error}")
    sys.exit(1)

# Also run the skill-local validator.
result = subprocess.run([sys.executable, str(SKILL / "scripts" / "validate_skill.py")], cwd=ROOT)
if result.returncode:
    sys.exit(result.returncode)
print(f"Repository validation passed for {AUTHOR}, version {VERSION}.")
