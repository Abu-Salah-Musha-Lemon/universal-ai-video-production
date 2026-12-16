# Plugin packaging and installation troubleshooting

## Pick the correct file

- **Portable Plugin**: `universal-ai-video-production-plugin-1.1.0.zip`. Its root contains `plugin.json` and `skills/universal-ai-video-production/SKILL.md`. Import the ZIP itself in ChatGPT web where Add ZIP file is available.
- **Standalone Skill**: `universal-ai-video-production-skill-1.1.0.zip`. Its only top-level folder is `universal-ai-video-production/`. Use this in custom Skills workflows.
- **Repository archive**: GitHub's Code → Download ZIP or Source code (zip) adds a repository-named folder. It includes source, GitHub workflows and native Claude metadata. Use it for development, not ChatGPT ZIP import.
- **GitHub Update ZIP**: extract and copy its contents into the existing clone, preserving hidden folders and the existing .git directory. It is not installable.

The owner reported that the v1.0.1 portable Plugin ZIP installed in both ChatGPT and Claude, while the GitHub source ZIP installed in Claude but not ChatGPT. We verified the different ZIP layouts. The enclosing directory is a likely cause, not a confirmed host error code. The portable build intentionally preserves the known-working root profile; the source repository retains the separate Claude Code manifest.

## Build and validate

From an extracted/clone repository root, with Python 3.10 or later:

```bash
python scripts/build_release.py
python scripts/validate_package.py dist/universal-ai-video-production-plugin-1.1.0.zip --kind plugin --compare-source
python scripts/validate_package.py dist/universal-ai-video-production-skill-1.1.0.zip --kind skill --compare-source
```

To inspect a downloaded package of the current version, omit `--compare-source` if the exact matching source checkout is unavailable. Use `--version` for another release. A validator pass proves local structure and integrity only; it does not prove host acceptance.

The builder excludes source-control metadata, developer caches, private-config file patterns, and raw video. It does not replace a human rights/privacy review. ZIP timestamps and file permissions are normalized. Byte-for-byte repeat builds are tested locally with the same Python/compression environment; do not assume identical output across all zlib versions.

## Verify release checksums

On Linux, macOS with a compatible checksum utility, or Git Bash:

```bash
cd dist
sha256sum -c SHA256SUMS-1.1.0.txt
```

On Windows PowerShell, compare each hash printed by:

```powershell
Get-FileHash -Algorithm SHA256 .\universal-ai-video-production-plugin-1.1.0.zip
Get-FileHash -Algorithm SHA256 .\universal-ai-video-production-skill-1.1.0.zip
Get-Content .\SHA256SUMS-1.1.0.txt
```

Checksums detect download corruption; they are not digital signatures or independent proof of publisher identity.

## Manual acceptance checklist

| Target | Test | Pass condition |
|---|---|---|
| ChatGPT web | Plugins → Add ZIP file, choose portable asset | Import completes; plugin name and skill are visible; new chat can invoke it |
| Claude plugin importer (if available) | Import same portable ZIP | Import completes and skill can be invoked |
| Claude custom Skills (fallback) | Upload standalone Skill ZIP | Skill registers and loads its references |
| Claude Code | Use the repository's native manifest and documented install mechanism | Plugin/skill is visible and callable |
| Other Agent Skills hosts | Install standalone Skill folder according to platform docs | Host loads SKILL.md and references |

Suggested smoke prompt: "List the five operating modes. Tell me which references you will load for a script plus voiceover project; do not render yet."

Record platform, model, date, ZIP SHA-256, result, and precise error (including a screenshot if appropriate). If import fails, verify the file and extension, the account's permissions, and that the chosen asset has the correct root layout. Retest the same known-good v1.0.3 ZIP under the same conditions to distinguish version changes from account/UI changes. Report remaining issues with the exact error, not a guessed cause.

## Distribution

Publish the named assets on GitHub Releases after successful CI and review. The automatically generated source archives cannot be transformed into a flat portable ZIP by changing repository files; GitHub controls that archive layout. See [GitHub publishing guide](github-publish-guide.md).

The package is skills-only. Real video rendering, media generation, and full behavioural output still depend on the host's tools and permissions. Automated packaging checks are not a substitute for actual installation or video QA.


## Historical Windows CI hotfix (v1.0.3)

The v1.0.2 Windows job failed the backslash-path test because writing a filename string via Python ZIP utilities normalizes the separator before archiving it. Additionally, a ZIP reader can normalize incoming backslash paths and truncate filenames at NUL bytes. The original filename is therefore validated before normalization. Regression fixtures explicitly preserve the raw path, and a test simulates Windows separator handling on every CI runner.

Use a new v1.1.0 tag after CI passes. Do not move already published tags or overwrite their release assets. The historical hotfix did not change video instructions; v1.1.0 adds production-quality features while retaining the package format.
