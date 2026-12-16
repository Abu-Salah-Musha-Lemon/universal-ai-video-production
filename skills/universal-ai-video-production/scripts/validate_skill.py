#!/usr/bin/env python3
"""Validate the portable Agent Skill folder and its local references."""
from pathlib import Path
import json
import re
import sys

root = Path(__file__).resolve().parents[1]
errors = []
required = [
    root / "SKILL.md",
    root / "references",
    root / "templates",
    root / "agents" / "openai.yaml",
    root / "evals" / "evals.json",
    root / "scripts" / "media_qa.py",
    root / "scripts" / "timeline_qa.py",
    root / "scripts" / "render_assembly.py",
    root / "templates" / "timeline.json",
    root / "references" / "audio-first-timeline.md",
    root / "references" / "cinematic-direction.md",
]
for path in required:
    if not path.exists():
        errors.append(f"Missing required path: {path.relative_to(root)}")

skill = root / "SKILL.md"
if skill.exists():
    text = skill.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        errors.append("SKILL.md must begin with YAML frontmatter")
    parts = text.split("---", 2)
    frontmatter = parts[1] if len(parts) == 3 else ""
    version_match = re.search(r'^\s+version:\s+["\']([^"\']+)["\']\s*$', frontmatter, re.MULTILINE)
    version = version_match.group(1) if version_match else ""
    for field in ("name:", "description:", "license:", "metadata:", "author:", f'version: "{version}"'):
        if field not in frontmatter:
            errors.append(f"Missing frontmatter field: {field}")
    for mode in ("/script", "/video", "/review", "/style", "/repurpose"):
        if mode not in text:
            errors.append(f"Missing documented operating mode: {mode}")

# Validate local Markdown links throughout the skill.
for md in root.rglob("*.md"):
    body = md.read_text(encoding="utf-8", errors="replace")
    for target in re.findall(r"!?\[[^\]]*\]\(([^)]+)\)", body):
        target = target.strip().split(" ", 1)[0].strip("<>")
        if target.startswith(("http://", "https://", "#", "mailto:", "data:")):
            continue
        local = (md.parent / target.split("#", 1)[0]).resolve()
        if target.split("#", 1)[0] and not local.exists():
            errors.append(f"Broken local link in {md.relative_to(root)}: {target}")

# Validate evaluation cases.
evals_path = root / "evals" / "evals.json"
if evals_path.exists():
    try:
        data = json.loads(evals_path.read_text(encoding="utf-8"))
        cases = data.get("evals", [])
        if data.get("skill_name") != "universal-ai-video-production":
            errors.append("evals.json has an unexpected skill_name")
        if data.get("version") != version:
            errors.append(f"evals.json version must match {version}")
        if len(cases) < 10:
            errors.append("Expected at least 10 behavioural evaluation cases")
        ids = [case.get("id") for case in cases]
        if len(ids) != len(set(ids)):
            errors.append("Evaluation case IDs must be unique")
        for case in cases:
            for key in ("id", "prompt", "expected_output", "assertions"):
                if key not in case:
                    errors.append(f"Evaluation case {case.get('id')} missing {key}")
    except Exception as exc:
        errors.append(f"Could not parse evals.json: {exc}")

if errors:
    print("\n".join("ERROR: " + error for error in errors))
    sys.exit(1)
print("Skill validation passed: structure, metadata, modes, local links, and evaluation cases are valid.")
