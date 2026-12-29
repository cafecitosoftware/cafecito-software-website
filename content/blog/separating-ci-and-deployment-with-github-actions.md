---
title: "Separating CI and Deployment with GitHub Actions"
description: "Learn how Cafecito Software keeps PR validation separate from GitHub Pages publication using two workflows."
date: 2027-01-20T09:00:00-05:00
publishDate: 2027-01-20T09:00:00-05:00
draft: false
categories: [Software Engineering]
tags: [GitHub Actions, CI/CD, Hugo]
toc: true
cover: images/brand/social-card.jpg
coverAlt: Cafecito Software Moka pot logo and studio wordmark
---

A deployment workflow and a pull-request validation workflow solve different problems. Keeping them separate makes the release process easier to understand and gives each workflow only the permissions it needs.

## Continuous integration

The website's [CI workflow](https://github.com/cafecitosoftware/cafecito-software-website/blob/main/.github/workflows/ci.yml) runs for pull requests targeting the main branch. It installs a pinned Hugo Extended version, builds the website, validates the rendered files, and audits the homepage with Lighthouse.

The main branch requires the `validate` status check. A failing check should be corrected before merging rather than bypassed.

## Deployment

The [deployment workflow](https://github.com/cafecitosoftware/cafecito-software-website/blob/main/.github/workflows/deploy.yml) runs on changes to main, on Wednesday mornings for scheduled articles, and supports manual deployment from main. Hugo excludes articles with a future publication date from normal builds. It builds and validates independently, confirms the configured Pages URL, uploads the generated artifact, and deploys it.

The production deployment job uses Pages and identity-token permissions; the PR validation workflow does not need those permissions.

## Share the validation contract

Both workflows use the same pinned Hugo version and rendered-site validation command:

```sh
hugo --minify --panicOnWarning
python3 scripts/check_site.py public --prefix /cafecito-software-website/
```

This keeps the artifact that gets published subject to the same content checks as changes proposed in pull requests.

## What this buys us

Clear boundaries, repeatable validation, and a protected main branch matter more than adding more automation. The website remains a GitHub Pages project without committing generated HTML or needing a separate release workflow.
