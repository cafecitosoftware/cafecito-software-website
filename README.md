# Cafecito Software website

<p align="center">
  <a href="https://cafecitosoftware.github.io/cafecito-software-website/">
    <img src="static/images/brand/logo-1024.png" width="144" alt="Cafecito Software Moka pot logo">
  </a>
</p>

<p align="center"><strong>Small studio. Thoughtful software. Fueled by cafecito.</strong></p>

[![Visit website](https://img.shields.io/badge/visit-website-7B4B2A?style=for-the-badge&logo=githubpages&logoColor=white)](https://cafecitosoftware.github.io/cafecito-software-website/)
[![Hugo CI](https://github.com/cafecitosoftware/cafecito-software-website/actions/workflows/ci.yml/badge.svg)](https://github.com/cafecitosoftware/cafecito-software-website/actions/workflows/ci.yml)
[![Pages deployment](https://github.com/cafecitosoftware/cafecito-software-website/actions/workflows/deploy.yml/badge.svg)](https://github.com/cafecitosoftware/cafecito-software-website/actions/workflows/deploy.yml)
[![Version](https://img.shields.io/badge/version-v0.6.0-966342?style=flat-square)](CHANGELOG.md)
[![Hugo Extended](https://img.shields.io/badge/Hugo_Extended-0.147.9-FF4088?style=flat-square&logo=hugo&logoColor=white)](https://gohugo.io/)
[![Node.js](https://img.shields.io/badge/Node.js-24-339933?style=flat-square&logo=nodedotjs&logoColor=white)](https://nodejs.org/)
[![Pagefind](https://img.shields.io/badge/search-Pagefind-6B705C?style=flat-square)](https://pagefind.app/)
[![GitHub stars](https://img.shields.io/github/stars/cafecitosoftware/cafecito-software-website?style=flat-square&logo=github)](https://github.com/cafecitosoftware/cafecito-software-website/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/cafecitosoftware/cafecito-software-website?style=flat-square)](https://github.com/cafecitosoftware/cafecito-software-website/commits/main/)
[![License](https://img.shields.io/badge/license-All_rights_reserved-534036?style=flat-square)](LICENSE)

The official website of Cafecito Software, an independent software studio. The website showcases [Oreo Flavors](https://github.com/cafecitosoftware/oreo-flavors) only.

If you enjoy the studio's work, consider [starring this repository](https://github.com/cafecitosoftware/cafecito-software-website). Stars help people discover the project and show what readers find useful.

## Quick start

The easiest way to develop is to open the repository in VS Code and select **Reopen in Container**. For a native setup, install Hugo Extended 0.147.9, Node.js 24.24.0, Python 3.12, Git, and (for browser audits) Chrome or Chromium.

```sh
npm ci
npm run dev
```

Open http://localhost:1313.

```sh
npm run lint
npm run build           # clean Hugo build, Pagefind, rendered-site validation
npm run test:preview    # separately validate drafts and scheduled articles
npm run test:browser    # Playwright, mobile/desktop Lighthouse
```

The browser audit serves the generated website under its production project URL prefix. Optional public project counts can be refreshed with `python3 scripts/fetch_github_stats.py`. The site still builds if GitHub statistics are unavailable.

See the [development guide](docs/development.md) for tool versions, local setup and troubleshooting.

## Structure

- `content/` — editable pages, blog entries, project bundles.
- `themes/cafecito/` — bespoke templates, SCSS and browser scripts.
- `data/social.yaml` — official company links.
- `static/images/brand/` — Moka pot logo and editable social artwork.
- `static/images/projects/` — actual project screenshots.
- `scripts/check_site.py` — rendered-site checks (including internal links).
- `.github/workflows/` — build validation and GitHub Pages deployment.

Create a project with `hugo new content projects/my-project/index.md`. Supply its description, real project URLs, and cover image in the front matter and bundle. Set `featured: true` to show it on the homepage. Create a blog post with `hugo new content blog/my-post.md`. See the [editorial guide](docs/editorial-guide.md) for review, categorization, and publishing. Preview drafts and scheduled articles with `hugo server --buildDrafts --buildFuture`; production excludes both drafts and future-dated articles. Draft files remain visible in this public repository. Project cards use `projectTags` independently from blog taxonomies.

## Site search and community

Pagefind 1.6.0 indexes only published project and blog detail pages from the normal production build. Draft previews are never indexed or deployed. Search works in the browser using locally hosted assets; visiting the search page sends no query to a third-party service. Use a static server with the configured project URL prefix to preview search after indexing (Hugo server alone does not create the search bundle). Sharing buttons are outbound links only. GitHub metrics are fetched at build time; missing metrics are omitted, not estimated.

## Search and discoverability

Set a unique `description` and, when helpful, `seoTitle` in each page's front matter. Keep titles and copy natural; do not add keyword stuffing or fabricated reviews. `cover` and `coverAlt` override the studio social image. The blog RSS feed is advertised on every page.

The site emits a connected Schema.org JSON-LD graph, with blog articles, visible breadcrumbs, and the actual Oreo Flavors software application and downloadable dataset. CI checks the rendered metadata, canonical and sitemap consistency, social image assets, RSS links and expected schema types; Lighthouse audits the homepage. These checks are not a promise of indexing or rich-result eligibility.

The project is hosted at a subpath of `cafecitosoftware.github.io`: crawlers only honor robots.txt at the host root, so our generated project robots.txt does not control the whole host. Google's named-site and favicon displays are also host-level features. The 404 page uses a noindex meta directive. Search Console and Bing verification are deferred (#9 and #10); do not include account-specific verification tokens until approved.

## Deployment

Live site: [Cafecito Software](https://cafecitosoftware.github.io/cafecito-software-website/).

Two workflows have distinct responsibilities:

- **Hugo CI** (`ci.yml`): builds and validates pull requests targeting `main`. It also audits the homepage in Lighthouse mobile and desktop modes, can run manually, and has no Pages deployment permissions.
- **Deploy Hugo to GitHub Pages** (`deploy.yml`): builds, validates, and publishes pushes to `main`, including merged pull requests. Scheduled runs rebuild every Wednesday at approximately 9:07 AM Eastern to publish eligible articles. Manual runs deploy only from `main`. The build must pass before deployment runs.

Both workflows use the same version files, locked npm development tools and production build script. Configure the `validate` status check from Hugo CI as a required check in the main branch ruleset if it is not already required.

In **Settings → Pages → Build and deployment**, select **GitHub Actions**. The default GitHub Pages project URL is configured in `hugo.yaml`; do not configure a custom domain or add a CNAME file until explicitly requested.

Review the workflow results in Actions after merging. A release tag is not required for a deployment. See the [release guide](docs/releasing.md) for release validation and rollback.

## Maintainer guides

- [Architecture and decisions](docs/architecture.md)
- [Development and quality checks](docs/development.md)
- [Editorial guide](docs/editorial-guide.md) and [publishing checklist](docs/publishing.md)
- [Release and rollback](docs/releasing.md)
- [Contributions](CONTRIBUTING.md), [security reports](SECURITY.md), and [changelog](CHANGELOG.md)

README badges are GitHub-only documentation; they are not embedded in the deployed website.

## Privacy and licensing

No analytics, tracking pixels or external runtime assets. Theme preference is stored locally. The website is governed by the existing proprietary license; the Oreo Flavors project has its own MIT license. The project cover is sourced from its public repository (`assets/social-preview.jpg`) and is used to identify that independent project; see the project page.
