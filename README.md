# Cafecito Software website

The official website of Cafecito Software, an independent software studio. The website showcases [Oreo Flavors](https://github.com/cafecitosoftware/oreo-flavors) only.

## Development

Requirements: Hugo Extended **0.147.9**, Python 3, Node.js/npm (Pagefind search index), and Git. Alternatively open the repository in VS Code with the Dev Containers extension.

```sh
hugo server --bind 0.0.0.0
```

Open http://localhost:1313.

```sh
python3 scripts/fetch_github_stats.py  # optional, public build-time GitHub counts
hugo --minify --panicOnWarning
npx --yes pagefind@1.6.0 --site public
python3 scripts/check_site.py public --prefix /cafecito-software-website/ --search-index
```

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

Keep the Hugo version and validation command consistent across both workflows. Configure the `validate` status check from Hugo CI as a required check in the main branch ruleset if it is not already required.

 In **Settings → Pages → Build and deployment**, select **GitHub Actions**. The default GitHub Pages project URL is configured in `hugo.yaml`; do not configure a custom domain or add a CNAME file until explicitly requested.

Review the workflow results in Actions after merging. A release tag is not required for a deployment.

## Privacy and licensing

No analytics, tracking pixels or external runtime assets. Theme preference is stored locally. The website is governed by the existing proprietary license; the Oreo Flavors project has its own MIT license. The project cover is sourced from its public repository (`assets/social-preview.jpg`) and is used to identify that independent project; see the project page.
