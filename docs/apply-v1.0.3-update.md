# Apply the v1.0.3 update to the existing GitHub repository

This package updates the existing repository at:

`https://github.com/Abu-Salah-Musha-Lemon/universal-ai-video-production`

It is not a new repository. Keep your existing `.git` directory and remote configuration.

## Windows + GitHub Desktop

1. Commit or stash any unfinished changes in your existing local clone.
2. Download and extract `Universal-AI-Video-Production-v1.0.3-GitHub-Update.zip`.
3. Open the extracted `Universal-AI-Video-Production-v1.0.3` folder.
4. Copy **all contents**, including hidden folders, into the root of your existing local clone. Allow files to be overwritten. Do not copy an enclosing folder into the clone as a nested subfolder.
5. Confirm that the following paths now exist in the repository root:
   - `plugin.json`
   - `.agents/plugins/marketplace.json`
   - `.claude-plugin/plugin.json`
   - `.github/workflows/ci.yml`
   - `skills/universal-ai-video-production/SKILL.md`
6. Open GitHub Desktop, review the changed files, and commit with the message `Release validated plugin packages v1.0.3`.
7. Push to `main` and wait for the GitHub Actions workflow to pass.
8. After your reviewer approves the release, create and push tag `v1.0.3` to trigger the release workflow.

## Git command-line check

Run these commands from your existing clone after copying the update files:

```bash
git status
git add .
git commit -m "Release validated plugin packages v1.0.3"
git push origin main
```

Do not use `git init`, do not replace `origin`, and do not force-push.

## Import the plugin without updating GitHub first

If you only want to test the plugin in ChatGPT web, you can import `Universal-AI-Video-Production-Plugin-v1.0.3.zip` directly through Plugins → Add ZIP file when the option is available. That import is a separate personal copy and does not update the GitHub repository.


## Release assets

After CI passes and manual import verification is complete, create and push the version tag:

```bash
git tag v1.0.3
git push origin v1.0.3
```

The release workflow checks the tag/version and attaches the portable Plugin ZIP, Skill ZIP and checksum file. Users must choose the named assets under Releases, not Code → Download ZIP. The source update ZIP is for copying files into the repository, never for plugin installation.


If upgrading a v1.0.2 branch or release, commit these changes to a new hotfix branch from the reviewed v1.0.2 source, open a pull request to main, wait for both Ubuntu and Windows CI, and merge. Publish the new v1.0.3 tag from the merged commit; do not force-move the old tag or replace old release files.
