# Development guide

## Toolchain

| Tool | Version or source |
| --- | --- |
| Hugo Extended | `.hugo-version` |
| Node.js | `.node-version` |
| Python | `.python-version` |
| npm development tools | `package.json` and `package-lock.json` |
| GitHub Actions lint | actionlint 1.7.12 |
| Browser audit | Chrome/Chromium plus locked Playwright and Lighthouse |

VS Code Dev Containers installs Hugo Extended, Node.js and Python, recommends editor extensions, forwards ports 1313 and 8131, and runs `npm ci`. Alternatively install the versions above on your workstation. The shell scripts are intended for Bash on Linux, macOS or WSL; the Hugo installer and actionlint download fallback are Linux-specific. For other systems, install the pinned binaries using their official distributions.

For `npm run test:browser`, install Chrome/Chromium on your workstation or run `npm exec -- playwright install chromium` (on Debian-based systems use `npm exec -- playwright install --with-deps chromium` to install missing OS libraries). Set `CHROME_PATH` to an executable if needed. The dev container does not preinstall a browser.

## Everyday commands

```sh
npm ci
npm run dev
npm run lint
npm run build
npm run test:preview
npm run test:browser
bash scripts/check_workflows.sh
```

- `npm run dev`: Hugo live reload; excludes drafts and scheduled articles.
- `npm run preview`: local draft and future-content preview; do not expose it publicly.
- `npm run build`: removes only generated `public/`, checks pinned Hugo Extended, builds minified HTML, indexes published pages, validates site structure, links, metadata, schema, sitemap and RSS.
- `npm run test:preview`: checks a separate temporary build, then removes it. It never generates a Pagefind index.
- `npm run test:browser`: runs Playwright smoke tests and Lighthouse against the production output under its GitHub Pages prefix. Reports are written to ignored `.audit/`. Set `AUDIT_PORT` to use another local port.
- `npm run format`: formats only selected developer configuration files and the browser test.
- `bash scripts/check_workflows.sh`: checks Actions YAML; uses installed actionlint or downloads the verified pinned Linux release.

Hugo's development server does not build Pagefind. Run the production build and use the browser audit or serve `public/` under the configured project subpath to try search.

## Quality gates

The required `validate` job checks npm advisories (fails for high/critical findings) and runs Markdownlint, Prettier, actionlint, production and preview builds, Playwright, and Lighthouse. Lighthouse requires at least 95 for performance and 100 for accessibility, best practices and SEO in both modes. The CI artifact includes JSON audit reports and the local server log for diagnosis.

External link checking uses Lychee in a separate advisory job; transient service errors should not block deployment. Broken internal site links remain a hard failure.

## Dependencies

All npm dependencies are development-only and use exact direct versions plus an npm lockfile. Run `npm audit --audit-level=high` to inspect advisories; review low and moderate findings during dependency maintenance. Use `npm ci`, not ad hoc unversioned installs. When upgrading, update the manifest and lockfile together, review the diff, and run the full check suite. Dependabot proposes at most two monthly PRs per ecosystem; changes are reviewed, not automatically merged. Update Hugo and Node version files and Dev Container feature versions together.

Never commit `public/`, `node_modules/`, `.audit/`, generated statistics, credentials or local editor state.
