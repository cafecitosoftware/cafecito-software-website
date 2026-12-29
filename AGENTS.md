# Cafecito Software website

- This repository is the official Hugo website for Cafecito Software.
- Use Hugo Extended 0.147.9, the local `cafecito` theme, Markdown content, SCSS, and small dependency-free JavaScript.
- Oreo Flavors is the only published project for v0.1.0. Do not add fictional projects, placeholders, or the Bayonne Community Portal without approval.
- Use page-relative URLs via Hugo helpers; verify both custom-domain and GitHub Pages subpath builds.
- Preserve accessible semantic markup, keyboard navigation, responsive design, and reduced-motion support.
- Do not add analytics, third-party scripts, cookies, tracking pixels, or personal contact information without explicit approval.
- Verify project claims against their source repositories. Keep image credits and license notices.
- Run `hugo --minify --panicOnWarning` and `python3 scripts/check_site.py public` before opening PRs. Update CHANGELOG for meaningful changes.
- Never commit generated `public/` files, credentials, or local environment state.
