# Cafecito Software website

- This repository is the official Hugo website for Cafecito Software.
- Use Hugo Extended 0.147.9, the local `cafecito` theme, Markdown content, SCSS, and small dependency-free JavaScript.
- Oreo Flavors is the only published project. Do not add fictional projects, placeholders, or the Bayonne Community Portal without approval.
- Use page-relative URLs via Hugo helpers; verify the default GitHub Pages project subpath. Do not configure a custom domain or add a CNAME file until explicitly requested.
- Preserve accessible semantic markup, keyboard navigation, responsive design, and reduced-motion support.
- Do not add analytics, third-party scripts, cookies, tracking pixels, or personal contact information or personal/professional profile links without explicit approval.
- Keep unique search titles and descriptions, canonical project URLs, discoverable RSS, accurate schema metadata, and sitemap coverage. No fabricated reviews, keyword stuffing, or search-console verification without approval.
- Follow `docs/editorial-guide.md`; new articles start as drafts, and only publish with the owner's approval. Keep publishing and draft preview validation separate. Index only published blog and project pages with Pagefind; never index draft previews. Github counts are optional build-time public data; never commit generated statistics.
- Verify project claims against their source repositories. Keep image credits and license notices.
- Run `hugo --minify --panicOnWarning`, `npx --yes pagefind@1.6.0 --site public` and `python3 scripts/check_site.py public --prefix /cafecito-software-website/ --search-index` before opening PRs. Update CHANGELOG for meaningful changes.
- Keep CI (`ci.yml`) and Pages deployment (`deploy.yml`) separate. CI runs on PRs targeting main; deployment runs only from main and independently builds and validates before uploading. Keep Hugo versions and validation commands identical in both workflows.
- Never commit generated `public/` files, credentials, or local environment state.
