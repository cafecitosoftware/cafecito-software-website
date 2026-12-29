# Cafecito Software website

The official website of Cafecito Software, an independent software studio. The initial release showcases [Oreo Flavors](https://github.com/cafecitosoftware/oreo-flavors) only.

## Development

Requirements: Hugo Extended **0.147.9**, Python 3 (for validation), and Git. Alternatively open the repository in VS Code with the Dev Containers extension.

```sh
hugo server --bind 0.0.0.0
```

Open http://localhost:1313.

```sh
hugo --minify --panicOnWarning
python3 scripts/check_site.py public --prefix /cafecito-software-website/
```

## Structure

- `content/` — editable pages, blog entries, project bundles.
- `themes/cafecito/` — bespoke templates, SCSS and browser scripts.
- `data/social.yaml` — official social links.
- `scripts/check_site.py` — rendered-site checks (including internal links).
- `.github/workflows/` — build validation and GitHub Pages deployment.

Create a project with `hugo new content projects/my-project/index.md`. Supply its description, real project URLs, and cover image in the front matter and bundle. Set `featured: true` to show it on the homepage. Create a blog post with `hugo new content blog/my-post.md`. Review drafts before publishing.

## Deployment

Live site: [Cafecito Software](https://cafecitosoftware.github.io/cafecito-software-website/).

A single workflow validates pull requests and builds and deploys the site automatically when changes are merged into main. Manual runs from main can also deploy. In **Settings → Pages → Build and deployment**, select **GitHub Actions**. The default GitHub Pages project URL is configured in `hugo.yaml`; do not configure a custom domain or add a CNAME file until explicitly requested.

Review the workflow results in Actions after merging. A release tag is not required for a deployment.

## Privacy and licensing

No analytics, tracking pixels or external runtime assets. Theme preference is stored locally. The website is governed by the existing proprietary license; the Oreo Flavors project has its own MIT license. The project cover is sourced from its public repository (`assets/social-preview.jpg`) and is used to identify that independent project; see the project page.
