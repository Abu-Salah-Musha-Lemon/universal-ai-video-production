# Production Pipeline

This reference expands the master workflow into an execution plan. Use it when the user asks for a complete video, not merely advice.

## Phase A — Intake and feasibility

1. Inventory scripts, audio, footage, images, logos, fonts, reference videos, project folders, and delivery requirements.
2. Record duration and technical metadata with `ffprobe` or an equivalent tool.
3. Check the available renderer, editor, browser automation, image/video generation, transcription, TTS, and audio tools.
4. Identify blockers: missing final voiceover, inaccessible assets, unclear factual claims, unavailable software, or rights concerns.
5. State reasonable assumptions rather than asking about every optional preference.

## Phase B — Editorial plan

1. Define audience, viewer promise, purpose, platform, language, duration, tone, and CTA.
2. Select a genre playbook.
3. Transcribe and align the voiceover if supplied.
4. Break narration into meaning-sized beats.
5. Decide what each beat must communicate and the best visual form: footage, screen capture, diagram, chart, typography, animation, avatar, or a combination.
6. Create the storyboard and edit decision list.
7. Check claims and asset rights.

## Phase C — Art direction

1. Choose a style family that fits the genre and brief.
2. Define colour, typography, grid, margins, safe zones, components, transitions, caption treatment, and motion rules.
3. Build one representative scene or a short visual test to verify readability and style.
4. Reuse the same design tokens and components across the project.

## Phase D — Asset production

1. Capture real UI or footage where factual accuracy matters.
2. Generate only the shots that genuinely benefit from generative video.
3. Build diagrams, charts, titles, labels, captions, and UI overlays programmatically where precision matters.
4. Keep an asset register with source, licence, attribution, and verification status.
5. Keep private data out of screenshots and generated assets.

## Phase E — Edit and render

1. Assemble the narration/primary action first.
2. Place scene boundaries at meaning changes, not at arbitrary intervals.
3. Add visuals and motion in causal order.
4. Add captions, music, and sound effects.
5. Preview the full timeline.
6. Render a draft, inspect, and fix issues.
7. Render the final output and save all rebuildable source material.

## Phase F — Quality assurance and delivery

1. Run metadata, black-frame, duplicate-frame, freeze-candidate, silence, and loudness checks when tools are available.
2. Create contact sheets at regular intervals and around cuts.
3. Inspect all scene boundaries and high-risk sections at full resolution.
4. Listen to the final mix if playback is available.
5. Confirm the file opens and matches the requested format.
6. Deliver the MP4, source project, captions, poster, and QA report as appropriate.

## Stop conditions

- Do not render a factual software demo with invented UI states.
- Do not use an asset with unclear rights if the risk is material.
- Do not claim the video is final if the render failed, the output cannot be opened, or a critical QA check failed.
- Do not delete or overwrite the user's original assets to make room for generated output.
