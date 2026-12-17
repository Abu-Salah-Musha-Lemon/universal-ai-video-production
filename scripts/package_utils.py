"""Shared deterministic archive builder and local structural validator.

No network calls or third-party dependencies. Validation does not simulate a host importer.
"""
from pathlib import Path, PurePosixPath
import hashlib
import json
import re
import stat
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
SKILL_NAME = "universal-ai-video-production"
SKILL = ROOT / "skills" / SKILL_NAME
VERSION = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
AUTHOR = "Abu Salah Musha Lemon"
SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
PLUGIN_SKILL = f"skills/{SKILL_NAME}/SKILL.md"
SKILL_ENTRY = f"{SKILL_NAME}/SKILL.md"
EXCLUDED_PARTS = {
    ".git", ".github", ".claude-plugin", ".agents", "dist", "build",
    "__pycache__", "node_modules", ".venv", "venv", ".pytest_cache",
    ".cache", ".idea", ".vscode", "qa-output",
}
FORBIDDEN_SUFFIXES = {".pyc", ".pyo", ".zip", ".mp4", ".mov", ".mkv", ".pem", ".key"}
# Keep the known-working v1.0.1 plugin profile: source-control metadata is
# not a second plugin manifest. The repository retains Claude Code support.
ROOT_FILES = {
    ".editorconfig", ".gitattributes", ".gitignore", "AUTHORS.md",
    "CHANGELOG.md", "CITATION.cff", "CODE_OF_CONDUCT.md", "CONTRIBUTING.md",
    "INSTALL.md", "LICENSE", "NOTICE.md", "README.md", "SECURITY.md",
    "SOURCE-MAPPING.md", "SUPPORT.md", "TESTING.md", "THIRD_PARTY_NOTICES.md",
    "UPSTREAMS.md", "VERSION", "plugin.json",
}
ROOT_DIRS = {"docs", "scripts", "skills", "tests"}

class PackageError(ValueError):
    pass

def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def forbidden(name):
    path = PurePosixPath(name)
    return (any(part in EXCLUDED_PARTS or part.startswith(".env") or
                part in {".DS_Store", "Thumbs.db"} or part.endswith("_qa")
                for part in path.parts) or path.suffix.lower() in FORBIDDEN_SUFFIXES)

def source_files(kind, root=ROOT):
    root = Path(root)
    base = root if kind == "plugin" else root / "skills"
    start = root if kind == "plugin" else base / SKILL_NAME
    files = {}
    for path in sorted(start.rglob("*")):
        if path.is_symlink():
            raise PackageError(f"Symlink is not allowed in source: {path}")
        if not path.is_file():
            continue
        rel = path.relative_to(base).as_posix()
        if forbidden(rel):
            continue
        if kind == "plugin" and not (rel in ROOT_FILES or rel.split("/")[0] in ROOT_DIRS):
            continue
        files[rel] = path
    return files

def archive_path(kind, root=ROOT, version=VERSION):
    return Path(root) / "dist" / f"{SKILL_NAME}-{kind}-{version}.zip"

def write_archive(out, files):
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_suffix(".tmp")
    try:
        with ZipFile(tmp, "w", compression=ZIP_DEFLATED, compresslevel=9) as z:
            for name, source in sorted(files.items()):
                info = ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
                info.create_system = 3
                info.external_attr = (stat.S_IFREG | 0o644) << 16
                info.compress_type = ZIP_DEFLATED
                z.writestr(info, Path(source).read_bytes(), compresslevel=9)
        tmp.replace(out)
    finally:
        tmp.unlink(missing_ok=True)

def validate_archive(path, kind, *, expected_version=VERSION, compare_source=False, root=ROOT):
    """Return verified file count; raise PackageError with actionable detail."""
    if kind not in {"plugin", "skill"}:
        raise PackageError("Unknown package kind")
    try:
        with ZipFile(path) as z:
            files = {}
            normalized = set()
            for info in z.infolist():
                # ZipInfo.filename is normalized by Python on Windows and truncates
                # NUL bytes on all platforms. Validate the original central-directory
                # name so unsafe raw paths cannot become apparently safe after parsing.
                name = info.orig_filename
                clean = name[:-1] if name.endswith("/") else name
                parts = clean.split("/")
                if not clean or "\\" in name or name.startswith("/") or any(
                    not p or p in {".", ".."} or ":" in p or any(ord(c)<32 for c in p)
                    for p in parts
                ):
                    raise PackageError(f"Unsafe archive path: {name!r}")
                if name != info.filename:
                    raise PackageError(f"Unsafe archive path: {name!r} (normalized by ZIP reader)")
                key = clean.casefold()
                if key in normalized:
                    raise PackageError(f"Duplicate or case-conflicting path: {name}")
                normalized.add(key)
                mode = (info.external_attr >> 16) & 0o170000
                if mode == stat.S_IFLNK:
                    raise PackageError(f"Symlink is not allowed: {name}")
                if info.flag_bits & 1:
                    raise PackageError(f"Encrypted entry is not allowed: {name}")
                if not info.is_dir():
                    files[name] = info
            names = set(files)
            entry = PLUGIN_SKILL if kind == "plugin" else SKILL_ENTRY
            if kind == "plugin" and "plugin.json" not in names:
                if any(n.endswith("/plugin.json") for n in names):
                    raise PackageError("plugin.json is not at the ZIP root: this looks like a GitHub source archive. Download the plugin ZIP from Releases (Assets), not Code > Download ZIP or Source code (zip).")
                raise PackageError("Missing root plugin.json; choose the portable plugin ZIP, not the skill-only ZIP.")
            if entry not in names:
                raise PackageError(f"Missing expected skill entrypoint: {entry}; check ZIP layout.")
            if kind == "skill" and any(not n.startswith(f"{SKILL_NAME}/") for n in names):
                raise PackageError("Standalone skill ZIP must contain only one named skill folder.")
            if kind == "plugin":
                if any(not (n in ROOT_FILES or n.split("/")[0] in ROOT_DIRS) for n in names):
                    raise PackageError("Unexpected top-level file/directory in portable plugin ZIP")
                manifest = json.loads(z.read("plugin.json"))
                if (manifest.get("$schema"), manifest.get("name"), manifest.get("version"),
                    manifest.get("author", {}).get("name")) != (SCHEMA, SKILL_NAME, expected_version, AUTHOR):
                    raise PackageError("Root plugin.json has wrong schema/name/version/author")
                if not isinstance(manifest.get("description"), str) or not manifest["description"].strip():
                    raise PackageError("Missing plugin description")
                if not manifest.get("extensions", {}).get("com.openai", {}).get("interface", {}).get("displayName"):
                    raise PackageError("Missing OpenAI display name")
                if "VERSION" not in names or z.read("VERSION").decode().strip() != expected_version:
                    raise PackageError("Missing or inconsistent VERSION")
            for n in names:
                if forbidden(n):
                    raise PackageError(f"Excluded file found in package: {n}")
            md = z.read(entry).decode("utf-8")
            if not md.startswith("---\n") or md.count("---") < 2:
                raise PackageError("Missing skill frontmatter")
            front = md.split("---", 2)[1]
            for token in (f"name: {SKILL_NAME}", f'version: "{expected_version}"', f'author: "{AUTHOR}"'):
                if token not in front:
                    raise PackageError(f"Skill metadata mismatch: {token}")
            prefix = entry.rsplit("/", 1)[0]
            required = {"NOTICE.md", "LICENSES/marketingskills-MIT.txt", "agents/openai.yaml",
                        "evals/evals.json", "scripts/media_qa.py", "references/production-pipeline.md",
                        "templates/storyboard.csv"}
            if re.fullmatch(r"\d+\.\d+\.\d+", expected_version) and tuple(map(int, expected_version.split("."))) >= (1, 1, 0):
                required.update({"templates/timeline.json", "scripts/timeline_qa.py",
                                 "scripts/render_assembly.py", "references/audio-first-timeline.md",
                                 "references/cinematic-direction.md"})
            missing = {f"{prefix}/{n}" for n in required} - names
            if missing:
                raise PackageError(f"Required skill files missing: {sorted(missing)}")
            evals = json.loads(z.read(f"{prefix}/evals/evals.json"))
            if evals.get("version") != expected_version:
                raise PackageError("Evaluation version mismatch")
            bad = z.testzip()
            if bad:
                raise PackageError(f"ZIP CRC failed: {bad}")
            if compare_source:
                expected = source_files(kind, root)
                if names != set(expected):
                    raise PackageError(f"Source inventory mismatch: missing {sorted(set(expected)-names)}, extra {sorted(names-set(expected))}")
                for name, src in expected.items():
                    if z.read(name) != src.read_bytes():
                        raise PackageError(f"Archive bytes differ from source: {name}")
            return len(files)
    except PackageError:
        raise
    except (OSError, ValueError, RuntimeError, AttributeError, TypeError, KeyError, EOFError, UnicodeError) as e:
        raise PackageError(f"Invalid ZIP or metadata: {e}") from e
    except Exception as e:
        # zipfile.BadZipFile is not an OSError.
        raise PackageError(f"Could not validate archive: {e}") from e

def build(kind):
    if not re.fullmatch(r"\d+\.\d+\.\d+", VERSION):
        raise PackageError("VERSION must be a numeric semantic version")
    out = archive_path(kind)
    write_archive(out, source_files(kind))
    count = validate_archive(out, kind, compare_source=True)
    print(f"Built {out.relative_to(ROOT)} ({count} files, {out.stat().st_size:,} bytes)")
    return out
