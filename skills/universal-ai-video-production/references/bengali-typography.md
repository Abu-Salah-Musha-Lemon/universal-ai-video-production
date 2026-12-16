# Bengali and Multilingual Typography

Use this reference whenever the video contains Bengali, mixed Bengali-English, or other complex scripts.

## Bengali rendering

- Prefer a font with reliable Bengali glyph coverage and conjunct shaping, such as Noto Sans Bengali or Hind Siliguri when installed and licensed for the intended use.
- Check the actual font file and renderer. A font name in CSS does not prove the font was found.
- Inspect যুক্তাক্ষর, রেফ, য-ফলা, র-ফলা, ব-ফলা, কার, মাত্রা, punctuation, numerals, and fallback glyphs at full resolution.
- Avoid splitting a conjunct, dependent vowel sign, or punctuation at a line boundary.
- Keep Bengali words intact where possible. Wrap by meaning and spoken phrase.
- Use Unicode text consistently. If text looks corrupted, check encoding and normalization before changing the wording.

## Mixed Bengali-English

- Keep official product names, keyboard shortcuts, code, commands, and standard technical terms in their correct form.
- Do not transliterate every English term into Bengali if that makes the instruction less precise.
- Use a compatible Latin font with similar weight and x-height to the Bengali font.
- Avoid abrupt changes in font weight or baseline when mixing scripts.
- Check English numerals, Bengali numerals, punctuation, brackets, and arrows for consistency.

## Captions

- Default to phrase-level captions with natural line breaks.
- Use one or two lines, not a paragraph block.
- Keep enough screen time for reading; shorten the on-screen paraphrase only when the user permits it and keep the full transcript available separately.
- Use a solid or translucent backing when footage is busy.
- Never let captions cover the active control, a face, a chart label, or an important result.

## Proofing process

1. Extract all on-screen text to a review list.
2. Compare it against the approved script and source UI.
3. Inspect full-resolution frames for shaping and clipping.
4. Export a proof frame from the actual final renderer; browser preview alone may differ.
5. Check the final MP4 on a phone-sized viewport as well as a desktop display.
6. Have a fluent human proofread high-impact or public-facing text when available.

## Common failure modes

- Font fallback changes the look or breaks conjuncts.
- Bold weight causes matra collisions or cramped line spacing.
- Captions are technically inside the frame but hidden by app controls.
- Long English terms force awkward Bengali line breaks.
- AI-generated images/videos contain pseudo-Bengali text. Replace it with editable text overlays.

## Mobile proof and cue timing

Before batch render, create a proof frame containing the longest Bengali caption, mixed Bengali/English names, digits and representative conjuncts; inspect the exported frame and a phone-sized version. Use an actual shaping-capable renderer (e.g. HTML/browser or a text-shaping library with an available font). Rendering individual Unicode codepoints with naive image text routines can corrupt clusters. Avoid text baked into generated visual assets; precompose correct text as a separate layer.

If word-level timestamps are absent, keep phrase-level emphasis instead of estimating karaoke onset for every word. Log whether timing comes from an aligned transcript, supplied SRT or provisional text. The SRT validator detects overlap and out-of-bounds cues and flags approximate reading-speed risks, not spoken-word mismatch or glyph errors. Visually check all critical text and use native-language proofing where possible.
