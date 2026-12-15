# Platform and Technical Delivery

Choose export settings based on the destination and current platform requirements. These are common starting points, not universal limits.

## Composition formats

| Format | Typical canvas | Use |
|---|---:|---|
| Landscape 16:9 | 1920×1080 | YouTube, websites, presentations |
| Vertical 9:16 | 1080×1920 | Shorts, Reels, TikTok, mobile-first |
| Square 1:1 | 1080×1080 | Feed placements and square social posts |
| Portrait 4:5 | 1080×1350 | Feed-first social placements |

Rebuild layouts for each aspect ratio. Do not simply crop the centre of a landscape composition when that cuts off titles, people, UI, or diagrams.

## Common export starting point

- Container: MP4.
- Video: H.264 for broad compatibility; use a higher-quality mezzanine/master codec when the workflow requires it.
- Pixel format: commonly `yuv420p` for broad playback compatibility.
- Frame rate: match the intended timeline/source cadence; use constant frame rate if required by the platform or downstream editor.
- Audio: AAC stereo; 48 kHz is a common video-production sample rate.
- Resolution: use the target canvas, but do not claim upscaling creates source detail.
- Bitrate/quality: choose based on resolution, motion, text density, and platform guidance. Inspect fine text and gradients after compression.

## Delivery variants

If the user asks for multiple platforms, render separately composed variants. Check safe areas for titles, captions, logos, and CTAs. Confirm that the opening and ending remain coherent after each adaptation.

## Final file verification

Run `ffprobe` on the exported file, open it, and confirm duration, resolution, frame rate, codecs, audio presence, and file integrity. Recheck the output after any final audio or caption change.
