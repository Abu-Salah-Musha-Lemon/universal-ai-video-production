# Public release checklist

Complete this before changing the GitHub repository from private to public or publishing a public release.

## Ownership and licensing

- [ ] Confirm that you own or have permission to publish the Bengali source skill and reference-board image supplied in `Bangla tech explainer editing-v1.zip`.
- [ ] Confirm the source attribution and MIT notice for adapted Marketing Skills material are preserved.
- [ ] Confirm no Remotion source text is being redistributed without a clear licence.
- [ ] Confirm all fonts, music, footage, logos, screenshots, and generated assets used in future example projects have appropriate rights.
- [ ] Review `LICENSE`, `NOTICE.md`, and `THIRD_PARTY_NOTICES.md`.

## Repository readiness

- [ ] Run `python scripts/validate_repository.py`.
- [ ] Run `python -m unittest discover -s tests -v`.
- [ ] Confirm CI passes on GitHub.
- [ ] Check README links and installation instructions.
- [ ] Check that no API keys, `.env` files, private user media, or client data are committed.
- [ ] Check author and version metadata: Abu Salah Musha Lemon / 1.0.0.

## Reviewer acceptance

- [ ] Complete the reviewer checklist in `docs/reviewer-checklist.md`.
- [ ] Record test platform, model, tools, outputs, and limitations.
- [ ] Resolve all critical failures before release.

## Publish

1. Create a GitHub repository named `universal-ai-video-production` (or another available name).
2. Upload the extracted repository folder, including hidden `.github/` and `.claude-plugin/` directories.
3. Confirm the default branch contains the README and skill folder.
4. Wait for the GitHub Actions validation workflow to pass.
5. Create and push the tag `v1.0.0` after reviewer approval.
6. The release workflow builds and attaches the standalone Agent Skill ZIP.

**Important:** If rights to the Bengali reference board or source material cannot be confirmed, do not publish those files publicly. Remove or replace them with original material and update the notices before release.
