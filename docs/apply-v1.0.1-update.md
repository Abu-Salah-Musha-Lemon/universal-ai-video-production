# Apply the v1.0.1 update to the existing GitHub repository

This package updates the existing repository at:

`https://github.com/Abu-Salah-Musha-Lemon/universal-ai-video-production`

It is not a new repository. Keep your existing `.git` directory and remote configuration.

## Windows + GitHub Desktop

1. Commit or stash any unfinished changes in your existing local clone.
2. Download and extract `Universal-AI-Video-Production-v1.0.1-GitHub-Update.zip`.
3. Open the extracted `Universal-AI-Video-Production-v1.0.1` folder.
4. Copy **all contents**, including hidden folders, into the root of your existing local clone. Allow files to be overwritten. Do not copy an enclosing folder into the clone as a nested subfolder.
5. Confirm that the following paths now exist in the repository root:
   - `plugin.json`
   - `.agents/plugins/marketplace.json`
   - `.claude-plugin/plugin.json`
   - `.github/workflows/ci.yml`
   - `skills/universal-ai-video-production/SKILL.md`
6. Open GitHub Desktop, review the changed files, and commit with the message `Add portable Agent Plugin package v1.0.1`.
7. Push to `main` and wait for the GitHub Actions workflow to pass.
8. After your reviewer approves the release, create and push tag `v1.0.1` to trigger the release workflow.

## Git command-line check

Run these commands from your existing clone after copying the update files:

```bash
git status
git add .
git commit -m "Add portable Agent Plugin package v1.0.1"
git push origin main
```

Do not use `git init`, do not replace `origin`, and do not force-push.

## Import the plugin without updating GitHub first

If you only want to test the plugin in ChatGPT web, you can import `Universal-AI-Video-Production-Plugin-v1.0.1.zip` directly through Plugins → Add ZIP file when the option is available. That import is a separate personal copy and does not update the GitHub repository.
