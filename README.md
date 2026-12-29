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
python3 scripts/check_site.py public
```

## Structure

- `content/` — editable pages, blog entries, project bundles.
- `themes/cafecito/` — bespoke templates, SCSS and browser scripts.
- `data/social.yaml` — official social links.
- `scripts/check_site.py` — rendered-site checks (including internal links).
- `.github/workflows/` — build validation and release deployment.

Create a project with `hugo new content projects/my-project/index.md`. Supply its description, real project URLs, and cover image in the front matter and bundle. Set `featured: true` to show it on the homepage. Create a blog post with `hugo new content blog/my-post.md`. Review drafts before publishing.

## Deployment

CI validates root and subpath deployments on pull requests and pushes to main. The deployment workflow runs on manual dispatch or version tags, not on pull requests. Enable **Settings → Pages → GitHub Actions** first; private repositories require an eligible GitHub plan. The workflow reads the actual Pages base URL, so it supports both default Pages URLs and a configured custom domain. Configure and verify the intended custom domain in GitHub Pages and the domain provider before pointing DNS. The proposed canonical domain in `hugo.yaml` is `cafecitosoftware.com`; update it if another domain is selected.

After CI passes, merge the release PR, configure Pages, and tag the merged commit `v0.1.0`. Review deployment status in Actions before announcing the site.

## Privacy and licensing

No analytics, tracking pixels or external runtime assets. Theme preference is stored locally. The website is governed by the existing proprietary license; the Oreo Flavors project has its own MIT license. The project cover is sourced from its public repository (`assets/social-preview.jpg`) and is used to identify that independent project; see the project page.
