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
