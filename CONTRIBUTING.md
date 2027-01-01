# Contributing

Propose changes through the repository's issue templates. Discuss scope before implementing major changes. This website uses the existing [proprietary license](LICENSE); public visibility is not an open-source grant.

## Pull requests

1. Create a focused branch from current `main`, and keep unrelated changes out.
2. Use the pinned toolchain in the [development guide](docs/development.md); install it with `npm ci`.
3. Keep content accurate and accessible. Verify claims, links and licenses against their sources.
4. Run `npm run lint`, `npm run build`, `npm run test:preview`, `npm run test:browser` and `bash scripts/check_workflows.sh`.
5. Update tests and the [changelog](CHANGELOG.md) where appropriate. Document any checks you could not run.
6. Open a pull request with a summary, validation results and screenshots for visual changes. Wait for the required CI check and maintainer review.

Follow the [editorial guide](docs/editorial-guide.md) for article approval and scheduling. Do not commit generated output, secrets, unapproved personal profile links, tracking code or unpublished private information. Report security-sensitive concerns using [SECURITY.md](SECURITY.md).
