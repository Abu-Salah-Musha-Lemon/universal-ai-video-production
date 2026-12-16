"""Regression tests for the packaging failure reported by the author."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo
import json
import shutil
import stat
import sys
import tempfile
import unittest
import warnings
import zipfile
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from package_utils import (SKILL_NAME, VERSION, PLUGIN_SKILL, SKILL_ENTRY,
    PackageError, source_files, validate_archive, write_archive, digest)

class PackageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.dir = Path(cls.temp.name)
        cls.plugin = cls.dir / "plugin.zip"
        cls.skill = cls.dir / "skill.zip"
        write_archive(cls.plugin, source_files("plugin"))
        write_archive(cls.skill, source_files("skill"))

    @classmethod
    def tearDownClass(cls):
        cls.temp.cleanup()

    def variant(self, name, changes=None, wrapper=None, extra=None):
        changes = changes or {}
        target = self.dir / name
        with ZipFile(self.plugin) as original, ZipFile(target, "w") as out:
            for item in original.namelist():
                data = changes.get(item, original.read(item))
                if data is not None:
                    out.writestr(f"{wrapper}/{item}" if wrapper else item, data)
            if extra:
                for item, data in extra:
                    with warnings.catch_warnings():
                        warnings.simplefilter("ignore", UserWarning)
                        out.writestr(item, data)
        return target

    def test_plugin_flat_layout_and_exact_source_bytes(self):
        self.assertEqual(validate_archive(self.plugin, "plugin", compare_source=True), len(source_files("plugin")))
        with ZipFile(self.plugin) as z:
            self.assertIn("plugin.json", z.namelist())
            self.assertIn(PLUGIN_SKILL, z.namelist())
            self.assertNotIn(".claude-plugin/plugin.json", z.namelist())

    def test_standalone_skill_layout_and_exact_source_bytes(self):
        self.assertEqual(validate_archive(self.skill, "skill", compare_source=True), len(source_files("skill")))
        with ZipFile(self.skill) as z:
            self.assertIn(SKILL_ENTRY, z.namelist())
            self.assertNotIn("plugin.json", z.namelist())

    def test_reject_github_code_download_zip(self):
        path = self.variant("github-source.zip", wrapper=f"{SKILL_NAME}-main")
        with self.assertRaisesRegex(PackageError, "GitHub source archive"):
            validate_archive(path, "plugin")

    def test_skill_zip_is_not_portable_plugin(self):
        with self.assertRaisesRegex(PackageError, "skill-only"):
            validate_archive(self.skill, "plugin")

    def test_plugin_is_not_skill_only(self):
        with self.assertRaises(PackageError):
            validate_archive(self.plugin, "skill")

    def test_missing_entrypoint(self):
        with self.assertRaisesRegex(PackageError, "Missing expected skill"):
            validate_archive(self.variant("missing-entry.zip", {PLUGIN_SKILL: None}), "plugin")

    def test_missing_reference(self):
        path = f"skills/{SKILL_NAME}/references/production-pipeline.md"
        with self.assertRaisesRegex(PackageError, "Required skill files missing"):
            validate_archive(self.variant("missing-ref.zip", {path: None}), "plugin")

    def test_mismatched_manifest_version(self):
        with ZipFile(self.plugin) as z:
            manifest = json.loads(z.read("plugin.json"))
        manifest["version"] = "0.0.0"
        with self.assertRaisesRegex(PackageError, "wrong schema/name/version/author"):
            validate_archive(self.variant("wrong-version.zip", {"plugin.json": json.dumps(manifest)}), "plugin")

    def test_invalid_json(self):
        with self.assertRaises(PackageError):
            validate_archive(self.variant("invalid-json.zip", {"plugin.json": "not json"}), "plugin")

    @staticmethod
    def raw_entry(name):
        # ZipInfo.__init__ normalizes backslashes on Windows and strips NUL
        # on all platforms. Deliberately preserve the original bytes so this
        # fixture tests the validator, rather than the ZIP writer sanitizer.
        info = ZipInfo(name)
        info.filename = name
        return info

    def test_reject_path_traversal_absolute_and_backslash(self):
        for i, n in enumerate(["../evil.py", "/absolute.txt", "skills\\evil.txt", "C:/file"]):
            path = self.variant(f"unsafe{i}.zip", extra=[(self.raw_entry(n), b"x")])
            with self.subTest(path=n):
                with ZipFile(path) as z:
                    self.assertIn(n, [i.orig_filename for i in z.infolist()])
                with self.assertRaisesRegex(PackageError, "Unsafe archive path"):
                    validate_archive(path, "plugin")

    def test_reject_raw_backslash_after_windows_normalization(self):
        raw = "skills\\evil.txt"
        path = self.variant("raw-backslash.zip", extra=[(self.raw_entry(raw), b"x")])
        # CPython uses os.sep in ZipInfo; reproduce Windows normalization
        # explicitly, including on the Linux CI runner.
        with patch.object(zipfile.os, "sep", "\\"):
            with ZipFile(path) as z:
                entry = next(i for i in z.infolist() if i.orig_filename == raw)
                self.assertEqual(entry.filename, "skills/evil.txt")
            with self.assertRaisesRegex(PackageError, "Unsafe archive path"):
                validate_archive(path, "plugin")

    def test_reject_raw_nul_after_filename_truncation(self):
        raw = "skills/evil.txt" + chr(0) + ".hidden"
        path = self.variant("raw-nul.zip", extra=[(self.raw_entry(raw), b"x")])
        with ZipFile(path) as z:
            entry = next(i for i in z.infolist() if i.orig_filename == raw)
            self.assertEqual(entry.filename, "skills/evil.txt")
        with self.assertRaisesRegex(PackageError, "Unsafe archive path"):
            validate_archive(path, "plugin")

    def test_reject_multiple_trailing_slashes(self):
        path = self.variant("double-slash.zip", extra=[(self.raw_entry("skills//"), b"")])
        with self.assertRaisesRegex(PackageError, "Unsafe archive path"):
            validate_archive(path, "plugin")

    def test_reject_duplicate_and_case_conflict(self):
        for i, n in enumerate(["plugin.json", "PLUGIN.JSON"]):
            with self.subTest(path=n), self.assertRaisesRegex(PackageError, "Duplicate or case-conflicting"):
                validate_archive(self.variant(f"duplicate{i}.zip", extra=[(n, b"x")]), "plugin")

    def test_reject_symlink(self):
        info = ZipInfo("skills/link")
        info.create_system = 3
        info.external_attr = (stat.S_IFLNK | 0o777) << 16
        with self.assertRaisesRegex(PackageError, "Symlink"):
            validate_archive(self.variant("symlink.zip", extra=[(info, b"/etc/passwd")]), "plugin")

    def test_reject_private_config_and_raw_video(self):
        for i, n in enumerate(["skills/.env", "skills/private.mp4", "skills/private.key"]):
            with self.subTest(path=n), self.assertRaisesRegex(PackageError, "Excluded file"):
                validate_archive(self.variant(f"private{i}.zip", extra=[(n, b"x")]), "plugin")

    def test_corrupt_archive(self):
        broken = self.dir / "corrupt.zip"
        broken.write_bytes(b"not a zip")
        with self.assertRaises(PackageError):
            validate_archive(broken, "plugin")

    def test_actual_crc_corruption(self):
        target = self.dir / "crc.zip"
        with ZipFile(self.plugin) as original, ZipFile(target, "w") as out:
            for n in original.namelist():
                out.writestr(n, original.read(n))
        with ZipFile(target) as z:
            entry = z.getinfo("README.md")
            offset = entry.header_offset + 30 + len(entry.filename.encode()) + len(entry.extra)
        data = bytearray(target.read_bytes())
        data[offset] ^= 1
        target.write_bytes(data)
        with self.assertRaises(PackageError):
            validate_archive(target, "plugin")

    def test_source_inventory_detects_missing_nonessential_file(self):
        path = self.variant("missing-doc.zip", {"AUTHORS.md": None})
        with self.assertRaisesRegex(PackageError, "Source inventory mismatch"):
            validate_archive(path, "plugin", compare_source=True)

    def test_source_byte_parity_detects_changed_file(self):
        path = self.variant("changed-file.zip", {"README.md": "changed"})
        with self.assertRaisesRegex(PackageError, "Archive bytes differ from source"):
            validate_archive(path, "plugin", compare_source=True)

    def test_build_is_reproducible_within_environment(self):
        for kind, original in [("plugin", self.plugin), ("skill", self.skill)]:
            path = self.dir / f"second-{kind}.zip"
            write_archive(path, source_files(kind))
            self.assertEqual(digest(original), digest(path))

if __name__ == "__main__":
    unittest.main()
