# GitHub publishing guide

## Repository settings

- **Suggested repository name:** `universal-ai-video-production`
- **Suggested description:** A provider-neutral AI Agent Skill for planning, creating, editing, rendering, and quality-checking professional videos across genres.
- **Suggested topics:** `agent-skills`, `ai-video`, `video-production`, `video-editing`, `motion-graphics`, `remotion`, `hyperframes`, `ffmpeg`, `generative-ai`, `bengali`
- **Suggested first release tag:** `v1.0.1`

## Update the existing GitHub repository

The repository already exists at `https://github.com/Abu-Salah-Musha-Lemon/universal-ai-video-production`. Do not initialise a second repository or replace its remote.

1. Extract the updated `Universal-AI-Video-Production-v1.0.1-GitHub.zip`.
2. Open the extracted folder in GitHub Desktop, or copy the updated files into your existing local clone.
3. Review the changed files, then commit with:

```bash
git add .
git commit -m "Add portable Agent Plugin package v1.0.1"
git push origin main
```

4. Open the repository's **Actions** tab and confirm `Validate skill` passes.
5. After reviewer approval, create the release tag:

```bash
git tag v1.0.1
git push origin v1.0.1
```

The release workflow builds and attaches both `universal-ai-video-production-skill-1.0.1.zip` and `universal-ai-video-production-plugin-1.0.1.zip`.

## Important upload detail

Preserve hidden folders such as `.github/`, `.claude-plugin/`, and `.agents/`. A browser-based file uploader may hide or omit them; GitHub Desktop or Git is the more reliable method for the first upload.


## Distribute the ChatGPT / Codex plugin

- The repository root includes `plugin.json` in the portable Agent Plugins format.
- Build the plugin archive with `python scripts/build_plugin_zip.py`.
- ChatGPT web users can import the ZIP through Plugins → Add ZIP file when available. This imports a copy and does not auto-sync GitHub updates.
- Supported ChatGPT desktop/Codex clients can use `.agents/plugins/marketplace.json`; see [`openai-plugin-install.md`](openai-plugin-install.md).
- The GitHub release workflow attaches both the standalone skill ZIP and the portable plugin ZIP.
