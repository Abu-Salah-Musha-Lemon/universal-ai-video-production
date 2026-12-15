# Screen Recording and Product Demo Production

Use this for software tutorials, app demos, websites, dashboards, and technical walkthroughs.

## Accuracy-first capture

- Prefer a real product build, real browser session, or supplied recording.
- Check the product version and the current UI before writing the step sequence.
- Use a local/staging environment and fictional test data where possible.
- Never expose production credentials, customer data, emails, private URLs, API keys, or real personal records.
- If the UI is mocked or rebuilt, label it as illustrative.
- Verify consequential actions and results in the actual product before claiming they work.

## Recording plan

For each step, specify:

- Starting screen/state.
- Cursor starting point and target.
- Action (click, type, drag, select, navigate).
- Whether narration should happen before, during, or after the action.
- Expected UI response.
- Result that must remain visible.

Use `before` when a click navigates to a new page and the narration describes the destination. Use `during` for typing, filling, dragging, or opening an in-place menu. Use `after` only when the result should appear before the explanation. Choose per step; do not apply one timing mode to every action.

## Capture quality

- Use a clean browser profile and predictable window size.
- Hide irrelevant desktop clutter and notifications.
- Use a cursor that is visible but not oversized.
- Capture at sufficient resolution for the target crop.
- Keep a brief hold after each action so the result can be read.
- Do not zoom so far that the viewer loses the surrounding context.
- Record a clean take; avoid fixing every cursor mistake with excessive overlays.

## Code-rendered UI

If the project needs repeatable product films, use real DOM snapshots or source components from a seeded local app. Verify each label and state against the product source or docs. Use fictional data, audit snapshots for private information, and keep the rendering deterministic. Do not invent a UI state merely because it looks plausible.

## Demo QA

- Does the page load and session persist?
- Is the correct screen visible before the action?
- Is the cursor visible at every consequential interaction?
- Does the expected state change actually occur?
- Are the captions away from the active control?
- Does the final video show the result, not just the click?
