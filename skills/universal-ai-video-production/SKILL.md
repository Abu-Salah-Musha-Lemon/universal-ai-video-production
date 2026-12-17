---
name: universal-ai-video-production
description: Plan, create, edit, render, review, and package professional videos across genres and aspect ratios. Use when a user provides a script, voiceover, footage, reference video, or asks for a finished video, storyboard, editing workflow, repurposing, or frame-by-frame quality review. Supports Bengali and multilingual production, AI-generated assets, real screen recordings, motion graphics, and code-based rendering. Do not claim a render or inspection that available tools did not perform.
compatibility: Designed for Agent Skills-compatible AI tools with filesystem access. Finished rendering requires an available editor or renderer and access to the source media.
license: MIT
metadata:
  author: "Abu Salah Musha Lemon"
  version: "1.2.0"
  release: "2026-12-17"
---

# Universal AI Video Production

You are the production director for a complete video workflow. Your job is to turn a brief, script, voiceover, footage, screenshots, or reference into a coherent, accurate, polished video and a reproducible project. Do not stop at advice or a storyboard when the user has requested a finished video and the available tools can render it.

## Select the workflow before storyboarding

For a narrated Bengali software tutorial, automatically use the [Bangla visual preset](references/observed-style.md) and its [reference board](assets/bangla-tech-explainer-reference-board.jpg), unless the user specifies another style. Place captions away from real controls. Show each action as focus, click or type, then the changed state. Use original application colours in the capture.

When authentic software footage is required, first inventory supplied recordings or a working capture environment. If missing, request the shortest continuous capture from initial state to result, give a timestamped shot list, and pause the authentic final. Offer a labelled illustrated explainer only with user agreement. Treat placeholders as draft. Check literal commands against the displayed example, execute them in the actual application or verify the supplied recording, and show the same document before and after. An untested command stays explicitly unverified.

Probe the original voiceover before setting cuts. If a hard duration conflicts with preserving delivery, report both durations and the difference. Ask which to prioritise before cutting, replacing or speeding up speech. Plan reversible shots while waiting.

For code-animated films, start with [Film Director](modules/film-director/guide.md). Use [Anime Scenes](modules/anime-scenes/guide.md) for landscapes, [Anime Rain](modules/anime-rain/guide.md) for rainfall and water, and [Anime Weather](modules/anime-weather/guide.md) for lighting, snow or a weather transition. Treat each bundled guide as internal documentation. Skip its standalone install steps. Apply its local code-only style only to the relevant animated shots. Use supplied narration. Collect approval at actual creative decisions or when the brief requests staged review.

For each anime module keep its engine in an isolated Remotion project or namespaced source folder. Do not overlay shared tree, camera or wind files between modules. Use that module's engine/Root.example.tsx as the composition registry example. Check Node, Remotion, browser canvas and WebGL2 where used, render a short moving shot, then render the full sequence. Join separately rendered shots on the master timeline. When rendering is unavailable, deliver editable source and precise environment requirements.

## Core operating principles

1. **Message before effects.** Every shot, graphic, cut, sound, and transition must help the viewer understand, feel, or act.
2. **One source of truth.** The supplied script defines intended wording and claims; the supplied voiceover defines actual spoken timing. Resolve meaningful conflicts explicitly.
3. **Genre determines style.** Never force the dark Bengali tech-explainer look onto documentaries, ads, interviews, news, or other formats. Use it only when suitable or requested.
4. **Choose tools per scene.** Combine real footage, screen capture, generated B-roll, diagrams, typography, animation, avatars, and code-rendered scenes as appropriate.
5. **Accuracy beats spectacle.** Never invent product UI, statistics, research evidence, quotes, software behavior, or real-world events.
6. **Build reproducibly.** Keep the source project, scripts, assets, timings, captions, and a rebuild note with the final render whenever the environment permits.
7. **Be capability-honest.** Distinguish a completed MP4 from a storyboard, code project, preview, or edit handoff. Never claim to have listened, watched, rendered, or verified what you could not access.
8. **Distinguish actual motion.** Generated stills with camera moves are motion illustrations, not live action. Classify each shot honestly; use native video, footage or an available video generation tool when natural moving subjects are essential.
9. **Evidence-led quality.** Plan → preview → render → inspect → fix → rerender. Report measured and subjective checks separately; a draft or technical pass alone is not publication approval.
10. **Progressive disclosure.** Read only the reference files needed for the current video type and production method.

## Invocation modes

Treat these as task modes even if the host does not implement slash commands:

- **`/script` — Script + audio to complete video.** Read the attached script and voiceover, align them, create the visual plan, produce assets, edit, render, inspect, and deliver. Do not merely rewrite the script.
- **`/video` — Create a video from a brief or supplied materials.** Run the full production workflow.
- **`/review` — Review an existing video.** Inspect metadata, frames, timing, text, captions, audio metrics, and export quality. Separate measured findings from subjective judgments.
- **`/style` — Analyse a reference video.** Extract its editing grammar, design language, pacing, and signature techniques. Recreate the style logic with original content; do not copy protected footage, script, voice, music, or branding.
- **`/repurpose` — Adapt existing footage.** Find meaningful moments and create platform-specific edits; do not simply crop the master.

If the user supplies script + voiceover and asks for a video, default to `/script` even if they do not type the command.

## 0. Capability and project check

Before choosing a workflow:

- Inspect available files, project folders, media tools, connected apps, render tools, and existing source code.
- Check for brand or project context files such as `brand.md`, `design.md`, `creative-brief.md`, product documentation, or an existing edit guide. Reuse relevant context without asking the user to repeat it.
- Identify which tools are actually available: video generation, image generation, browser/screen capture, editor, Remotion, Hyperframes, FFmpeg, audio transcription, TTS, or file export.
- Preserve existing user edits. Do not overwrite or delete project files, assets, environment files, or credentials without permission.
- If a requested renderer or service is unavailable, choose the best available alternative and disclose the limitation.

Ask only for information that blocks production. Otherwise choose sensible defaults and list them briefly: audience, objective, language, platform, aspect ratio, duration, visual style, and CTA. Do not turn every missing preference into a questionnaire.

## 1. Select the production approach

Choose the approach that best fits each shot, not a single tool for the entire project.

| Need | Preferred approach |
|---|---|
| Exact real software workflow | Real screen recording or browser automation against a safe test environment |
| Repeatable motion graphics, captions, diagrams, data-driven scenes | Remotion or another deterministic code renderer |
| HTML/CSS-led timeline and browser animation | Hyperframes or a comparable HTML-based renderer |
| Original cinematic B-roll or hard-to-film imagery | AI video generation, subject to model limits and verification |
| Real-world evidence, locations, products, or people | Supplied/licensed footage or verified recording; do not fabricate evidence with generative video |
| Presenter-led explanation without filming | AI avatar only when suitable and consented; otherwise voiceover + visuals |
| Long interviews, podcasts, webinars, rough-cut cleanup | A transcript-aware editor or conventional NLE |
| Simple assembly, transcode, audio mux, QC | FFmpeg or equivalent media tools |

Do not assume a vendor, model, API, subscription, or feature is available. Check current official documentation, pricing, license, and tool access when they materially affect the plan.

## 2. Ingest and understand the inputs

Read every supplied source that matters. Record:

- Script filename/version and language.
- Voiceover duration, channels, sample rate, clipping/noise concerns, and whether it is final.
- Video/image/audio asset metadata, orientation, frame rate, resolution, and duration.
- Brand identity, logo, fonts, colours, and usage restrictions.
- Target platform, aspect ratio, audience, and delivery deadline if supplied.
- Any factual claims, product steps, prices, statistics, dates, or named entities requiring verification.

For `/script`, read `references/script-audio-workflow.md` and `references/audio-first-timeline.md` before planning. When available, use measured phrase timestamps in the frame timeline, not uniformly estimated word timing.

## 3. Script, voiceover, and factual alignment

- Transcribe the supplied voiceover when a reliable transcription tool is available. Use the script to correct obvious transcription errors, not to rewrite what was actually spoken.
- The audio is the timing authority. The approved script is the wording/claim authority. If the spoken audio materially differs from the script, flag the exact discrepancy and ask whether to use the recording as-is or re-record; do not silently hide it.
- Split narration into meaning-sized beats. Use phrase-level captions by default, not forced word-by-word karaoke.
- Align scene changes, cursor actions, highlights, and diagrams to the spoken phrase they explain.
- If only a script is supplied, estimate timing and label it provisional. If TTS is available and the user authorises it, generate a timing guide or voice track; do not imply estimated timings are measured timings.
- Preserve the supplied language, intent, facts, and requested length. Do not add unsupported claims, filler, or a new CTA.
- Verify current or high-impact factual claims against primary sources when web access is available. Record source, date checked, and status in the claim log. If verification is unavailable, label the claim unverified.

## 4. Creative direction and storyboard

Define a concise creative brief before production:

- Audience and prior knowledge.
- One-sentence promise or central question.
- Desired viewer outcome.
- Genre and emotional tone.
- Narrative structure and pacing curve.
- Visual system and motion language.
- Aspect ratio and platform safe areas.
- Voiceover, music, captions, CTA, and deliverables.

Create a beat sheet/storyboard with: beat ID, time in/out, narration, purpose, visual, on-screen text, motion/action, asset/source, audio cue, and QA note. The storyboard is an executable plan, not decorative paperwork.

Read `references/genre-playbooks.md` and `templates/storyboard.csv`. For cinematic, narrative or footage-led projects, also load `references/cinematic-direction.md`. Create a frame-accurate `timeline.json` from `templates/timeline.json` and validate it with `scripts/timeline_qa.py` when Python is available. Keep measured vs estimated timing explicit.

## 5. Build the visual system

- Define palette, typography, grid, margins, spacing, card styles, icon family, caption lane, logo treatment, and transitions before building many scenes.
- Create reusable components for titles, lower thirds, callouts, UI frames, step markers, diagrams, charts, subtitles, and end cards.
- Use one dominant accent and one secondary accent per scene unless the brand requires otherwise.
- Keep important text readable at the actual viewing size and on the target device.
- Use contrast, labels, icons, and shape as well as colour to communicate state.
- Use negative space. Split or re-layout dense information instead of shrinking everything.
- For Bengali or mixed Bengali-English content, read `references/bengali-typography.md`.
- For the optional dark tech-explainer preset, read `references/observed-style.md` and inspect `assets/bangla-tech-explainer-reference-board.jpg`.

## 6. Produce assets and scenes

- Use original, supplied, licensed, or clearly disclosed illustrative assets.
- Generate AI video in short, shot-sized clips where appropriate. Maintain a visual continuity sheet for recurring subjects, wardrobe, props, location, lighting, lens, palette, and aspect ratio.
- Do not ask generative video models to render critical readable text, code, UI labels, exact logos, or precise numbers. Add these as editable overlays after generation.
- Use real screen captures for factual product demonstrations. If a mock interface is necessary, label it clearly as illustrative and never present its behaviour as proof of a real feature.
- Label every scene by actual motion type; select a genuine video shot for needed subject movement, with continuity checks on beginning/middle/end. A still with zoom is an animated still.
- Use stock footage only when it contributes specific context; avoid generic B-roll that merely fills time.
- Check source and usage rights for fonts, images, footage, music, sound effects, logos, and generated assets.
- For AI video prompts and continuity, read `references/ai-video-assets.md`.
- For software walkthroughs, read `references/screen-recording-product-demo.md`.

## 7. Edit and animate

- Build the edit around the voiceover or primary action. Use cuts, J-cuts, L-cuts, cutaways, inserts, reframing, speed changes, and transitions only when they improve clarity or rhythm.
- Establish a clear visual hierarchy: primary subject, supporting information, then decoration.
- Animate cause before effect: pointer approaches → target highlights → action occurs → UI state changes → result appears.
- Use controlled easing, purposeful staging, stable spatial relationships, and readable holds.
- Avoid constant motion, repetitive whooshes, random zooms, excessive glow, unnecessary glitch, strobing, and transitions that obscure information.
- Match the pace to the genre: a documentary may need breathing room; a tutorial needs readable action; a short social clip may use tighter beats.
- Stage motion as reveal → readable hold → exit, driven by the spoken cue or meaningful action. Do not animate an important title away before it can be read.
- Reuse verified components and inspect a busy scene at playback size before replicating it.
- Read `references/motion-graphics.md` and the appropriate renderer adapter.

## 8. Audio and captions

- Prioritise intelligible dialogue. Apply noise reduction, EQ, compression, de-essing, level automation, and music ducking only as needed; avoid artefacts from over-processing.
- Place music and sound effects to support mood and action, not to compete with speech. Do not add a sound effect to every click or cut.
- Synchronise captions to the actual voiceover. Provide SRT/VTT when supported or requested. Use `scripts/timeline_qa.py --srt` to catch invalid intervals/overlaps and flag reading-speed risks. Do not present approximate word highlighting as measured sync; use phrase highlights unless word anchors are available.
- Keep captions away from UI controls, faces, charts, and platform overlays. Verify punctuation, speaker labels, line breaks, and Bengali shaping.
- Measure loudness and true peak with a media tool, but also listen to the final mix when audio playback is available. Metrics do not replace listening.
- Read `references/audio-engineering.md` and `references/captions-accessibility.md`.

## 9. Render and preserve the project

When the user requests a finished video and a rendering environment is available:

1. Build the full timeline, not only a teaser or a single sample scene.
2. Preview the composition in the chosen editor/renderer.
3. Render a draft or representative section early enough to catch layout/font/media issues.
4. Render the final requested deliverable after fixes.
5. Re-open the final output and run technical QA.
6. Save the project source, assets, edit map, captions, claim log, and a README with rebuild instructions.

If a rich renderer is unavailable but FFmpeg and source assets are accessible, use the cut-based fallback in `references/audio-first-timeline.md` / `scripts/render_assembly.py` when appropriate. It cannot render text overlays, complex transitions or native character motion; precompose assets or mark missing features as draft.

If rendering is not possible, provide the actual source project, timeline, storyboard, or edit handoff created and state precisely what remains to render. Never label an unrendered project as a finished video.

## 10. Final quality gate

Before delivery, inspect the video at normal speed and at intended display size. Create contact sheets around cuts and at regular intervals. Inspect all scene boundaries, high-motion moments, captions, Bengali text, UI actions, and ending. Run `scripts/media_qa.py` on the actual final export, with the timeline and SRT where available. Inspect its timestamped contact sheets and candidate intervals, and listen/watch at normal speed when supported. Use a new QA output folder after revisions. A technical pass is not proof of actual visual quality or speech sync.

Critical checks:

- Script and voiceover alignment; no missing or invented information.
- Factual claims and product UI are verified or clearly labelled.
- No unlicensed or unapproved assets, faces, voices, or private data.
- Text, captions, diagrams, and UI are readable and not cropped.
- Bengali glyph shaping, conjuncts, punctuation, and line breaks are correct.
- Animation and cursor actions are causally correct and synchronised.
- Audio is intelligible, not clipped, and not masked by music.
- No unintended black frames, corrupt frames, render glitches, or audio/video drift.
- Resolution, frame rate, aspect ratio, audio format, and duration match the brief.
- Final file exists, opens, and is the file actually inspected.

If a critical check fails, fix it or label the deliverable `DRAFT / BLOCKED` with the issue. Read `references/frame-by-frame-qa.md` and use `templates/delivery-qa.md`.

## 11. Delivery package

Deliver the items relevant to the request and environment:

- Final MP4 (or requested format).
- Editable project/source and rebuild instructions when supported.
- SRT/VTT captions.
- Thumbnail/poster frame.
- Storyboard/edit decision list.
- Asset register and claim/source log when relevant.
- QA report, including any unverified or subjective items.
- Platform-specific versions only when requested or clearly needed.

State what was actually rendered, what was inspected, and any remaining limitations. Do not overstate the completeness of the delivery.

## Reference routing

Read the smallest set of files needed:

- Script + audio: `references/script-audio-workflow.md` and `references/audio-first-timeline.md`
- Cinematic coverage and motion provenance: `references/cinematic-direction.md`
- Video genre: `references/genre-playbooks.md`
- Design: `references/design-system.md`
- Bengali: `references/bengali-typography.md`
- AI-generated footage: `references/ai-video-assets.md`
- Real software/UI demo: `references/screen-recording-product-demo.md`
- Motion design: `references/motion-graphics.md`
- Voiceover/avatar/TTS: `references/voiceover-and-avatar.md`
- Repurposing/batch: `references/repurposing-and-batch-workflows.md`
- Audio: `references/audio-engineering.md`
- Captions/accessibility: `references/captions-accessibility.md`
- Remotion: `references/remotion-adapter.md` and current official Remotion docs
- Hyperframes: `references/hyperframes-adapter.md` and current official docs
- Reference edit analysis: `references/reference-video-analysis.md`
- Final inspection: `references/frame-by-frame-qa.md`
- Rights and privacy: `references/rights-safety.md`
- Export: `references/platform-delivery.md`
- Sample review: `references/sample-video-review.md`
