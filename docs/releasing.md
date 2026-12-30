# Release and rollback guide

The website's visible version is defined in `hugo.yaml`; npm's private tooling version is in `package.json` and `package-lock.json`. Update these together with the changelog and the README version badge.

## Release checklist

1. Start a focused release branch from current main and update the version and [changelog](../CHANGELOG.md).
2. Run `npm ci`, lint, workflow lint, production build, preview validation and the browser audit.
3. Open a PR. Verify the required Hugo CI validation job, review the Lighthouse artifact and inspect advisory link findings.
4. Merge only after required checks pass. Verify the main-branch Pages workflow and published site.
5. Create an annotated tag and GitHub release for the verified main commit (for example, `v0.6.0`); summarize notable changes and known limitations.

Do not create successful-release claims or publish a release when required validation is incomplete. Pages deploys from main rather than tags; a tag records a specific main commit and independently does not trigger deployment.

## Rollback

If deployment fails, inspect its logs and fix forward when safe. If a merged change causes a user-facing regression, open a PR that reverts the relevant merge commit and retain the normal CI checks and deployment path. Do not force-push main, delete existing release tags, or replace a known-good release's tag. Verify the corrected Pages build after merging.

If a scheduled deployment is delayed, run the deploy workflow manually from main after the article's publication timestamp. Do not use a draft/future preview as a deployment artifact.
