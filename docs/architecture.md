# Website architecture

Cafecito Software is a static-first Hugo website hosted at the default GitHub Pages project URL. It showcases Oreo Flavors only. There is no server-side application, database, analytics or third-party runtime JavaScript.

## Build and delivery

```mermaid
flowchart LR
  A[Markdown + config + theme] --> B[Hugo Extended]
  B --> C[Published HTML and assets]
  C --> D[Pagefind local index]
  D --> E[Site validation]
  E --> F[GitHub Pages: main only]
  A --> G[Separate draft and future preview]
  G --> H[Preview validation: never deployed]
  I[Optional public GitHub counts] --> B
```

- `hugo.yaml`: base path, navigation, taxonomies, SEO defaults, version.
- `content/`: all public content, scheduled articles and project page bundles.
- `themes/cafecito/`: local layouts, partials, SCSS and dependency-free JavaScript.
- `static/`: local brand images, project screenshots and favicons.
- `data/`: approved organization and Bert Cafecito profile links, and optional generated GitHub statistics.
- `scripts/`: build, validation, workflow lint and browser audit.
- `.github/workflows/`: separate, read-only PR checks and main-only Pages deployment.

## Decision records

Each accepted record documents a decision and its trade-offs. Revisit the record when changing the underlying approach, rather than silently contradicting it.

- [ADR 0001: Hugo and static-first rendering](adr/0001-static-first.md)
- [ADR 0002: Separate CI and deployment](adr/0002-ci-deploy.md)
- [ADR 0003: Local Pagefind search](adr/0003-pagefind.md)
- [ADR 0004: Scheduled Hugo publication](adr/0004-publishing.md)
- [ADR 0005: Optional build-time GitHub metrics](adr/0005-github-metrics.md)
- [ADR 0006: GitHub Issues for community feedback](adr/0006-feedback.md)

## Constraints

Use Hugo URL helpers; the site is hosted under a project subpath, not a custom domain. Keep metadata, canonical URLs, RSS and the sitemap accurate. Draft and future content must never appear in the production search index or deployment. Public GitHub source can still expose unpublished article files, so do not write private material there.

Preserve keyboard navigation, reduced-motion support, descriptive alternative text, and responsive layouts. No analytics, external runtime assets, or new public projects without explicit approval. Search Console and Bing verification remain deferred. README badges are not part of website rendering.

## Social marks and external links

The GitHub, X, Bluesky and DEV Community icon paths are from [Simple Icons v16.42.0](https://github.com/simple-icons/simple-icons/tree/16.42.0), distributed under CC0; brand names and marks belong to their respective owners. They are rendered inline with accessible text labels and no external runtime requests. Markdown's link render hook identifies external URLs; explicit template links use the same opener-isolation policy. Legacy December article URLs redirect to the original introduction rather than duplicating indexed content.
