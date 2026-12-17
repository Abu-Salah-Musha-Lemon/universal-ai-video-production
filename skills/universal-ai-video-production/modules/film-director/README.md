# Code Frames film director (free Claude skill)

The six-stage method from the Code Frames video "How I make animated films with Claude Code": story, style, voice,
picture, sound and review, written as one skill that Claude reads before it starts.

## You need
Claude Code, Node 18+ (for Remotion, the default renderer), ffmpeg, a voice (your own or a text-to-speech
service you run) and sounds you have a licence for. The skill checks these first and tells you what's missing.

## Install (Claude Code)
1. Download this folder.
2. Put it in your project at `.claude/skills/codeframes-film-director/` (create the folders if they don't exist).
3. Start Claude Code in that project and ask, for example:
   "Use the codeframes-film-director skill to make a 60-second animated short about the last lighthouse keeper."

It works with any code renderer (Remotion, three.js, plain HTML canvas). It does not include any styles, fonts,
sounds or third-party code; it tells Claude how to work.

## What's inside
- `guide.md`: the six stages and their rules
- `references/review-checklist.md`: what the reviewing Claude checks

Licence: MIT. Made by Code Frames (youtube.com/@codeframes).
