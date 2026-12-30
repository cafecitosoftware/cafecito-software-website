# ADR 0001: Hugo and static-first rendering

**Status:** Accepted — existing architecture.

## Context

The studio needs an accessible, inexpensive, maintainable project showcase and technical blog.

## Decision

Use Hugo Extended and a local Cafecito theme with Markdown content, SCSS and small dependency-free scripts. Serve the compiled assets from GitHub Pages at the existing project subpath.

## Consequences

Low hosting and runtime complexity; fast, cacheable pages and a simple contribution workflow. Dynamic server-side features are unavailable by design. Changes must preserve Hugo URL helpers, static SEO metadata, and the proprietary website license.
