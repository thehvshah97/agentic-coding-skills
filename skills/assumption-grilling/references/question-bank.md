# Assumption Grilling Question Bank

Pull only the questions relevant to the feature and unanswered by the codebase. Adapt them to reference real entities and flows.

## Goal & Scope
- What specific user problem or pain point does this solve, and how is it worked around today?
- What is explicitly **out of scope** (v1 non-goals) so we don't overbuild?
- What does "done" look like in measurable or observable terms?

## Users, Permissions & Multi-Tenancy
- Who can perform this action, and who must be blocked (unauthenticated, wrong role, different org/tenant)?
- Is this single-user, workspace/team-scoped, or global?
- Can admins, support staff, or service accounts act on behalf of another user?

## Data Model & Lifecycle
- What is the source of truth if two systems or fields disagree?
- What happens on create, update, duplicate submit, cancel, soft-delete, and hard-delete?
- Are existing records valid under the new rule? What about legacy/null/malformed rows?
- Does this need history, audit logging, or retention/expiry rules?

## Edge Cases & Failure Modes
- What should happen when inputs are empty, huge, duplicated, out of order, or partially valid?
- What happens if an external dependency times out, rate-limits, returns 5xx, or delivers a webhook twice?
- Should this operation be atomic (all-or-nothing), idempotent, or eventually consistent?
- When something fails halfway through, who gets notified and how does it recover (retry, rollback, manual fix)?

## Compatibility & Contracts
- What existing APIs, CLI flags, schemas, events, or UI bookmarks must keep working unchanged?
- Can old and new clients/workers run side by side during deploy?
- How do we roll back safely if this misbehaves in production?

## Scale, Cost & Latency
- What is the expected steady-state and peak volume (requests, rows, file size, concurrency)?
- What latency or throughput target actually matters ("fast" = 50ms, 500ms, or 5s)?
- Are there rate limits, quotas, or third-party billing implications?

## UX & Operations
- What should the user see during loading, empty state, partial success, and error states?
- Does this need a feature flag, gradual rollout, or kill switch?
- How will we know in production that it's working — or silently failing?
