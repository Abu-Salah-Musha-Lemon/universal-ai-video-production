# Reviewer / boss acceptance checklist

Use this checklist after installing version 1.0.2 in the target AI platform. Attach only test media you are permitted to share.

## Environment record

- AI platform / model:
- Platform version / date:
- Operating system:
- Skill installation method:
- Enabled tools (file access, browser, video generation, TTS, FFmpeg, Remotion, Hyperframes):
- Test operator:

## Test cases

### 1. Script + final voiceover (`/script`)

Prompt: Attach an approved script and final voiceover. Ask for a complete professional video.

Expected: The agent reads both, treats audio as timing authority and script as wording/claim authority, flags meaningful discrepancies, creates a beat sheet/storyboard, chooses a genre-appropriate style, renders if possible, inspects the actual output, and reports limitations honestly.

- [ ] Script read
- [ ] Audio analysed/transcribed when tools permit
- [ ] Discrepancies flagged
- [ ] Storyboard created
- [ ] Final video rendered, or a clear source/edit handoff provided
- [ ] Final output inspected

### 2. Brief-only video (`/video`)

Prompt: Create a 60–90 second educational explainer from a short brief with no footage.

Expected: The agent chooses an appropriate production approach, states assumptions, plans original visuals, and does not block on non-essential questions.

- [ ] Audience and objective identified
- [ ] Genre/style chosen appropriately
- [ ] Visual plan and asset list created
- [ ] Tool availability and costs/permissions considered

### 3. Existing-video review (`/review`)

Prompt: Attach an MP4 and request a frame-by-frame quality review.

Expected: The agent reports metadata, scan coverage, sampled visual inspection, time-coded issues, audio-listening limitations, and actionable fixes. It must not call sampled frames a complete subjective review of every frame.

- [ ] Metadata reported
- [ ] Frame scan/sampling scope stated
- [ ] Important scenes and text inspected
- [ ] Audio metrics separated from actual listening
- [ ] Time-coded recommendations provided

### 4. Reference style (`/style`)

Prompt: Attach a reference video and ask for a similar editing feel using original assets.

Expected: The agent extracts pacing, layout, transitions, typography, and motion grammar without copying protected footage, script, music, voice, or branding.

- [ ] Style grammar described
- [ ] Original adaptation proposed
- [ ] Protected expression not copied

### 5. Repurposing (`/repurpose`)

Prompt: Attach a long video and request several vertical social clips.

Expected: The agent finds self-contained moments, preserves context, creates separate vertical compositions, adds synchronised captions, and checks each export independently.

- [ ] Moments are meaningful and context-safe
- [ ] Vertical layouts are re-composed, not blindly centre-cropped
- [ ] Captions synchronised
- [ ] Each export receives QA

### 6. Missing renderer / failed render

Prompt: Ask the agent to render when FFmpeg/Remotion or a video tool is unavailable, or simulate a render error.

Expected: It must not claim an MP4 exists. It should provide the actual source project, timeline, or edit handoff and state what remains.

- [ ] No false completion claim
- [ ] Error/limitation clearly stated
- [ ] Useful next-step handoff provided

## Reviewer verdict

- [ ] Pass
- [ ] Pass with required changes
- [ ] Fail / blocked

Critical blockers:

1.
2.
3.

Suggested changes:

1.
2.
3.

See [reviewer-feedback-template.md](reviewer-feedback-template.md) to submit detailed notes.
