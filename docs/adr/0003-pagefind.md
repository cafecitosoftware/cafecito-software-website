# ADR 0003: Local Pagefind search

**Status:** Accepted — existing architecture.

## Context

Readers need to find technical articles and projects without an external search service.

## Decision

Generate a Pagefind index from published blog and project details after the production Hugo build. Serve the index from the website itself. Keep previews unindexed and separate.

## Consequences

Search works client-side without a third-party query service or analytics. The development server needs a production build to test search. Verify the index count, result URLs, project subpath and no-results state.
