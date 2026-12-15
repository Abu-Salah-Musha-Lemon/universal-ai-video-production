from pathlib import Path
import json
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "universal-ai-video-production"
VERSION = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
AUTHOR = "Abu Salah Musha Lemon"

class RepositoryTests(unittest.TestCase):
    def test_required_repository_files_exist(self):
        for rel in [
            "README.md", "LICENSE", "NOTICE.md", "THIRD_PARTY_NOTICES.md",
            "INSTALL.md", "TESTING.md", "CONTRIBUTING.md", "CITATION.cff",
            ".github/workflows/ci.yml", ".github/workflows/release.yml",
            "plugin.json", ".agents/plugins/marketplace.json", "scripts/build_plugin_zip.py", "docs/openai-plugin-install.md", "docs/apply-v1.0.1-update.md",
            "docs/reviewer-checklist.md", "docs/reviewer-feedback-template.md",
        ]:
            with self.subTest(path=rel):
                self.assertTrue((ROOT / rel).exists(), rel)

    def test_skill_frontmatter_has_author_and_version(self):
        text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(text.startswith("---\n"))
        frontmatter = text.split("---", 2)[1]
        self.assertIn(f'author: "{AUTHOR}"', frontmatter)
        self.assertIn(f'version: "{VERSION}"', frontmatter)
        self.assertIn("name: universal-ai-video-production", frontmatter)

    def test_plugin_and_evals_versions_match(self):
        plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
        evals = json.loads((SKILL / "evals/evals.json").read_text(encoding="utf-8"))
        self.assertEqual(plugin["version"], VERSION)
        self.assertEqual(evals["version"], VERSION)

    def test_evaluations_are_well_formed_and_unique(self):
        data = json.loads((SKILL / "evals/evals.json").read_text(encoding="utf-8"))
        cases = data["evals"]
        self.assertGreaterEqual(len(cases), 10)
        ids = [case["id"] for case in cases]
        self.assertEqual(len(ids), len(set(ids)))
        for case in cases:
            for field in ("id", "prompt", "expected_output", "assertions"):
                self.assertIn(field, case)

    def test_all_operating_modes_are_documented(self):
        text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        for mode in ("/script", "/video", "/review", "/style", "/repurpose"):
            with self.subTest(mode=mode):
                self.assertIn(mode, text)

    def test_third_party_license_notice_is_retained(self):
        self.assertTrue((SKILL / "LICENSES/marketingskills-MIT.txt").is_file())
        notice = (ROOT / "THIRD_PARTY_NOTICES.md").read_text(encoding="utf-8")
        self.assertIn("Corey Haines", notice)
        self.assertIn("Remotion", notice)


    def test_package_manifest_has_author_version_and_inventory(self):
        manifest = json.loads((ROOT / "PACKAGE-MANIFEST.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["author"], AUTHOR)
        self.assertEqual(manifest["version"], VERSION)
        self.assertGreater(len(manifest["files"]), 10)
        paths = {item["path"] for item in manifest["files"]}
        self.assertIn("plugin.json", paths)
        self.assertIn(".agents/plugins/marketplace.json", paths)

    def test_user_video_and_raw_source_archives_are_not_bundled(self):
        for name in ("MS-Word-MCQ-Align.mp4", "Bangla tech explainer editing-v1.zip", "skills-main.zip", "video.zip"):
            self.assertFalse((ROOT / name).exists(), name)


    def test_portable_plugin_manifest_is_valid_and_matches_repository(self):
        manifest = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["$schema"], "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json")
        self.assertEqual(manifest["name"], "universal-ai-video-production")
        self.assertEqual(manifest["version"], VERSION)
        self.assertEqual(manifest["author"]["name"], AUTHOR)
        self.assertEqual(manifest["repository"], "https://github.com/Abu-Salah-Musha-Lemon/universal-ai-video-production")
        self.assertIn("interface", manifest["extensions"]["com.openai"])
        self.assertTrue((ROOT / "skills/universal-ai-video-production/SKILL.md").is_file())

    def test_marketplace_points_to_repository_root(self):
        marketplace = json.loads((ROOT / ".agents/plugins/marketplace.json").read_text(encoding="utf-8"))
        entry = next(x for x in marketplace["plugins"] if x["name"] == "universal-ai-video-production")
        self.assertEqual(entry["source"]["source"], "url")
        self.assertEqual(entry["source"]["url"], "https://github.com/Abu-Salah-Musha-Lemon/universal-ai-video-production")

    def test_plugin_zip_builder_creates_portable_archive(self):
        import subprocess, sys, zipfile
        subprocess.run([sys.executable, str(ROOT / "scripts/build_plugin_zip.py")], cwd=ROOT, check=True)
        archive_path = ROOT / "dist" / f"universal-ai-video-production-plugin-{VERSION}.zip"
        self.assertTrue(archive_path.is_file())
        with zipfile.ZipFile(archive_path) as archive:
            names = set(archive.namelist())
            self.assertIn("plugin.json", names)
            self.assertIn("skills/universal-ai-video-production/SKILL.md", names)
            self.assertFalse(any(n.startswith(".claude-plugin/") for n in names))

if __name__ == "__main__":
    unittest.main()
