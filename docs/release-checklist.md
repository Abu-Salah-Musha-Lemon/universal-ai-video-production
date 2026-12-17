# Public release checklist

Complete this before publishing a public release or distributing an updated plugin package.

## Ownership and licensing

- [ ] Confirm that you own or have permission to publish the Bengali source skill and reference-board image supplied in `Bangla tech explainer editing-v1.zip`.
- [ ] Confirm the source attribution and MIT notice for adapted Marketing Skills material are preserved.
- [ ] Confirm no Remotion source text is being redistributed without a clear licence.
- [ ] Confirm all fonts, music, footage, logos, screenshots, and generated assets used in future example projects have appropriate rights.
- [ ] Review `LICENSE`, `NOTICE.md`, and `THIRD_PARTY_NOTICES.md`.

## Repository readiness

- [ ] Run `python scripts/validate_repository.py`.
- [ ] Run `python -m unittest discover -s tests -v`, ensuring FFmpeg media smoke tests actually run on Ubuntu.
- [ ] Render a representative creative project and verify the resulting audio, frames and captions with the new tools.
- [ ] Confirm CI passes on GitHub.
- [ ] Check README links and installation instructions.
- [ ] Validate root `plugin.json` against the portable Agent Plugins schema.
- [ ] Run `python scripts/build_release.py` and verify both ZIPs plus SHA-256 checksums.
- [ ] Test the actual Plugin ZIP via ChatGPT web's Add ZIP file and Claude's compatible import flow.
- [ ] Test the Skill ZIP separately in Claude / Agent Skills.
- [ ] Confirm that GitHub source archives are not advertised as installable ZIPs.
- [ ] Confirm `.agents/plugins/marketplace.json` points to the intended repository/ref.
- [ ] Check that no API keys, `.env` files, private user media, or client data are committed.
- [ ] Check author and version metadata: Abu Salah Musha Lemon / 1.1.0.

## Reviewer acceptance

- [ ] Complete the reviewer checklist in `docs/reviewer-checklist.md`.
- [ ] Record test platform, model, tools, outputs, and limitations.
- [ ] Resolve all critical failures before release.

## Publish

1. Update the existing `Abu-Salah-Musha-Lemon/universal-ai-video-production` repository with the reviewed files.
2. Preserve hidden folders, including `.github/`, `.claude-plugin/`, and `.agents/`.
3. Confirm the `main` branch contains root `plugin.json`, `skills/`, and the marketplace catalog.
4. Wait for the GitHub Actions validation workflow to pass.
5. After reviewer approval, create and push the tag `v1.1.0`.
6. The release workflow validates the tag, builds and attaches both ZIPs plus SHA-256 checksums. Confirm the named assets are available under Releases.

**Important:** If rights to the Bengali reference board or source material cannot be confirmed, do not publish those files publicly. Remove or replace them with original material and update the notices before release.
