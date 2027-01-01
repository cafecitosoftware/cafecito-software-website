---
title: Cafecito 2026 Rewind — Building a Year in Code, Coffee and Curiosity
description: Bert Cafecito's DEV New Year Challenge entry combines a reproducible GitHub activity archive, a personal time capsule and an optional Gemini-powered barista.
date: 2027-01-01
draft: false
categories: [Software Engineering]
tags: [DEV Community, Hugo, Python, AI, Open Source]
toc: true
cover: images/brand/social-card.jpg
coverAlt: Cafecito Software Moka pot logo and studio wordmark
---

A year of software development is more than a commit graph. To close out 2026, Bert Cafecito built a personal year-in-review for the [DEV New Year Challenge: Build Your 2026 Archive](https://dev.to/challenges/new-year-2026-12-30). The result is Cafecito 2026 Rewind, a coffee-inspired archive that brings together public development activity, projects, milestones and reflections.

## Turning activity into a story

The archive combines a versioned snapshot of public GitHub activity with curated stories. Its Numbers section explores coding patterns and project activity; Projects brings together the work and milestones behind the numbers; Lessons preserves reflections and goals. The About page explains the sources, methodology and limitations so readers can understand what the statistics represent.

## A static-first architecture

Hugo generates the core archive from Markdown and structured data, Python handles collection and validation, and native Web Components add interactive experiences. GitHub Pages serves the core site without requiring an application server for every page. The architecture keeps the main experience independent of the optional AI feature.

## Meet the 2026 Barista

The coffee shop has an optional archive-only guide powered by Google's Gemini API and a Cloudflare Worker. Instead of presenting a general-purpose chatbot, the Barista selects from reviewed public archive facts, works within defined hours and usage limits, and declines unrelated or personal-information requests.

The project was submitted for the overall challenge and Best Use of Google AI. Submission does not imply an award or judging outcome.

## Explore the entry

- [Read the original DEV challenge submission](https://dev.to/bertcafecito/cafecito-2026-rewind-a-year-in-code-coffee-and-curiosity-19d1).
- [Visit the live Cafecito 2026 Rewind archive](https://bertcafecito.github.io/cafecito-2026-rewind/).
- [Browse the source repository](https://github.com/bertcafecito/cafecito-2026-rewind).

The archive is a personal Bert Cafecito project, separate from Cafecito Software's featured Oreo Flavors project.

## AI disclosure

Bert directed the project and approved the stories. ChatGPT assisted with planning, implementation, testing, documentation, visual design and editorial organization, including the original DEV submission and this article. The Gemini Barista is a separate product feature.
