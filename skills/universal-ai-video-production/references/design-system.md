# Visual Design System

Use this as a starting framework. The brief and brand guide override these defaults.

## Choose a style family

- **Dark tech explainer:** near-black navy, restrained cyan/teal accents, atmospheric light, rounded cards, diagrams, and staged UI. Use the supplied `observed-style.md` and reference board when this style is requested.
- **Clean educational:** light or neutral canvas, clear typography, diagrams, numbered steps, minimal decoration.
- **Documentary/editorial:** photographic imagery, restrained lower thirds, maps, archival labels, and a consistent grade.
- **Cinematic:** shot-driven composition, controlled contrast, deliberate lens/camera language, and sound-led transitions.
- **Corporate/data:** brand palette, strong grid, charts, metrics, labels, and precise data hierarchy.
- **Social/creator:** larger safe-area text, tighter pacing, expressive captions, and platform-native framing.

Do not combine all styles in one video. Choose one dominant visual grammar and use secondary treatments only when justified.

## Design tokens

Define tokens before building scenes:

| Token | Purpose | Example for dark tech preset |
|---|---|---|
| Background | Main canvas | `#070C18` |
| Surface | Cards/panels | `#141F30` |
| Primary text | Main copy | `#F3F6FA` |
| Secondary text | Supporting copy | `#AAB6C8` |
| Focus | Active item | `#32D4E8` |
| Highlight | One key word/number | `#F5D84A` |
| Success | Verified state | `#34D399` |
| Warning | Risk/error | `#F16B80` |

These values are illustrative starting points, not sampled reference values. For a client brand, use approved brand colours.

## Layout

- Use a consistent grid and alignment system. A 12-column grid and 8 px spacing rhythm are useful starting points for 16:9 layouts.
- Keep a clear safe area for captions, logos, platform controls, and UI.
- Use consistent margins, card padding, corner radius, border weight, icon style, and shadow strength.
- Do not shrink an entire composition to fit excessive copy. Split the information or change the layout.
- For vertical layouts, create a dedicated composition with larger text and platform-safe bottom/top margins.

## Typography hierarchy

Define roles such as display, section title, body, label, caption, and metadata. Limit unrelated font families. Check font availability, weights, glyph coverage, and rendering in the final renderer.

## Components to build once

- Title/section card
- Lower third and subtitle strip
- Numbered step and progress indicator
- UI/browser frame and cursor
- Highlight border, tooltip, and callout
- Comparison/result cards
- Diagram nodes, arrows, and connectors
- Chart and source label
- End card and CTA

## Visual QA

Check consistency across the opening, middle, and ending. Confirm that colour is not the only signal, all text is readable at actual playback size, and no component drifts between scenes.
