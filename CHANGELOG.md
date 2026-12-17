# Changelog

## 1.2.0 — 2026-12-17

Integrated four MIT Code Frames modules, automatic Bengali tutorial routing, command validation and audio-duration conflict handling.

All notable changes to this project are documented here.

## [1.1.0] — 2026-12-16

- Upgrade audio-first beat and frame planning, visual intent, genuine motion classification, cinematic coverage, motion-graphics animation, mobile readability, caption timing, and iterative QA.
- Add an executable timeline/SRT validator and a local FFmpeg cut-based fallback renderer with fit/crop checks, restrained still motion, exact frame-count verification and original narration preservation.
- Expand media QA to distinguish measured, failed, skipped and candidate conditions and issue machine-readable findings.
- Add regression tests and a reproducible synthetic rendering benchmark. Retain portable packaging layout and the Windows CI security fixes.
- Verify the prior v1.0.3 installation based on the owner's ChatGPT and Claude screenshots/report; live installs of v1.1.0 remain a separate acceptance gate.

## [1.0.3] — 2026-12-16

- Fix the failing Windows CI regression test: Python's ZIP writer normalizes backslashes before storing string filenames on Windows.
- Validate original central-directory filenames, before platform-specific normalization or NUL truncation, and reject unsafe raw paths.
- Generate intentionally malformed ZIP fixtures with raw filenames and exercise Windows normalization on all CI hosts.
- Keep the original video-production skill content and packaging profiles unchanged except for release metadata.
- Retain the Linux/Windows CI matrix; the native Windows GitHub Actions rerun and actual host-plugin import remain manual verification gates.

## [1.0.2] — 2026-12-16

- Kept the production workflow and all five operating modes intact; updated release metadata only within the skill.
- Build deterministic root-level portable plugin and standalone skill ZIPs with a shared packaging implementation.
- Validate archive integrity, expected layout, safe file paths, manifest metadata, file inventory and source byte parity.
- Reject repository source archives with an enclosing directory and explain which Release asset to use.
- Harden CI and tag-triggered releases, ensure tag/version consistency, and ship SHA-256 checksums.
- Clarify manual importing, release distribution, and platform-specific acceptance testing; actual host installation still requires a manual smoke test.

## [1.0.1] — 2026-12-15

Added the portable OpenAI Agent Plugin package and ChatGPT/Codex installation paths. The core video-production workflow is unchanged.

- Added the root Agent Plugins `plugin.json` manifest with OpenAI presentation metadata.
- Added a ChatGPT-compatible plugin ZIP builder and GitHub Release asset.
- Added a repository marketplace entry for Git-backed installation in supported ChatGPT desktop/Codex environments.
- Expanded CI and automated checks to validate the portable plugin package.
- Updated installation and release documentation for current ChatGPT plugin import behaviour.

## [1.0.0] — 2026-12-15

First public release, consolidated from the supplied source packages and the reviewed sample video.

- Unified Bengali tech-explainer visual guidance, general AI video production workflows, and code-based video production guidance into one provider-neutral Agent Skill.
- Added `/script`, `/video`, `/review`, `/style`, and `/repurpose` operating modes.
- Added script/voiceover alignment, creative direction, storyboarding, genre playbooks, screen-recording guidance, AI asset guidance, motion graphics, audio engineering, captions, rights, and platform delivery.
- Added original Remotion and Hyperframes adapters while linking to upstream documentation rather than redistributing Remotion skill text from an archive without an explicit licence.
- Added Bengali typography QA and an optional dark-tech explainer preset.
- Added media QA tooling, behavioural evaluation cases, reusable templates, and a sample-video review case study.
- Added repository tests, CI validation, release packaging, contribution guidance, and third-party notices.
