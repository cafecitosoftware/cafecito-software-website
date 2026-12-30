# ADR 0005: Optional build-time GitHub metrics

**Status:** Accepted — existing architecture.

## Context

Project readers benefit from accurate public statistics, but runtime API calls add latency and dependencies.

## Decision

Fetch public Oreo Flavors counts during the build using the read-only GitHub token where available. Omit unavailable values and ignore generated data in Git.

## Consequences

The static site has no runtime dependency or credentials for statistics. Counts reflect a build-time snapshot, not live values. Network or rate-limit failures must not prevent a website deployment or introduce estimated counts.
