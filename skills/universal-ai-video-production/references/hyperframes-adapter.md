# Hyperframes / HTML-Based Rendering Adapter

Use an HTML/CSS/JavaScript timeline when the project is naturally web-based, the visuals are mostly typography/UI/overlays, or the agent can author HTML more reliably than a React composition.

## Core model

A composition describes a canvas and duration. Clips/layers have start times, durations, and tracks. A paused timeline or deterministic time function controls every frame. The renderer seeks to a time and captures the corresponding frame.

## Production rules

- Keep rendering deterministic: no unseeded randomness, `Date.now()`, network-dependent state, or hidden state that changes between frames.
- Use CSS transforms, opacity, and explicit keyframes for camera moves, cursor paths, typing, highlights, and transitions.
- Keep the composition previewable at arbitrary timestamps.
- Separate reusable overlays (captions, callouts, cursor, toast, end card) from scene-specific content.
- Verify font loading, asset paths, timing, and render stability in the actual renderer.
- Render a short range first, then the full video.
- Keep the source HTML/CSS/JS, assets, captions, and rebuild command with the output.

## Choose between HTML and React

- Prefer HTML-based authoring when existing material is HTML/CSS or the animation is mostly DOM/layout-driven.
- Prefer Remotion when the project is already React-based or benefits from reusable React components and frame-driven composition logic.
- Neither framework is universally more powerful. Choose based on project stack, complexity, team familiarity, and rendering needs.

## Reference

Check current Hyperframes docs and package status before using:

- https://hyperframes.heygen.com/introduction
- https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/hyperframes.md
