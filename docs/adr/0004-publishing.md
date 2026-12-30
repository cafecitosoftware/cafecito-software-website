# ADR 0004: Scheduled Hugo publication

**Status:** Accepted — existing architecture.

## Context

The studio publishes approved articles at a regular cadence without a CMS or external scheduler.

## Decision

Keep new articles as drafts until approved. Use explicit Hugo publication timestamps for approved scheduled articles. Rebuild from main on Wednesdays at approximately 9:07 AM America/New_York; retain push and manual deployments.

## Consequences

A normal build never publishes future articles before their timestamps. GitHub scheduled runs can be delayed, so check deployment and manually rerun from main if required. Draft and future content are validated in a separate temporary build; source files in the public repository are not private.
