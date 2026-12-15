# Remotion Adapter

Use Remotion when the video benefits from React components, deterministic frame-based animation, reusable scenes, editable compositions, or repeatable data-driven rendering.

## Before coding

1. Inspect the existing project, package manager, Node version, lockfile, and current Remotion package versions.
2. Preserve user changes and existing project structure.
3. If no project exists, use the current official Remotion starter workflow. Do not scaffold over a non-empty folder.
4. Check the current Remotion documentation and the installed version before choosing imports or APIs. The supplied reference archive identified version 4.0.550; that is a source snapshot, not a promise that it is current.
5. Check current Remotion licensing and commercial-use terms before production use.

## Implementation principles

- Use frame/time-driven deterministic animation. The same frame must render the same pixels; avoid unseeded randomness and time-dependent output.
- Use the renderer's frame hooks and video configuration for timing. Convert seconds to frames using the active FPS.
- Use explicit scene/clip boundaries for multi-scene videos and separate editable units for independently timed clips.
- Keep animations inside the renderer's supported timing model. Browser CSS transitions or animations may not render deterministically in a frame-seeking pipeline.
- Use reusable components for titles, captions, lower thirds, cursor paths, UI frames, diagrams, charts, and transitions.
- Keep fonts and media in the project's asset directory and verify they load during rendering.
- Preview in the available Studio/player before rendering the final output.
- Render the final video only when the user has requested a finished video/export; that request is explicit authorization to render.

## Recommended workflow

1. Read the current official Remotion create, markup, captions, rendering, multimedia, and Studio docs relevant to the task.
2. Create or update the composition.
3. Preview the whole composition in Studio/player.
4. Inspect representative frames at scene boundaries and high-motion points.
5. Render a draft, fix errors, then render the final output.
6. Run `ffprobe`/FFmpeg QA and re-open the final file.

## Current references

- Official skills and install guide: https://www.remotion.dev/docs/agents/skills
- Official docs: https://www.remotion.dev/docs
- Official skills repository: https://github.com/remotion-dev/skills

Optional upstream skill install (check current command first):

```bash
npx remotion skills add
```

or, when Remotion is not installed in the project:

```bash
npx skills add remotion-dev/skills
```

The user-supplied `skills-main.zip` contained Remotion skill material labelled 4.0.550. Those upstream skill files are not redistributed in this package because the supplied archive did not include an explicit licence. This adapter is original guidance; install the official upstream skills separately if needed.
