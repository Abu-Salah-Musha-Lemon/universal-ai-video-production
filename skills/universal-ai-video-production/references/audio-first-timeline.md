# Audio-first timeline and synchronization

## Timing contract

1. Inspect the actual voice file and approved script. Preserve original syllables, pitch and timing unless the user approves a recut. Extract duration and measured phrase timestamps; only use word-level emphasis if word timestamps were genuinely measured.
2. Reconcile script, audio, subtitle, and intended visuals. Log meaningful discrepancies. A supplied SRT is a timing input, not evidence that it matches the audio.
3. Choose timeline FPS and dimensions before building scenes. Use integer, half-open frame ranges `[start_frame, end_frame)`; the next scene starts at the prior end frame. Quantize absolute cue times, not each scene duration independently, to avoid accumulated rounding error.
4. Set the narration-based end to the first frame boundary at or after the measured audio end (ceil(audio_seconds × fps)). Only add a motivated tail with an explicit reason. Never cut speech to fit a preset.
5. Separate semantic beat, shot, text cue and motion event. A multi-shot passage can share a narration beat; a shot can span several captions. Keep one scene list as the source of truth for all exports.
6. For important words/events, map the measured audio anchor to a specific frame; review whether the image should anticipate, coincide with, or follow the narration. Do not force an exact cut on every word. The validator's ±250 ms warning is a review heuristic, not a universal editorial target.
7. Verify the exported MP4 against the frame plan and listen/watch around cues. Timecodes and duration cannot prove actual semantic sync, lip sync, or correct Bengali pronunciation.

## Machine-readable handoff

Copy [timeline.json](../templates/timeline.json) into the project directory and fill it with actual local paths, measured timings and `visual_intent`. This is a starter with placeholder asset paths, not a ready-to-render project.

- `timing_source`: `measured_audio`, `measured_source`, or `estimated`.
- `voiceover`: object with `path`, `duration_ms`, and optional `tail_reason`, or null for a deliberately silent project.
- `asset.type`: image or video; for video use `source_start_ms` if needed.
- `motion_type`: native_video, generated_video, screen_capture, motion_graphic, animated_still, static_still. Classify by actual asset, not aspiration. Precompose motion_graphic assets as video; a static graphic image is static_still or animated_still.
- `events`: frame, meaningful label, optional audio anchor in milliseconds and anchor source (measured_word, measured_phrase, measured_event (non-verbal sound or action), estimated, not_applicable).
- Default fit=contain; use cover only after inspecting the crop. Non-cut transitions require support in the selected renderer.
- Set `requires_native_motion` when the brief specifically calls for moving subjects/footage. A still-image camera move does not satisfy that request by itself.

Run from the skill folder (or use its absolute script path):

```bash
python scripts/timeline_qa.py project/timeline.json --srt project/captions.srt --out project/timeline-qa.json
```

For an existing SRT alone:

```bash
python scripts/timeline_qa.py --srt captions.srt --duration-ms 173100
```

Fix structural failures before rendering. Warnings about reading speed, short holds, still fractions and cue drift require editorial judgment. Caption reading units are an approximate codepoint-based heuristic, not an exact Bengali grapheme/reading-speed measure.

## Fallback rendering

If the host has FFmpeg/ffprobe but lacks a richer renderer, deliver a real cut-based assembly rather than an empty storyboard when the input assets suffice. Prepare original stills or video shots, and use a proper text-shaping renderer to precompose captions/graphics where required. Run:

```bash
python scripts/render_assembly.py project/timeline.json project/assembly.mp4
python scripts/media_qa.py project/assembly.mp4 --timeline project/timeline.json --srt project/captions.srt --require-audio
```

The fallback implements cuts, contain/cover, a gentle center push on animated stills, and a single original narration track. It validates local assets, clip durations, scene frame counts, and final video frame count. It does not generate video, render event overlays, burn SRT, mix music, support arbitrary transitions, or animate character bodies; precompose those with the selected richer renderer. Supply SRT separately when not burned. Label an assembly lacking requested effects as a draft. Never replace genuine motion with animated stills without disclosure.

## Revisions

After a script change, re-align the recording or request new narration, regenerate the timing sheet and captions, re-render affected shots, and run QA on the new final file. Keep the prior export intact. Compare planned vs decoded frame count, end duration, and caption range before delivery.
