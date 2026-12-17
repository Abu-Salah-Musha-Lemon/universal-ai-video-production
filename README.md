# Universal AI Video Production

**A multi-genre, AI-agent video production skill**  
**Author:** Abu Salah Musha Lemon  
**Version:** 1.2.0  
**Release:** 17 December 2026

Turn a brief, script, voiceover, footage, screenshots, or reference video into a planned, edited, rendered, and quality-checked video project—using the tools available to the AI agent.

> This repository contains an agent skill and production guidance. It is not itself a video editor, rendering engine, model, API key, or subscription. Actual output depends on the AI platform, tools, file access, and rendering environment available at run time.

## Version 1.2.0

Bengali tutorials automatically use the explainer preset, authentic-capture checks and voiceover duration reconciliation. Code-animated films can use the bundled Code Frames director, landscape, rain and weather modules. Their dependencies run in the rendering environment. Build release assets with `python scripts/build_release.py`. Recheck host imports for this version.

## What it does

- Converts **script + voiceover** into a timed storyboard and complete production workflow (`/script`).
- Creates videos from a brief or mixed media (`/video`).
- Reviews an existing video with metadata, frame sampling, contact sheets, audio measurements, and time-coded recommendations (`/review`).
- Extracts reusable editing grammar from a reference without copying protected expression (`/style`).
- Repurposes long-form content into platform-specific edits (`/repurpose`).
- Supports explainers, tutorials, documentaries, interviews, product films, demos, educational videos, promotional videos, and social clips.
- Combines real footage, verified screen recordings, generated B-roll, diagrams, charts, typography, motion graphics, voiceover, captions, and code-based rendering.
- Includes Bengali typography and a Bengali dark-tech explainer preset without forcing that style onto every genre.
- Provides reusable briefs, storyboards, asset registers, claim logs, edit decision lists, captions, and delivery QA templates.

## Install as a ChatGPT / Codex plugin

This repository now includes the portable Agent Plugins manifest at the repository root (`plugin.json`). The plugin is **skills-only**: it packages production instructions, references, templates, and QA helpers. It does not bundle a hosted renderer, video-generation model, or MCP server. Rendering depends on the tools available in the host environment.

- **ChatGPT web:** download the `universal-ai-video-production-plugin-1.2.0.zip` asset from [GitHub Releases](https://github.com/Abu-Salah-Musha-Lemon/universal-ai-video-production/releases), then use Plugins → Add ZIP file when that option is available. Importing a ZIP creates a copy and does not automatically sync later GitHub changes.
- **ChatGPT desktop / Codex with marketplace support:** this repository includes `.agents/plugins/marketplace.json`. Add the GitHub marketplace with `codex plugin marketplace add Abu-Salah-Musha-Lemon/universal-ai-video-production --ref main`, then restart the desktop app and install the plugin from the Plugins Directory.
- **Claude Code:** continue using `.claude-plugin/plugin.json` and the skill folder.
- **Claude.ai / other Agent Skills hosts:** use the standalone skill ZIP or the documented skill-folder installation.

### Download the correct ZIP

| ZIP from GitHub Releases → Assets | Intended use |
|---|---|
| [Portable Plugin ZIP](https://github.com/Abu-Salah-Musha-Lemon/universal-ai-video-production/releases/download/v1.2.0/universal-ai-video-production-plugin-1.2.0.zip) | ChatGPT web (Add ZIP file); try the same package in Claude where supported |
| [Standalone Skill ZIP](https://github.com/Abu-Salah-Musha-Lemon/universal-ai-video-production/releases/download/v1.2.0/universal-ai-video-production-skill-1.2.0.zip) | Claude custom Skills and other Agent Skills hosts |
| `SHA256SUMS-1.2.0.txt` | Verify the downloaded assets |

**Do not upload GitHub's Code → Download ZIP or the automatically generated Source code (zip) to ChatGPT's plugin importer.** GitHub adds an enclosing directory; an installable portable plugin needs `plugin.json` and `skills/` at its ZIP root. Use the named Release asset instead. The owner confirmed that the v1.0.1 portable Plugin Package installed in both ChatGPT and Claude; the owner also verified v1.0.3 directly from the README Portable Plugin ZIP link in ChatGPT and Claude; v1.1.0 keeps that layout. Re-test v1.1.0 imports before release.

If the named assets have not yet been published, clone the repository and run `python scripts/build_release.py`. See [Packaging and installation troubleshooting](docs/packaging-troubleshooting.md).

Public-directory submission is a separate review process; a valid ZIP does not automatically publish the plugin publicly.

## What's new in v1.1.0

- Audio-first, frame-accurate timelines with explicit timing provenance and validation of scene gaps, overlaps, narration length, event anchors and SRT bounds.
- Cinematic coverage, native-motion vs animated-still classification, continuity, typography proofing and deliberate motion graphics.
- A local FFmpeg cut-assembly fallback for actual source assets; advanced text/graphics, complex transitions and generated footage still require the appropriate tools.
- Full decode QA, timestamp-indexed contact sheets, cut-boundary samples, review-candidate intervals, explicit failed/skipped measurements, and iteration before delivery.

See [audio-first timeline](skills/universal-ai-video-production/references/audio-first-timeline.md), [cinematic direction](skills/universal-ai-video-production/references/cinematic-direction.md), and [TESTING.md](TESTING.md). The v1.0.3 installation was confirmed on ChatGPT and Claude; v1.1.0 must be independently imported and tested on the actual hosts.

## Quick start

1. Install the skill using the instructions in [INSTALL.md](INSTALL.md).
2. Give your AI agent the script, final voiceover, and any brand/media assets.
3. Ask for `/script` or use the default prompt below.
4. Review the storyboard and any flagged script/audio discrepancies.
5. Authorise asset generation, external services, and rendering when required.
6. Inspect the final MP4 and editable project before publication.

### Default prompt

```text
/script
Use my attached approved script and final voiceover to produce a complete professional video. Analyse the audio, align the narration to the script, create a scene-by-scene storyboard, choose the best production approach for each scene, build the edit with purposeful motion graphics, captions and sound design, render the requested deliverables, and run final quality checks. Preserve the approved meaning. Do not invent facts, UI, or results. Tell me clearly what was rendered and what was actually inspected.
```

## Operating modes

| Mode | Use it for |
|---|---|
| `/script` | Script + voiceover to complete video. This is the default when both are supplied. |
| `/video` | A new video from a brief, assets, or mixed inputs. |
| `/review` | Technical and visual review of an existing video. |
| `/style` | Analyse a reference video's editing grammar and create an original adaptation. |
| `/repurpose` | Find meaningful moments and create separate platform-specific edits. |

The host AI may not implement slash commands natively. In that case, type the command as the first word of your prompt; the skill defines the intended workflow.

## Production workflow

1. **Understand** — inspect the brief, source files, brand context, audience, platform, and available tools.
2. **Plan** — create the creative brief, beat sheet, storyboard, and asset/claim plan.
3. **Design** — define visual hierarchy, typography, palette, layout, motion language, and safe areas.
4. **Produce** — record or generate footage, create diagrams/UI overlays, and prepare voice/audio assets.
5. **Edit** — assemble scenes, timing, transitions, captions, music, and sound effects.
6. **Render** — use an available editor or renderer such as Remotion, Hyperframes, or FFmpeg where appropriate.
7. **Inspect** — check the actual rendered file, not just the source project or preview.
8. **Deliver** — provide the requested video, source project, captions, asset/claim logs, and QA report when supported.

## Repository layout

```text
.
├── plugin.json                 # Portable Agent Plugins manifest (ChatGPT/Codex)
├── .claude-plugin/              # Claude Code plugin manifest
├── .agents/plugins/             # Git-backed marketplace catalog
├── .github/                     # CI, release workflow, issue/PR templates
├── docs/                        # Reviewer and maintainer guidance
├── scripts/                     # Validation and Skill/Plugin ZIP builders
├── skills/
│   └── universal-ai-video-production/
│       ├── SKILL.md              # Main agent instructions
│       ├── agents/               # Client-specific metadata
│       ├── assets/               # Reference board and skill icon
│       ├── evals/                # Behavioural test prompts
│       ├── references/           # Detailed production playbooks
│       ├── scripts/              # Media QA and skill validation
│       └── templates/            # Brief, storyboard, captions, QA, logs
├── tests/                       # Automated repository tests
├── INSTALL.md
├── TESTING.md
├── THIRD_PARTY_NOTICES.md
└── LICENSE
```

## Requirements and capabilities

- **Core skill:** Markdown-capable AI agent with access to the skill files.
- **Video inspection:** Python 3.10+ and FFmpeg/ffprobe for the included media QA helper. The v1.1.0 helper uses a strict FFmpeg decode pass without OpenCV.
- **Code-rendered video:** Node.js and the chosen renderer's dependencies when using Remotion or Hyperframes.
- **AI video/avatar tools:** Optional; require the provider's own account, permissions, API access, and current terms.
- **Audio transcription/TTS:** Optional; requires an available tool and permission to process the media.

The skill must adapt to the tools actually available. It must never claim that an MP4 was rendered, an audio track was listened to, or every frame was visually reviewed unless that action was actually performed.

## Validate the repository

```bash
python scripts/validate_repository.py
python -m unittest discover -s tests -v
```

For a portable standalone skill ZIP and a ChatGPT/Codex plugin ZIP:

```bash
python scripts/build_skill_zip.py
python scripts/build_plugin_zip.py
```

For video metadata, contact sheets, audio measurements, and frame-scan candidates:

```bash
python skills/universal-ai-video-production/scripts/media_qa.py path/to/video.mp4
```

See [INSTALL.md](INSTALL.md), [docs/openai-plugin-install.md](docs/openai-plugin-install.md), [docs/apply-v1.1.0-update.md](docs/apply-v1.1.0-update.md), [TESTING.md](TESTING.md), [docs/reviewer-checklist.md](docs/reviewer-checklist.md), and [docs/github-publish-guide.md](docs/github-publish-guide.md) for testing and publishing steps. Automated tests validate package integrity and structure; they do not prove that an AI-generated video is creatively excellent. Human review remains required.

## Sources and licensing

This skill combines original production guidance, user-supplied Bengali style material, and adapted video workflow concepts. Remotion upstream skill text is not redistributed because the supplied archive did not contain an explicit licence; the skill instead links to official Remotion resources. Read [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) and [NOTICE.md](NOTICE.md) before redistributing or publishing. The root MIT licence applies to original contributions by the named author, not to separately identified third-party material.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Please include a test case when changing the skill's behaviour. Before making the repository public, complete [docs/release-checklist.md](docs/release-checklist.md).

## Author

**Abu Salah Musha Lemon**

## Version

**1.1.0 — Audio-first production, cinematic direction and measurable QA**
