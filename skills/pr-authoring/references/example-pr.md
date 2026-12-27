# Example PR Description

**Title:** `fix(webhooks): deduplicate concurrent Stripe event deliveries`

```markdown
## Summary

Fixes duplicate webhook processing when Stripe retries the same event within
a second across multiple worker replicas. Closes #218.

## Key Changes

- Added a unique constraint on `webhook_events.provider_event_id` via an
  additive migration.
- Returned `200 OK` on duplicate inserts instead of raising an unhandled `500`.

## Why This Approach

Enforced deduplication at the database constraint level rather than using an
in-memory or Redis lock so concurrent replicas stay consistent without adding
extra infrastructure or lock-expiry edge cases.

## How to Review

1. Start with the migration to confirm it is non-blocking.
2. Check the insert/conflict handler in `webhooks/handler.py`.
3. Verify the concurrent retry test in `tests/test_webhooks.py`.

## Verification

- [x] `pytest tests/test_webhooks.py` — 14 passed (includes concurrent retry regression test).
- [x] `ruff check webhooks/` — clean.
- Not verified against live Stripe webhook retries (will smoke test in staging).

## Rollout, Risks & Follow-ups

- **Risk / Blast radius**: Low — additive index built concurrently; no existing rows conflict.
- **Migration / Rollback**: Safe to roll back app code without dropping the unique index.
- **Out of scope / Follow-ups**: Adding a dead-letter dashboard for failed events (#224).
```

## What to Leave Out

- Line-by-line narration of the diff (reviewers can read the diff directly).
- Empty template sections filled with `N/A` — delete sections that do not apply.
- Vague claims like `"Tested locally"` without the actual command or outcome.
