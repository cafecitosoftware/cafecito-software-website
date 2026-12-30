# Content publishing checklist

Read the [editorial guide](editorial-guide.md) for tone, categories, metadata and approval requirements.

## Draft and review

1. Create a blog draft with `hugo new content blog/my-article.md` (the blog archetype sets `draft: true`).
2. Provide a factual title, unique description, relevant category and tags, and a real cover with alt text. Set the optional SEO title and table of contents where useful.
3. Use licensed images and cite factual claims. Verify code samples.
4. Preview with `npm run preview` and validate with `npm run test:preview`.
5. Obtain owner approval before setting `draft: false`.

For approved project additions, use `hugo new content projects/my-project/index.md`. Fill in a description, actual project URLs, cover and alt text, and `projectTags`. Do not add a project without explicit approval; Oreo Flavors is currently the only published project.

## Schedule

Set both `date` and `publishDate` to the intended timestamp, including the Eastern offset. Hugo excludes future-dated and draft articles from production. The existing deployment workflow runs Wednesdays at approximately 9:07 AM Eastern, and also on pushes and manual runs from main.

The four approved January 2027 publication dates are January 6, 13, 20 and 27. Do not modify them without owner approval.

## Publish and verify

Open a PR, wait for the production and preview checks, merge when approved and verify the Pages workflow. For scheduled content, wait for the scheduled run after publication time; use a manual main-branch rebuild if GitHub's scheduler is delayed. Check the article URL, blog archive, RSS feed, sitemap, search results, metadata and mobile layout before sharing. Social sharing is manual.
