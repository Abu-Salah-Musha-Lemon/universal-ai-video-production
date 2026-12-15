# Contributing

Thank you for helping improve Universal AI Video Production.

## Before opening a change

- Check existing issues and avoid duplicate reports.
- Keep the core `SKILL.md` concise; place detailed guidance in the smallest relevant file under `references/`.
- Do not add provider pricing, model limits, or version-specific claims without a current source and a checked date.
- Do not add third-party source text unless its licence permits redistribution. Add attribution and preserve required notices.
- Do not include private footage, credentials, unreleased client material, or personal data in examples.

## Required checks

```bash
python scripts/validate_repository.py
python -m unittest discover -s tests -v
```

When changing agent behaviour, add or update an evaluation case in `skills/universal-ai-video-production/evals/evals.json`.

## Pull requests

Describe the problem, proposed change, affected workflows, compatibility impact, and tests performed. For visual or rendering changes, include a sample output or a reproducible description when you have permission to share it.

## Versioning

This project follows semantic versioning:

- Patch (`1.0.x`): fixes and clarifications without changing intended behaviour.
- Minor (`1.x.0`): backward-compatible capabilities or workflows.
- Major (`x.0.0`): incompatible structure or workflow changes.
