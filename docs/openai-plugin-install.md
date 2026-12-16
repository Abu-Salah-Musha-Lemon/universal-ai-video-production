# OpenAI Agent Plugin installation

**Plugin:** Universal AI Video Production  
**Author:** Abu Salah Musha Lemon  
**Version:** 1.0.2

## Package format

The repository follows the portable Agent Plugins layout: a root `plugin.json` manifest and the root `skills/` directory. The package is skills-only; it does not bundle an MCP server or a renderer. See the [official plugin packaging guide](https://developers.openai.com/plugins/build/plugins) and [ChatGPT plugin help](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt).

## Option A — ChatGPT web: import a personal ZIP

1. Download `universal-ai-video-production-plugin-1.0.2.zip` from the [GitHub Releases page](https://github.com/Abu-Salah-Musha-Lemon/universal-ai-video-production/releases), or build it locally with `python scripts/build_plugin_zip.py`.
2. In ChatGPT web, open **Plugins** and select **Add ZIP file** when that option is available.
3. Choose the ZIP and complete import.
4. Start a new conversation and invoke `/script`, `/video`, `/review`, `/style`, or `/repurpose`.

**Important:** choose the named `universal-ai-video-production-plugin-1.0.2.zip` asset, not GitHub's Code → Download ZIP or Source code (zip). The local validator reports a clear error for a wrapped repository archive:

```bash
python scripts/validate_package.py dist/universal-ai-video-production-plugin-1.0.2.zip --kind plugin --compare-source
```

The import is a copy, not a live GitHub connection. It will not receive automatic updates; upload a new ZIP to update it. Availability depends on account and workspace permissions.

## Option B — Git-backed marketplace in supported desktop/Codex clients

The repository contains `.agents/plugins/marketplace.json`. On a supported client with the Codex CLI installed, add the repository marketplace:

```bash
codex plugin marketplace add Abu-Salah-Musha-Lemon/universal-ai-video-production --ref main
codex plugin marketplace list
```

Restart the ChatGPT desktop app, open **Plugins**, choose **Abu Salah Musha Lemon Plugins**, and install **Universal AI Video Production**. Marketplace support and exact UI availability vary by client version.

## Option C — Local repository marketplace

After cloning the repository, register the local marketplace root:

```bash
codex plugin marketplace add ./universal-ai-video-production
```

If the repository is already your current working directory, use its absolute path instead of the example path. Restart the desktop app and install the plugin from the local marketplace.

## Verify the installation

Ask the agent:

```text
Explain the Universal AI Video Production modes and tell me which references you will load for a script-plus-voiceover project. Do not start rendering yet.
```

Then run the test plan in [`docs/reviewer-checklist.md`](reviewer-checklist.md).

## Limitations

- A plugin ZIP does not provide video-rendering compute, FFmpeg, Remotion, an AI video model, TTS, stock footage, or external API access.
- The skill orchestrates tools available to the host AI; it cannot install missing tools or bypass platform permissions.
- Public plugin-directory submission is separate from personal ZIP import and may be limited to selected publishers.
- Do not claim that a video was rendered, listened to, or frame-reviewed unless the action actually occurred.
