# PR Description Template

Adapt sections as needed; delete empty sections rather than leaving placeholders.

## Summary

What changed and **why**? Link the motivating issue, RFC, or bug report (`Closes #123`).

## Key Changes

- High-level bullets grouped by behavior or component (avoid listing every file verbatim).
- Call out any **breaking changes**, API/schema updates, or new dependencies.

## Why This Approach

*(Include for non-obvious choices.)* Briefly explain the key tradeoff or alternative you rejected so reviewers don't have to guess.

## How to Review

*(Include for medium/large PRs.)*

1. Start with `<file or area>` for the contract/interface change.
2. Then review `<file or area>` for the core implementation.
3. Verify edge cases in `<test file>`.

## Verification

- [ ] `<exact command run>` — `<pass / summary>`
- [ ] `<manual check, screenshot, or before/after output for UI/CLI changes>`

Call out anything you **could not** verify (e.g., staging-only flow, external webhook).

## Rollout, Risks & Follow-ups

- **Risk / Blast radius**: Low / Medium / High — brief note on what could break.
- **Migration / Feature flag / Rollback**: Steps required to deploy or revert safely.
- **Out of scope / Follow-ups**: Intentionally deferred work (link follow-up issues if any).
