# v1.1.0 verification record

- v1.0.3 portable plugin installation was owner-verified in ChatGPT and Claude directly via the README's release asset link. The v1.1.0 package retains the flat manifest layout.
- Automated local production tests include a four-second, 30 fps synthetic image/video + audio assembly, frame-count verification, contact and boundary samples, SRT timing, and failure cases.
- An independent forward test generated two original 640×360 motion-graphic clips (24 fps) and a synthetic audio test signal, then assembled a five-second MP4. Full decode read all 120 planned frames, audio and video duration both measured 5.000 seconds, and QA flagged deliberate graphic holds and silence for review. This was a reproducibility test, not a professional creative-quality certification.
- Validator tests cover timeline gaps/overlaps, invalid FPS, caption bounds, original filename checking, unsafe ZIP paths, and release integrity. Inspect test logs for actual results; skipped media tests do not prove FFmpeg support.
- Twenty behavioral evaluation prompts are provided for human/host testing. Schema validation is not a completed behavioral evaluation.
- Live ChatGPT and Claude v1.1.0 installation, Windows GitHub runner, and subjective creative/word-sync review remain separate acceptance tests. Do not advertise them as passed on the basis of local tests.
