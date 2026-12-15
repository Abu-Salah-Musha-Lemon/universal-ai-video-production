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

## ChatGPT

Skill import and custom-agent support vary by ChatGPT product, workspace, and plan. If your ChatGPT client exposes a Skills/custom-agent import workflow, use the standalone ZIP produced by `scripts/build_skill_zip.py`. If it does not, attach `SKILL.md` and the required `references/` files to a Project or supported Work environment and instruct the agent to follow them. Do not assume that uploading a ZIP to an ordinary chat automatically installs a persistent skill.

## Other AI platforms

If the platform supports Agent Skills, install the skill folder in its documented directory. Otherwise, provide `SKILL.md` and the relevant reference files as project instructions or context files.

## Optional tools

- **FFmpeg + ffprobe:** Used by `scripts/media_qa.py` for metadata, contact sheets, black/freeze/silence candidates, and loudness measurements.
- **OpenCV:** Optional decoded-frame scan for near-black and exact adjacent duplicate frames.
- **Remotion:** Install the official Remotion skill set separately when needed: `npx skills add remotion-dev/skills`. Verify the current official instructions and installed Remotion version.
- **Hyperframes:** Install according to its current official documentation.
- **AI video/avatar services:** Require separate accounts, API credentials, user permission, and provider-specific usage rights.

## Verify installation

After installation, ask the agent to explain the five operating modes and identify which references it will read for a script-plus-audio project. Then run the reviewer test plan in [TESTING.md](TESTING.md).
