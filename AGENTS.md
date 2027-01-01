# Cafecito Software website

- This repository is the official Hugo website for Cafecito Software.
- Use Hugo Extended 0.147.9, the local `cafecito` theme, Markdown content, SCSS, and small dependency-free JavaScript.
- Oreo Flavors is the only published project. Do not add fictional projects, placeholders, or the Bayonne Community Portal without approval.
- Use page-relative URLs via Hugo helpers; verify the default GitHub Pages project subpath. Do not configure a custom domain or add a CNAME file until explicitly requested.
- Preserve accessible semantic markup, keyboard navigation, responsive design, and reduced-motion support.
- Do not add analytics, third-party scripts, cookies, tracking pixels, or personal contact information without explicit approval. The owner approved Bert Cafecito GitHub, X, Bluesky and DEV Community links in v0.7.0; other personal/professional links still require approval. Use local icons for social links; open external website links in a new tab with noopener noreferrer and internal links in the same tab.
- Keep unique search titles and descriptions, canonical project URLs, discoverable RSS, accurate schema metadata, and sitemap coverage. No fabricated reviews, keyword stuffing, or search-console verification without approval.
- Follow `docs/editorial-guide.md`; new articles start as drafts, and only publish with the owner's approval. Keep publishing and draft preview validation separate. Index only published blog and project pages with Pagefind; never index draft previews. Github counts are optional build-time public data; never commit generated statistics.
- Verify project claims against their source repositories. Keep image credits and license notices.
- Install locked tooling with `npm ci`. Match `.hugo-version`, `.node-version` and `.python-version`; the Dev Container mirrors these.
- Run `npm run lint`, `npm run build`, `npm run test:preview`, `npm run test:browser` and `bash scripts/check_workflows.sh` before opening PRs. Browser audits require Chrome or Chromium. Report checks that could not be run, never invent passing results.
- Keep the website dependency-free at runtime; npm packages are development tools only. Scope formatting to the configured files; avoid rewriting Hugo templates with generic HTML formatters.
- Read `docs/architecture.md`, `docs/development.md`, `docs/publishing.md` and `docs/releasing.md`. Update CHANGELOG for meaningful changes; do not merge or tag until required checks pass.
- Keep CI (`ci.yml`) and Pages deployment (`deploy.yml`) separate. CI runs on PRs targeting main; deployment runs only from main and independently builds and validates before uploading. Use the shared pinned toolchain and `npm run build` in both workflows. Preserve the Wednesday America/New_York schedule and future/draft exclusions.
- Never commit generated `public/` files, `node_modules/`, `.audit/`, credentials, or local environment state. Keep the license proprietary; README badges must be truthful and remain in repository documentation only.
