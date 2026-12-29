# Cafecito Software editorial guide

## Editorial focus

Publish practical articles under one of these categories: Software Engineering, Data Engineering, Artificial Intelligence, Open Source, Oreo Flavors, Announcements. Reuse consistent, descriptive tags. Categories and tags appear publicly only when a published article uses them.

## Authoring

1. Run `hugo new content blog/my-article.md` from the repository root. Keep `draft: true` until the owner approves publication. Draft source files in this public repository are visible on GitHub; do not put private material in them.
2. Provide a unique title, SEO description, category and useful tags. Use `toc: true` for an article with multiple substantial sections.
3. Provide a descriptive cover image and alt text; use the studio sharing card or relevant licensed project artwork. Preserve image credits.
4. Write useful, accurate Markdown; use fenced language-labelled code examples. Test examples against the pinned tools or documented source data, link to primary sources, identify uncertainty, and never invent a personal experience or performance result.
5. Preview with `hugo server --buildDrafts`. Check code formatting, links, heading order, images, mobile readability, and related article navigation.
6. After the owner reviews the draft, set `draft: false` and the intended publication date, then open a pull request. The standard production build excludes all drafts.
7. Wait for required CI, squash merge, and verify GitHub Pages. Share only a published URL. No automatic social promotion is configured.

Start with one quality article every two weeks; publish announcements when useful. Avoid personal profile links and analytics, tracking scripts, newsletter infrastructure or comments until explicitly approved.
