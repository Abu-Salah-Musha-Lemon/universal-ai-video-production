#!/usr/bin/env python3
"""Refresh PACKAGE-MANIFEST.json file inventory and SHA-256 hashes."""
from pathlib import Path
import hashlib, json
ROOT = Path(__file__).resolve().parents[1]
manifest_path = ROOT / "PACKAGE-MANIFEST.json"
manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
manifest["version"] = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
manifest["author"] = "Abu Salah Musha Lemon"
manifest["file_count"] = 0
excluded = {".git", "dist", "__pycache__", "node_modules"}
files = []
for path in sorted(ROOT.rglob("*")):
    if not path.is_file() or path == manifest_path:
        continue
    rel = path.relative_to(ROOT)
    if any(part in excluded for part in rel.parts) or path.suffix in {".pyc", ".pyo"}:
        continue
    data = path.read_bytes()
    files.append({"path": rel.as_posix(), "size": len(data), "sha256": hashlib.sha256(data).hexdigest()})
manifest["files"] = files
manifest["file_count"] = len(files)
manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"Updated package manifest: {len(files)} files")
