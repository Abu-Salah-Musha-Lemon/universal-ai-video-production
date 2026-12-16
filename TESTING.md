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
python scripts/validate_package.py dist/universal-ai-video-production-plugin-1.0.3.zip --kind plugin --compare-source
python scripts/validate_package.py dist/universal-ai-video-production-skill-1.0.3.zip --kind skill --compare-source
```

These are local structural tests, not the real ChatGPT or Claude installation tests. Complete the manual import checklist in [docs/packaging-troubleshooting.md](docs/packaging-troubleshooting.md).

Optional media QA requirements: FFmpeg and ffprobe in `PATH`; OpenCV is optional.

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
