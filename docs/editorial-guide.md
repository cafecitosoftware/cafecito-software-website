# Cafecito Software editorial guide

## Editorial focus

Publish practical articles under one of these categories: Software Engineering, Data Engineering, Artificial Intelligence, Open Source, Oreo Flavors, Announcements. Reuse consistent, descriptive tags. Categories and tags appear publicly only when a published article uses them.

## Authoring

1. Run `hugo new content blog/my-article.md` from the repository root. Keep `draft: true` until the owner approves publication. Draft source files in this public repository are visible on GitHub; do not put private material in them.
2. Provide a unique title, SEO description, category and useful tags. Use `toc: true` for an article with multiple substantial sections.
3. Provide a descriptive cover image and alt text; use the studio sharing card or relevant licensed project artwork. Preserve image credits.
4. Write useful, accurate Markdown; use fenced language-labelled code examples. Test examples against the pinned tools or documented source data, link to primary sources, identify uncertainty, and never invent a personal experience or performance result.
5. Preview with `hugo server --buildDrafts --buildFuture`. Check code formatting, links, heading order, images, mobile readability, and related article navigation.
6. After the owner reviews the draft, set `draft: false` and set both `date` and `publishDate` to the intended publication timestamp (for example, `2027-01-06T09:00:00-05:00` for 9 AM Eastern in January). Open a pull request. The standard production build excludes drafts and future-dated content.
7. Wait for required CI and squash merge. For scheduled articles, the existing deployment workflow rebuilds every Wednesday at approximately 9:07 AM Eastern; check GitHub Pages after it runs. Pushes to main and manual deployments from main also publish eligible content, never future-dated content. GitHub may delay scheduled runs; use the manual deployment if needed. Share only a published URL. No automatic social promotion is configured.

The four approved January 2027 articles are scheduled for January 6, 13, 20 and 27. After January, use the same weekly publishing opportunity when an approved article is ready; publish announcements when useful. Use only owner-approved public profile links; avoid analytics, tracking scripts, newsletter infrastructure or comments until explicitly approved.
