# ADR 0002: Separate CI and deployment

**Status:** Accepted — existing architecture, consolidated in v0.6.0.

## Context

Pull requests need comprehensive validation without publish permissions. The deployed artifact should be built from trusted main-branch source rather than an untrusted PR artifact.

## Decision

Keep read-only Hugo CI and main-only Pages deployment as separate workflows. Pin the build toolchain and share a production build script. Validate deployment independently before uploading. Require the existing CI validation check before merge.

## Consequences

Deployment cannot publish PR output. Build steps run twice, but sharing commands reduces drift. Browser quality gates and external-link reports belong in CI, not the scheduled production publishing process.
