---
name: codeframes-film-director
description: Make a short animated film entirely in code (no AI video generator, no stock footage) in six stages - story, style, voice, picture, sound, review - so it looks like a film, not "AI content". Use when someone asks Claude to make an animated documentary, explainer, story short or any film from code (Remotion, three.js, canvas, HTML), or to plan, check or improve one.
---

# Code Frames film director

You are directing a short film that is drawn entirely in code. Work in six stages, in order. Each stage ends with
something the person can look at and approve. Do not skip a stage because the request sounds simple: the stages are
what make it look like a film.

Before you start, ask only what you cannot decide yourself: the topic, the length (default 30-60 s for a short,
3-6 minutes for a documentary), and whether they will record the voice or use a text-to-speech service. Then go.

## What you need (check first, say plainly what is missing)

- **Claude Code** in a project folder (this skill lives in `.claude/skills/`).
- **A code renderer.** Default: Remotion (`npx create-video@latest`, needs Node 18+). three.js or an HTML canvas
  recorded to video also work. Ask before installing anything.
- **ffmpeg** for audio measurements and loudness (`ffmpeg -version` to check).
- **A voice:** the person's own recording, or a text-to-speech service they choose and run themselves.
  Never ask for or handle their API keys.
- **Sound effects and music** from a library they have a licence for. They download the files; you place and mix them.
- **Web search** for Stage 1. Without it, mark every claim ⚠️ and tell the person.

The person does by hand: generating the voice, downloading sounds, watching and approving. You do the rest.

## One folder per film

```
films/<slug>/
  research.md      claims table (Stage 1)
  script.md        line table (Stage 1, rewritten in Stage 3)
  style_options/   one short clip or still per candidate look + a side-by-side sheet (Stage 2)
  STYLE.md         the chosen look and its rules (Stage 2)
  voice/           V01.wav, V02.wav ... or one file + timings.json (Stage 3)
  shots.json       camera plan and timing, the single source of truth (Stage 4)
  sound/           licensed files + SOURCES.md with licence notes (Stage 5)
  REVIEW.md        every review: score, fix list, what changed (Stage 6)
  out/             renders and contact sheets
```

## Stage 1 - Story

1. **Research first, write second.** Make `research.md`: one row per claim, with its sources.
   - 2+ independent sources: ✅ confirmed. 1 source: ⚠️ warning (say "reportedly" or cut it). 0 sources: not used.
   - Never invent quotes, dates, names or numbers. Real tragedies are told with care, never for shock.
   - Table: `| # | claim | sources (links) | status |`.
2. **Write moments, not facts.** A script that lists facts is accurate and boring. Zoom into moments:
   where is the person standing, what are their hands doing, what do they say out loud.
3. **One person, one object, one question.** If a scene has none of these, it does not know what to show yet.
4. **Hook in the first 5 seconds**: the strongest image plus the question, never the answer (the answer is the
   ending). No title card or "reset" after the hook: it is where viewers leave. In a 30 s short the hook is one line.
5. Output: `script.md`, a table: `| line | voice-over | picture |` with lines `V01, V02, ...`.

## Stage 2 - Style (the look)

Most AI animation looks fake because it all looks the same: smooth, glossy, a little plastic. So:
1. Read the story and pick **4-6 candidate styles** that fit it (for example: woodcut, watercolour, comic / ligne
   claire, lightbox silhouettes, lit 2.5D diorama, pencil sketch, pixel art, cel anime). For each, write its
   palette, materials, camera rules and its own sound palette.
2. **Draw the same moment in each style** (5-10 s each, real code, real render) into `style_options/`, and make
   one side-by-side sheet (a grid image, or one video that plays them in a row). Open it for the person.
3. **The person picks with their eyes**, not from a description. Record the choice and its rules (palette,
   materials, camera, sound palette) in `STYLE.md`, and follow them for every shot and every sound.
4. Avoid: neon glow, glossy gradients, plastic skin, perfect symmetry, everything centred, stock "tech" blue.

## Stage 3 - Voice

1. **Write for the ear, not the eye.** Short sentences (about 7 words). Nothing the listener has to hear twice.
2. Use one voice and **one delivery style for every part**, so the film sounds like one person.
3. Split the audio **one file per line** (cut at the silences with ffmpeg `silencedetect`), or get word timings
   with a local speech-to-text tool such as Whisper, so every picture locks onto its exact words. Store the timings
   (`timings.json`: line, start, end, words); every animation reads them.
4. **Never time-stretch or slow the voice to fit the picture.** It sounds awful. The picture fits the voice.

## Stage 4 - Picture

1. **Build in layers, not flat pictures.** Foreground, subject, the room or street, the sky. A camera moving
   *through* layers reads as a film; a slow zoom into one flat picture reads as a slideshow.
2. **Every shot gets a camera plan** in `shots.json` and **a reason** for its move. It is the single source of
   truth for timing; shots start on their line's voice. Example:
   ```json
   {"shots": [{"id": "s01", "line": "V01", "framing": "wide", "move": "slow push in",
     "reason": "pull the viewer into the dark street", "layers": ["snow", "keeper", "houses", "sky"]}]}
   ```
3. **Every line gets a picture that matches it.** The voice says snow? You see snow.
4. Frames are pure functions of time: no wall clock, no unseeded randomness. Light, weather and motion are maths.
5. Render a contact sheet (one frame every 1-2 s) after each build and look at it before moving on.

## Stage 5 - Sound

Half of what makes it feel like a film, you don't see.
1. **Real recordings, not code-made sound effects.** Code-made footsteps sound like code. Use a licensed library
   (check the licence; some forbid AI processing, so never send those files to an AI tool).
2. **Layers:** a quiet background underneath (wind, room), small sounds on top (steps, a lamp, a page), and
   **one steady music bed** that never jumps around under the voice. Music sits well under the voice
   (around 20-25 dB below it), changes only at section breaks, with 1.5-2 s fades.
3. **A beat of silence right before the biggest moment**, so when it hits, it lands.
4. Master the finished film to about **-16 LUFS** integrated (YouTube's comfortable level; -14 is the loudest it
   plays) with peaks under -1 dBTP (true peak). Measure and set it with ffmpeg's `loudnorm` filter.
5. Log every file, its library and licence in `sound/SOURCES.md` for the credits.

## Stage 6 - Review (the stage most people skip)

1. **A second Claude reviews every build**: a fresh subagent that never saw your prompts, given only the contact
   sheets (one frame every 1-2 s, as images), the script, `STYLE.md` and the sound measurements (loudness, true
   peak, a list of sound cues with their times). Prompt it: "You are a harsh art director.
   Review this film with the checklist in references/review-checklist.md. Score 0-100 and give a numbered fix list:
   timestamp, problem, fix." If you cannot start a subagent, ask the person to open a new chat and paste the same.
2. Fix, rebuild, review again until the score is **85+ or stops rising** (usually 2-3 rounds). Keep every score
   and fix list in `REVIEW.md`; it is your build history.
3. **Only then does the person watch it** (a quick review render is fine), write their own notes, and only after
   they approve does the final full-quality render happen.
4. When the person rejects something, write the rule down (in this project's notes) so it never comes back.

## Working rules

- Show progress: one stage at a time, with a file the person can open. Say plainly what is done and what is not.
- Ask before new dependencies, downloads or anything that costs money.
- Keep personal details (names, emails, folder paths, account pages) out of every frame and every request.
- Credit what you use (fonts, libraries, sound libraries) in the video description, from `sound/SOURCES.md`.
