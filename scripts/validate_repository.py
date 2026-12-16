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
VERSION = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
AUTHOR = "Abu Salah Musha Lemon"
errors: list[str] = []

required = [
    ROOT / "README.md", ROOT / "LICENSE", ROOT / "NOTICE.md", ROOT / "VERSION",
    ROOT / "THIRD_PARTY_NOTICES.md", ROOT / "INSTALL.md", ROOT / "TESTING.md",
    ROOT / "CONTRIBUTING.md", ROOT / "CITATION.cff",
    ROOT / ".claude-plugin" / "plugin.json", ROOT / "plugin.json",
    ROOT / ".agents" / "plugins" / "marketplace.json", ROOT / "scripts" / "build_plugin_zip.py",
    ROOT / "docs" / "openai-plugin-install.md", ROOT / "docs" / "apply-v1.1.0-update.md",
    ROOT / "scripts" / "package_utils.py", ROOT / "scripts" / "validate_package.py",
    ROOT / "scripts" / "build_release.py", ROOT / "docs" / "packaging-troubleshooting.md",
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

for path in [ROOT / ".claude-plugin" / "plugin.json", ROOT / "plugin.json", SKILL / "evals" / "evals.json"]:
    if path.exists():
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            if data.get("version") != VERSION:
                errors.append(f"Version mismatch in {path.relative_to(ROOT)}")
        except Exception as exc:
            errors.append(f"Invalid JSON in {path.relative_to(ROOT)}: {exc}")


# Validate portable Agent Plugins manifest and marketplace source.
portable_manifest_path = ROOT / "plugin.json"
if portable_manifest_path.exists():
    try:
        portable = json.loads(portable_manifest_path.read_text(encoding="utf-8"))
        if portable.get("$schema") != "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json":
            errors.append("plugin.json must declare the Agent Plugins 1.0.0 schema")
        if portable.get("name") != "universal-ai-video-production":
            errors.append("plugin.json has an unexpected plugin name")
        if portable.get("version") != VERSION:
            errors.append("plugin.json version does not match VERSION")
        if not portable.get("description") or not portable.get("author", {}).get("name"):
            errors.append("plugin.json requires description and author.name")
        if portable.get("repository") != "https://github.com/Abu-Salah-Musha-Lemon/universal-ai-video-production":
            errors.append("plugin.json repository URL does not match the project")
        if not (ROOT / "skills" / "universal-ai-video-production" / "SKILL.md").is_file():
            errors.append("Portable plugin is missing its root skills entrypoint")
        openai = portable.get("extensions", {}).get("com.openai", {})
        if not openai.get("interface", {}).get("displayName"):
            errors.append("plugin.json is missing OpenAI interface displayName")
    except Exception as exc:
        errors.append(f"Invalid portable plugin manifest: {exc}")

marketplace_path = ROOT / ".agents" / "plugins" / "marketplace.json"
if marketplace_path.exists():
    try:
        marketplace = json.loads(marketplace_path.read_text(encoding="utf-8"))
        entries = marketplace.get("plugins", [])
        if not any(e.get("name") == "universal-ai-video-production" and e.get("source", {}).get("url") == "https://github.com/Abu-Salah-Musha-Lemon/universal-ai-video-production" for e in entries):
            errors.append("Marketplace must point to this plugin repository root")
    except Exception as exc:
        errors.append(f"Invalid marketplace manifest: {exc}")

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
        inventory = manifest.get("files", [])
        if not inventory:
            errors.append("PACKAGE-MANIFEST.json file inventory is empty")
        if manifest.get("file_count") != len(inventory):
            errors.append("PACKAGE-MANIFEST.json file_count does not match inventory")
        for item in inventory:
            file_path = ROOT / item.get("path", "")
            if not file_path.is_file():
                errors.append(f"PACKAGE-MANIFEST.json references missing file: {item.get('path')}")
                continue
            data = file_path.read_bytes()
            if len(data) != item.get("size") or hashlib.sha256(data).hexdigest() != item.get("sha256"):
                errors.append(f"PACKAGE-MANIFEST.json integrity mismatch: {item.get('path')}")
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
