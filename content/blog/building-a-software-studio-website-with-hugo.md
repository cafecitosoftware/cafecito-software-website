---
title: "Building a Software Studio Website with Hugo"
description: "See how Cafecito Software uses Hugo, Markdown, a local theme, and GitHub Pages to maintain a lightweight project website."
date: 2026-12-29
draft: true
categories: [Software Engineering]
tags: [Hugo, GitHub Pages, Static Sites]
toc: true
cover: images/brand/social-card.jpg
coverAlt: Cafecito Software Moka pot logo and studio wordmark
---

A small software studio website does not need a database, application server, or complex publishing service. Cafecito Software uses Hugo to turn Markdown content and reusable templates into static HTML.

## Separate content from presentation

The website keeps project pages and blog posts in `content/`. The theme owns templates, SCSS, and small browser scripts. Static images live in `static/images/`. That separation makes writing an article different from redesigning the site, and keeps the project easy to review.

## Build and preview

The repository specifies Hugo Extended 0.147.9 and Python 3 for validation. From the repository root:

```sh
hugo server --buildDrafts
```

This starts a local preview including drafts. A production build omits drafts:

```sh
hugo --minify --panicOnWarning
python3 scripts/check_site.py public --prefix /cafecito-software-website/
```

The validator checks the site's internal links, metadata, sitemap, RSS, and structured data.

## Mind the deployment subpath

GitHub Pages publishes this site under a repository subpath. Hard-coding root-relative asset URLs can break navigation in that environment. Hugo URL helpers and the configured base URL make internal paths portable.

## Keep the foundation small

A custom theme, semantic HTML, a light/dark preference and static publishing are sufficient for the current website. Visit the [repository](https://github.com/cafecitosoftware/cafecito-software-website) or explore the [Oreo Flavors project]({{< relref "/projects/oreo-flavors" >}}) to see the approach in practice.
