# Installation Guide

The portable skill lives at `skills/universal-ai-video-production/`. Keep the entire folder together: `SKILL.md`, `references/`, `scripts/`, `templates/`, `assets/`, `evals/`, `agents/`, and `LICENSES/`.

## Claude.ai (custom Skills, when available)

1. Build a standalone archive with `python scripts/build_skill_zip.py`, or download the skill-only ZIP from the GitHub Release.
2. In Claude's Skills settings, enable custom Skills if the feature is available to your account.
3. Upload the standalone skill ZIP and enable it for the conversation/project.
4. Start with `/script` and attach an approved script plus final voiceover.

## Claude Code

The repository includes `.claude-plugin/plugin.json` and the skill under `skills/`. Use the plugin installation flow supported by your installed Claude Code version, or copy `skills/universal-ai-video-production/` into:

- Personal: `~/.claude/skills/universal-ai-video-production/`
- Project: `.claude/skills/universal-ai-video-production/`

For local plugin testing, use the plugin directory option documented by your current Claude Code release. Do not assume an old CLI command is valid for every version.

## Codex and other Agent Skills-compatible tools

Copy the skill directory into the agent's documented skills directory. Common Codex locations are:

- Project: `.agents/skills/universal-ai-video-production/`
- User: `$HOME/.agents/skills/universal-ai-video-production/`

The core `SKILL.md` is provider-neutral. `agents/openai.yaml` supplies optional OpenAI-compatible UI metadata where supported.

## ChatGPT (portable Agent Plugin)

The repository root contains `plugin.json`, and `skills/` contains the production skill. Build the distributable plugin with:

```bash
python scripts/build_plugin_zip.py
```

The output is `dist/universal-ai-video-production-plugin-1.2.0.zip`.

### Import a personal plugin ZIP in ChatGPT web

**Do not use Code → Download ZIP or the Release page's automatic Source code (zip).** Use the named portable Plugin asset under Releases → Assets; it has no enclosing repository directory. Do not extract it before uploading.

1. Download the plugin ZIP from the repository's [GitHub Releases](https://github.com/Abu-Salah-Musha-Lemon/universal-ai-video-production/releases) or build it locally.
2. Open ChatGPT on the web and open **Plugins**.
3. Choose **Add ZIP file** if the option is available for your account/workspace.
4. Select `universal-ai-video-production-plugin-1.2.0.zip` and complete the import.
5. Start a new chat and try `/script` with an approved script and final voiceover.

The owner confirmed portable plugin v1.0.1 and v1.0.3 installation in ChatGPT and Claude, including v1.0.3 directly from the README release link. Version 1.1.0 retains the same root manifest layout; use the standalone Skill ZIP in Claude if its plugin importer rejects the new version. See [packaging troubleshooting](docs/packaging-troubleshooting.md) for the local validator and manual acceptance checklist.

Importing a personal ZIP creates a copy; it does not automatically receive later GitHub updates. Upload a new ZIP version when you want to update that imported copy. Availability and permissions depend on the account/workspace.

### Install from this GitHub repository in supported ChatGPT desktop / Codex clients

This repository includes `.agents/plugins/marketplace.json`. Where Git-backed plugin marketplaces are supported, run:

```bash
codex plugin marketplace add Abu-Salah-Musha-Lemon/universal-ai-video-production --ref main
```

Then restart the ChatGPT desktop app, open the Plugins Directory, select the **Abu Salah Musha Lemon Plugins** marketplace, and install **Universal AI Video Production**. The marketplace route is for supported desktop/Codex clients; it is not the same as importing a personal ZIP in ChatGPT web.

### Important capability note

This is a **skills-only plugin**. It provides repeatable video-production instructions, references, templates, and QA helpers. It does not itself supply a video renderer, AI video model, stock-media subscription, TTS service, or MCP tools. Actual rendering requires the host AI to have access to suitable video tools or a local environment with the required dependencies. The skill must clearly report when it can only provide a storyboard, source project, or edit handoff instead of a rendered MP4.

## Other AI platforms

If the platform supports Agent Skills, install the skill folder in its documented directory. Otherwise, provide `SKILL.md` and the relevant reference files as project instructions or context files.

## Optional tools

- **FFmpeg + ffprobe:** Used by `scripts/media_qa.py` for metadata, contact sheets, black/freeze/silence candidates, and loudness measurements.
- **Python:** The included timeline/SRT validator needs only the standard library. The FFmpeg fallback assembly and technical QA use FFmpeg and ffprobe, and require local assets.
- **Remotion:** Install the official Remotion skill set separately when needed: `npx skills add remotion-dev/skills`. Verify the current official instructions and installed Remotion version.
- **Hyperframes:** Install according to its current official documentation.
- **AI video/avatar services:** Require separate accounts, API credentials, user permission, and provider-specific usage rights.

## Verify installation

After installation, ask the agent to explain the five operating modes and identify which references it will read for a script-plus-audio project. Then run the reviewer test plan in [TESTING.md](TESTING.md).
