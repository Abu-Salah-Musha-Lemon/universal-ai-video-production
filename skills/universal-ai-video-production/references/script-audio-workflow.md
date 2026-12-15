# Script + Voiceover Workflow (`/script`)

Use this workflow when the user provides a complete script and an audio narration and expects a finished video.

## Source-of-truth rules

- The approved script defines intended wording, terminology, facts, and claims.
- The supplied voiceover defines what was actually spoken and the true timing.
- Captions must match the spoken audio, not an unrecorded rewrite.
- If the script and recording materially differ, log the exact line and ask whether to use the recorded line or replace the audio. Do not silently conceal the mismatch.
- Minor punctuation and transcription errors may be corrected against the approved script when the spoken wording is clearly the same.

## Procedure

1. Read the entire script, including headings, footnotes, source notes, and CTA.
2. Inspect the audio file metadata and listen/transcribe it if the environment supports audio review.
3. Produce a transcript with phrase/word timestamps where possible.
4. Compare transcript against script. Create a discrepancy list.
5. Segment the script into meaning-sized beats. A beat should communicate one idea, action, question, proof point, or transition.
6. Map each beat to a visual purpose. Do not simply place a generic stock clip behind every sentence.
7. Build a timing sheet with start, end, spoken phrase, visual, on-screen copy, animation, source asset, and caption text.
8. Use the voiceover waveform/transcript to place visual events. Keep a visual hold long enough for the viewer to understand the action.
9. Generate or capture required assets. Keep readable text, numbers, code, UI labels, and captions as editable overlays.
10. Assemble, render, and inspect the full video.

## Timing rules

- Voiceover duration is the first timing estimate. Do not stretch the video with arbitrary pauses to fit a preset template.
- Do not speed up speech to compensate for a bloated storyboard unless the user approves.
- Do not force a cut every second. A scene can persist while its focus, caption, or highlighted item changes.
- Use phrase-synced captions by default. Word-level highlighting is an optional stylistic treatment, not the default subtitle system.
- Leave a readable hold after important results, diagrams, or UI state changes.

## If one input is missing

- **Script only:** estimate timing and mark it provisional. Ask whether the user wants a TTS voice track only if voice is essential and no default is inferable.
- **Audio only:** transcribe, create a provisional script, and flag uncertain words/names before producing a fact-sensitive video.
- **Neither:** ask for the brief or offer to develop the script if the user wants that included.
- **Audio is inaccessible:** do not claim exact sync. Build a provisional edit map from the script and disclose that audio alignment remains unverified.

## Default deliverables

- Final script/transcript alignment note.
- Storyboard/edit decision list.
- SRT or VTT captions if supported.
- Final MP4 and source project when rendering is available.
- A short list of script/audio discrepancies and unresolved pronunciations.
