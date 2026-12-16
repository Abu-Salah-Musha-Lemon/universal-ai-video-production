# Audio Engineering for Video

## Priority order

1. Dialogue/voiceover intelligibility.
2. Natural dynamics and consistent perceived level.
3. Music that supports the mood without masking speech.
4. Sound effects that clarify an action or transition.
5. Technical delivery and sync.

## Voice processing chain

Use only what the recording needs:

- Noise reduction or room-noise repair, conservatively.
- High-pass filtering when rumble is present.
- EQ to reduce muddiness and improve intelligibility.
- Compression for level consistency without flattening natural emphasis.
- De-essing if sibilance is distracting.
- Manual gain automation for uneven phrases.
- De-click/de-plosive repair when required.

Do not over-denoise, over-compress, or remove breaths so aggressively that the voice sounds artificial.

## Music and effects

- Choose music that matches the genre, pace, and emotional tone.
- Duck music under speech using automation or sidechain compression.
- Avoid vocals or melodic hooks that compete with the narration unless intentionally requested.
- Place clicks, impacts, whooshes, and confirmation sounds only where they support meaning.
- Check the opening, transitions, pauses, and ending for abrupt music cuts or loop seams.

## Measurement

- Measure integrated loudness, loudness range, and true peak with a standards-aware meter.
- A common online-video starting point is around -16 to -14 LUFS integrated and no higher than about -1 dBTP true peak, but platform, genre, and source requirements can differ. Follow the target platform's current specification when one is provided.
- 48 kHz is a common video-production audio sample rate. Convert only during a controlled export; do not assume 96 kHz automatically improves a compressed source.
- Check stereo compatibility and mono fold-down where important.

## Final listening pass

Listen to the final exported file, not only the source mix. Check speech clarity, background music level, plosives, clipping, distortion, mouth clicks, noise, SFX balance, and sync. If the agent cannot listen to audio, state that the audio was measured but not subjectively auditioned.

## v1.1.0 audio-first finishing workflow

Keep an untouched narration source and separate voice, music, ambience, and sound-effect tracks where the editor permits. Record measured source duration before edits. Create a narration-first rough mix, listen for intelligibility, then place intentional sound cues against measured phrase/action anchors. Duck music only during phrases and ease the level through natural gaps; check that a compression or limiter setting does not distort the voice. If an automated loudness normalizer is used, measure first, choose target from the platform brief, process with measured parameters, then measure and audition the exported mix again. Avoid applying a target blindly to music stems or silence.

Make the first/last words, transitions, pauses, and tail explicit review points. Measure voice/video duration on the final file but do not claim spoken alignment or natural listening quality from these metrics alone. Use the script-based fallback for an original narration track only; do not claim it performed music mixing, spatial sound, or noise cleanup. For a final rich mix, use an audio editor or an explicitly built audio pipeline with separate stems.
