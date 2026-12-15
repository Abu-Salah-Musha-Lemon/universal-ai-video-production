# Repurposing and Batch Video Workflows

## Long-form to short-form repurposing

1. Inspect the full source video and transcript.
2. Segment by topic, argument, demonstration, or audience question.
3. Select moments that are self-contained and preserve the necessary context.
4. Avoid misleading out-of-context edits or hooks that promise something the clip does not deliver.
5. Create a new 9:16 composition. Reframe faces, screen content, captions, and diagrams for the vertical canvas.
6. Add a hook, phrase-synced captions, and an ending that makes sense without the long-form context.
7. Export and QA each short independently.
8. Keep source timecodes and an edit decision list so revisions can be traced.

## Batch or recurring series

- Build a reusable template and component library, but keep the story and visuals specific to each episode.
- Store variable content in structured data rather than manually duplicating every scene.
- Use consistent brand tokens, voice, caption style, and end card.
- Keep one row per output in a tracker: title, source, duration, aspect ratio, status, render path, QA status, and publication status.
- Test the first one or two outputs manually before batch rendering the rest.
- Render variants in isolated work folders or branches so parallel jobs do not overwrite one another.
- Cap concurrency based on available CPU/GPU memory and provider rate limits.
- Record API errors and render failures; never treat a missing output as a successful upload.
- Recheck every output's opening, text, crop, captions, and end card. A correct master template does not guarantee every data variant is correct.

## Personalized videos

Use fictional or approved data. Do not leak CRM details, customer names, or private records into a public render or committed project. Keep a template, data schema, asset register, and per-recipient verification step. Require user approval before sending or publishing personalized videos.
