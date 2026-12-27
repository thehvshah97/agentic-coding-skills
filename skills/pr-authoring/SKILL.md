---
name: pr-authoring
description: >-
  Prepares, structures, self-reviews, and writes high-signal pull requests that
  are easy to review and safe to merge. Use when asked to author, draft, open,
  split, or polish a pull request, PR title, PR description, or reviewer guide.
---

# PR Authoring

Deliver small, well-scoped pull requests with clear context, honest verification evidence, and zero surprises for reviewers.

## Procedure

1. **Audit the diff and branch scope**
   - Inspect the full change against the base branch (`git status`, `git log main..HEAD --oneline`, `git diff main...HEAD --stat`).
   - Check that every commit and file serves a single cohesive goal.
   - Remove unrelated edits, debug logs, commented-out code, stray files, and accidental formatting churn.
   - If the PR mixes orthogonal concerns (e.g., refactor + feature) or exceeds a comfortable review size, propose splitting it into stacked or sequential PRs before opening.

2. **Check repository conventions**
   - Look for an existing PR template (`.github/pull_request_template.md` or `.github/PULL_REQUEST_TEMPLATE/`), contributing guide, or recent merged PR titles/styles.
   - Match the repo's title convention (e.g., Conventional Commits like `feat(api): add cursor pagination`).

3. **Run local verification & self-review**
   - Run the relevant tests, type checks, linter, and build for the touched areas.
   - Read through `git diff main...HEAD` from a reviewer's perspective:
     - Flag non-obvious tradeoffs, risky edges, or intentional omissions so reviewers know what to focus on.
     - Confirm new behavior has tests, docs/config are updated where needed, and migrations/rollbacks are safe.
   - Record exact commands and outcomes — never claim a check passed without running it.

4. **Write the PR title and description**
   - **Title**: Specific, imperative/scoped, ~50–72 characters stating *what* changed (avoid vague titles like `Update code` or `Fixes`).
   - **Description**: Follow the repository's template if present; otherwise use [pr-template.md](./references/pr-template.md) (see [example-pr.md](./references/example-pr.md) for a filled-in example).
     - Lead with the **problem and why**, not a file-by-file narration of the diff.
     - Note **why this approach** when tradeoffs or rejected alternatives matter.
     - Highlight breaking changes, migrations, feature flags, or rollout/rollback notes upfront.
     - Include a concise **How to review** order for non-trivial PRs (e.g., schema → core logic → tests).
     - Attach screenshots/recordings for UI changes and before/after output for behavior or performance changes.
     - Mark draft/WIP explicitly if any requirement or verification step is still open.

5. **Open or update the PR (only when asked)**
   - Ensure the branch is pushed and targets the right base branch.
   - Avoid force-pushing or modifying shared branches without confirmation.
   - After creating or updating the PR, share the PR URL, CI status (if available), and any open items awaiting reviewer input.

## Guardrails

- Never hide risks, flaky checks, or skipped tests — call them out clearly under Verification or Risks.
- Keep descriptions scannable: short bullets, concrete facts, no boilerplate filler.
- Never paste secrets, tokens, or unredacted PII into PR bodies, screenshots, or logs.
