# Code Review Checklist

Use this reference during step 3 of `code-review`. Skip sections that do not apply to the change.

## Correctness & Edge Cases
- Off-by-one errors, inverted conditions, wrong operator precedence, or stale variable reuse.
- Null/undefined/None, empty collections, zero/negative numbers, Unicode, and timezone boundaries.
- Partial failure handling: are transactions rolled back, locks released, and temporary files cleaned up?
- Async & concurrency: missing `await`, race conditions, non-atomic read-modify-write, unbounded parallelism, or swallowed rejections.
- Idempotency for retries, webhooks, background jobs, and migrations.

## Contracts & Compatibility
- Breaking changes to public functions, CLI flags, config keys, API responses, events, or database schemas.
- Backward-compatible rollout/rollback safety for migrations and wire formats.
- Consistent error types, status codes, and return shapes across callers.

## Security & Privacy
- Untrusted input validated/sanitized before use in SQL, shell commands, file paths, HTML/DOM, or URLs.
- AuthN and AuthZ enforced on every new or modified endpoint/action (including object-level access checks).
- No secrets, tokens, keys, or PII logged, hardcoded, or returned in error messages.
- Safe defaults for CORS, redirects, deserialization, and crypto primitives.

## Performance & Resources
- N+1 queries, missing indexes on new query predicates, or unbounded scans/loads in memory.
- Resource leaks: unclosed files, sockets, streams, subscriptions, timers, or event listeners.
- Expensive work added inside hot loops or render paths without memoization or batching.

## Maintainability & Scope
- Dead code, debug statements, commented-out blocks, or unrelated refactors mixed into the diff.
- Duplicated non-trivial logic that diverges from an existing repository helper.
- Over-abstraction or speculative configuration for a single call site.
- Misleading names, stale comments, or outdated docstrings/docs after behavior changes.

## Tests & Verification
- New behavior and fixed bugs have focused, deterministic tests (no flaky sleeps or live network calls).
- Tests assert observable behavior and edge cases, not brittle internal details.
- Regression test fails before the fix and passes after it (when practical to verify).
