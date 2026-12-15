# Motion Graphics and Editing Grammar

## Motion hierarchy

1. Primary motion: reveals the main idea, subject, action, or result.
2. Secondary motion: directs attention or explains a relationship.
3. Ambient motion: adds atmosphere only when it does not compete with content.

If everything moves, nothing is important.

## Useful animation patterns

- Fade + short translation for titles and cards.
- Staggered reveals for lists and comparisons.
- Focus zoom and highlight border for UI.
- Draw-on lines for process flows and diagrams.
- Mask reveals for charts, maps, and image groups.
- Controlled camera push or pan for large compositions.
- State transitions for before/after, loading, success, and error.

## Timing guidance

Use the narration and visual complexity to decide duration. As initial design ranges, a title entry may take roughly 0.3–0.7 s, a related-item stagger 0.12–0.3 s, and a focus zoom 0.35–0.9 s. These are starting points, not mandatory timings. Give important diagrams and results a readable hold.

## Cause and effect

For a tutorial action, sequence the visual clearly: cursor approach → target focus → click/type → interface response → result. Keep the UI context visible enough that the viewer understands where the action happened.

## Transitions

Prefer a cut, motivated push, short dissolve, wipe, or match cut when it serves the scene. Avoid long crossfades between two busy UIs, constant zooms, repeated whip pans, random glitch presets, and transitions that delay comprehension.

## Editing rhythm

- Cut at idea changes, speaker changes, or meaningful actions.
- Use J-cuts and L-cuts when audio should lead or trail the picture.
- Remove dead time, not every breath or natural pause.
- Keep a deliberate pacing curve: hook, development, proof, resolution.
- Do not accelerate a complex tutorial step just to make the edit feel fast.

## Data and diagram animation

Animate the relationship, not just the objects. Use consistent direction, units, labels, and state. Do not animate data in a way that changes its meaning or hides uncertainty.

## Remotion note

In frame-based renderers, motion must be deterministic as a function of frame/time. Do not rely on browser CSS transitions that are not controlled by the renderer. Read `remotion-adapter.md` and the current official docs before coding.
