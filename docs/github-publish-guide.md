# GitHub publishing guide

## Repository settings

- **Suggested repository name:** `universal-ai-video-production`
- **Suggested description:** A provider-neutral AI Agent Skill for planning, creating, editing, rendering, and quality-checking professional videos across genres.
- **Suggested topics:** `agent-skills`, `ai-video`, `video-production`, `video-editing`, `motion-graphics`, `remotion`, `hyperframes`, `ffmpeg`, `generative-ai`, `bengali`
- **Suggested first release tag:** `v1.0.0`

## Upload with GitHub Desktop or Git

1. Download and extract `Universal-AI-Video-Production-v1.0.0-GitHub.zip`.
2. Create a new GitHub repository named `universal-ai-video-production`.
3. Keep the repository empty when creating it; do not add another README or licence because those are already included.
4. Open the extracted folder in GitHub Desktop, or run the following commands from the extracted folder after replacing the placeholder remote URL:

```bash
git init
git add .
git commit -m "Release Universal AI Video Production v1.0.0"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/universal-ai-video-production.git
git push -u origin main
```

5. Open the repository's **Actions** tab and wait for the `Validate skill` workflow to pass.
6. Complete `docs/release-checklist.md` and the reviewer test plan before making the repository public or announcing the release.
7. After approval, create the first release tag:

```bash
git tag v1.0.0
git push origin v1.0.0
```

The release workflow builds and attaches `universal-ai-video-production-1.0.0.zip` to the GitHub Release. If you prefer not to use Git locally, GitHub Desktop can perform the same initial push and tag operation.

## Important upload detail

Preserve hidden folders such as `.github/` and `.claude-plugin/`. A browser-based file uploader may hide or omit them; GitHub Desktop or Git is the more reliable method for the first upload.
