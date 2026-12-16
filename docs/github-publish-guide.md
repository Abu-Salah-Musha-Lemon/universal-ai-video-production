# GitHub publishing guide

## Repository settings

- **Suggested repository name:** `universal-ai-video-production`
- **Suggested description:** A provider-neutral AI Agent Skill for planning, creating, editing, rendering, and quality-checking professional videos across genres.
- **Suggested topics:** `agent-skills`, `ai-video`, `video-production`, `video-editing`, `motion-graphics`, `remotion`, `hyperframes`, `ffmpeg`, `generative-ai`, `bengali`
- **Release tag:** `v1.1.0`

## Update the existing GitHub repository

The repository already exists at `https://github.com/Abu-Salah-Musha-Lemon/universal-ai-video-production`. Do not initialise a second repository or replace its remote.

1. Extract the updated `Universal-AI-Video-Production-v1.1.0-GitHub-Update.zip`.
2. Open the extracted folder in GitHub Desktop, or copy the updated files into your existing local clone.
3. Review the changed files, then commit with:

```bash
git add .
git commit -m "Release validated plugin packages v1.1.0"
git push origin main
```

4. Open the repository's **Actions** tab and confirm `Validate skill` passes.
5. After reviewer approval, create the release tag:

```bash
git tag v1.1.0
git push origin refs/tags/v1.1.0
```

The release workflow checks the tag against VERSION, runs tests, builds and attaches SHA256SUMS-1.1.0.txt and both `universal-ai-video-production-skill-1.1.0.zip` and `universal-ai-video-production-plugin-1.1.0.zip`.

## Important upload detail

Preserve hidden folders such as `.github/`, `.claude-plugin/`, and `.agents/`. A browser-based file uploader may hide or omit them; GitHub Desktop or Git is the more reliable method for the first upload.


## Distribute the ChatGPT / Codex plugin

- The repository root includes `plugin.json` in the portable Agent Plugins format.
- Build the plugin archive with `python scripts/build_plugin_zip.py`.
- ChatGPT web users can import the ZIP through Plugins → Add ZIP file when available. This imports a copy and does not auto-sync GitHub updates.
- Supported ChatGPT desktop/Codex clients can use `.agents/plugins/marketplace.json`; see [`openai-plugin-install.md`](openai-plugin-install.md).
- The GitHub release workflow attaches both the standalone skill ZIP and the portable plugin ZIP.


## Download the installable ZIP

After the tag-triggered **Build skill and plugin release assets** workflow succeeds, open GitHub → Releases → v1.1.0 → Assets. Download the named plugin or skill ZIP, not the automatic source archives.

As an alternative, if Actions are unavailable, run:

```bash
python scripts/build_release.py
```

Create a release for v1.1.0, select the reviewed source commit, and attach the two ZIPs and the checksum text file from dist/. Do not upload the same assets again while an automatic release run is active. Existing assets are never overwritten by the workflow; a rerun checks their bytes. If bytes differ, stop and investigate instead of silently replacing a published asset.

See [packaging troubleshooting](packaging-troubleshooting.md).
