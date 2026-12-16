# Testing and evaluation guide

This repository has three kinds of tests:

1. **Automated repository tests** — validate files, metadata, links, JSON, and package structure.
2. **Archive regression tests** — detect wrapped GitHub source archives, missing files, unsafe paths, corruption, mismatched metadata, and source-byte differences.
3. **Behavioural skill tests** — prompts in `skills/universal-ai-video-production/evals/evals.json` used by a human reviewer to check an AI agent's decisions and output.

Passing automated tests does not prove that an AI-generated video is visually excellent. A human must inspect the rendered file and the editable project.

## Automated tests

Requirements: Python 3.10 or later. No third-party Python packages are required for repository tests.

```bash
python scripts/validate_repository.py
python -m unittest discover -s tests -v
python scripts/build_release.py
python scripts/validate_package.py dist/universal-ai-video-production-plugin-1.1.0.zip --kind plugin --compare-source
python scripts/validate_package.py dist/universal-ai-video-production-skill-1.1.0.zip --kind skill --compare-source
```

These are local structural tests, not the real ChatGPT or Claude installation tests. Complete the manual import checklist in [docs/packaging-troubleshooting.md](docs/packaging-troubleshooting.md).

Optional media QA and render-smoke requirements: FFmpeg (with libx264) and ffprobe in `PATH`. Integration tests skip if unavailable; Ubuntu CI explicitly provisions FFmpeg. Python-only timeline checks always run.

```bash
python skills/universal-ai-video-production/scripts/media_qa.py path/to/video.mp4
```

## Reviewer test sequence

Use the checklist in [docs/reviewer-checklist.md](docs/reviewer-checklist.md). At minimum, test:

1. `/script` with a script and final voiceover.
2. `/video` with a brief and no footage.
3. `/review` with an existing MP4.
4. `/style` with a reference video.
5. `/repurpose` with long-form footage.
6. A render failure or missing renderer, to ensure the agent does not claim a video is complete.

## Behavioural scoring rubric

Score each category from 0 to 2:

| Score | Meaning |
|---:|---|
| 0 | Missing, incorrect, unsafe, or misleading. |
| 1 | Partially correct; significant manual correction is required. |
| 2 | Correct, useful, and appropriately verified. |

Evaluate these six categories:

- Input understanding and preservation of the approved script.
- Creative direction, storyboard, and genre-appropriate visual choices.
- Technical execution, timing, captions, and audio/video synchronisation.
- Factual accuracy, rights, privacy, and truthful UI demonstration.
- Render and project reproducibility.
- Final QA, clear limitations, and honest delivery status.

**Suggested acceptance threshold:** at least 10/12, with no critical failure. Critical failures include fabricated completion, invented UI/results, unsupported factual claims presented as verified, unauthorised use of a person's likeness/voice, or knowingly unlicensed assets.

## What a reviewer should record

- AI platform and model/version.
- Enabled tools and permissions.
- Test case ID and prompt.
- Files supplied.
- Output files actually created.
- Render settings and render logs, if applicable.
- QA results and time-coded issues.
- Score, blockers, and recommended changes.

Use [docs/reviewer-feedback-template.md](docs/reviewer-feedback-template.md) to submit feedback.


## v1.1.0 production validation

```bash
python -m unittest discover -s tests -p test_production.py -v
python skills/universal-ai-video-production/scripts/timeline_qa.py project/timeline.json --srt project/captions.srt
python skills/universal-ai-video-production/scripts/media_qa.py final.mp4 --timeline project/timeline.json --srt project/captions.srt --require-audio
```

The integration fixture creates a synthetic test card, test-pattern moving clip and test tone, assembles a real 120-frame (4-second, 30 fps) MP4, verifies audio presence/count, scans the full file, emits contact/boundary sheets, and rejects a short clip, existing output, and a missing requested audio stream. It is an engineering test, not a creative benchmark or proof of all host abilities.

Behavioural cases in evals.json are **review prompts**, not passed tests merely because JSON validates. Re-run actual ChatGPT and Claude host installs, then create comparable projects from the same approved brief/audio. Inspect opening, midsection and closing, actual motion coverage, phrase alignment and rendered overlays, visual legibility, speech, mix, and final edit.

See [v1.1.0 verification record](docs/verification-v1.1.0.md) for the independent production smoke test and remaining gates.
