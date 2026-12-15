# Frame-by-Frame and Final Video QA

## Three levels of inspection

### 1. Whole-file technical scan

Use `ffprobe` and, when available, FFmpeg/OpenCV to inspect:

- Duration, resolution, aspect ratio, frame rate, pixel format, codec, bitrate, and audio streams.
- Decodable frame count and any corrupt packets/errors.
- Black-frame candidates.
- Exact duplicate or near-duplicate adjacent frames.
- Long static/freeze candidates. A freeze detector may flag intentional holds; review them rather than automatically calling them defects.
- Silence intervals and audio loudness/true peak.
- Audio/video duration mismatch and unexpected tail padding.

### 2. Visual sampling

- Generate contact sheets at regular intervals (for example, every 0.5–1.0 seconds for a short video) and around scene cuts.
- Inspect the first frame, last frame, each scene boundary, high-motion sections, and every text-heavy/critical UI section at full resolution.
- Review a sample at the actual platform display size, especially on a phone for vertical videos.
- Use OCR only as a helper. Manually verify high-impact wording, numbers, labels, and Bengali text.

### 3. Playback review

Watch the final MP4 at normal speed. Confirm pacing, transition continuity, captions, cursor actions, visual rhythm, audio clarity, music balance, and sync. If playback is not available, state that the review was technical/sampled rather than a full subjective watch.

## Critical visual checks

- No clipped text, logos, captions, faces, or UI controls.
- No accidental black/blank frame or missing media.
- No incorrect UI action, wrong cursor target, impossible state, or fake result.
- No abrupt scale/crop changes that hide context.
- No caption overlap with key information.
- No Bengali glyph shaping or fallback errors.
- No flicker, jitter, unintended repeated frame, or temporal artefact.
- No chart axis, number, map, or label that misrepresents the data.
- Opening promise matches the video content; ending is intentional.

## Critical audio checks

- Voiceover matches the intended script or discrepancies are disclosed.
- No clipping, distortion, harsh denoise, or distracting noise.
- Music and effects do not mask speech.
- Audio/video sync is correct.
- The final mix has been listened to when playback is available.

## Report honesty

Use precise wording:

- `All frames decoded and scanned programmatically` is not the same as `every frame visually inspected`.
- `93 frames visually sampled` is not the same as `full visual review`.
- `Loudness measured` is not the same as `audio listened to`.
- `Preview rendered` is not the same as `final MP4 rendered`.

Use `PASS`, `PASS WITH DISCLOSURES`, or `DRAFT / BLOCKED`. A critical failure must be fixed or disclosed.
