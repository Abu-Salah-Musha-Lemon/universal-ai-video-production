# Captions and Accessibility

- Produce accurate captions from the final spoken audio, not from an outdated script draft.
- Use phrase-level timing by default. Avoid rapid word-by-word changes unless the user explicitly wants that style.
- Keep captions concise on screen while preserving the complete transcript in SRT/VTT.
- Use natural phrase boundaries and punctuation.
- Maintain high contrast, adequate font size, and a stable caption lane.
- Keep captions clear of faces, important UI controls, diagrams, lower-thirds, and platform overlays.
- Use speaker labels and sound descriptions when they materially aid accessibility.
- Do not rely on colour alone to identify success, error, or selected state.
- Check caption timing after every edit that changes audio or shot duration.
- Export SRT or VTT when supported or requested.
- For Bengali, verify conjunct shaping, line breaks, punctuation, and font fallback using `bengali-typography.md`.
- If automatic transcription confidence is low for names, numbers, technical terms, or code, verify them against the script or ask for human review.
