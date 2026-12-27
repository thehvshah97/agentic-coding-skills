---
name: code-review
description: >-
  Performs structured, high-signal code reviews and pull request audits focused
  on correctness, edge cases, regressions, security, maintainability, and test
  coverage. Use when asked to review a diff, PR, commit, branch, or changed files.
---

# Code Review

Provide actionable, evidence-backed code review findings prioritized by impact. Avoid style nitpicks that belong in linters or formatters.

## Procedure

1. **Scope the change**
   - Identify the diff or target files (e.g., `git diff`, `git diff main...HEAD`, or the user-specified files).
   - Summarize the stated intent and check whether the diff stays minimal and focused on that intent.

2. **Read surrounding context**
   - Do not review hunks in isolation. Read modified functions, their callers, shared types/contracts, and related tests.
   - Trace inputs from entry points through error handling and return values.

3. **Audit against the checklist**
   - Work through [checklist.md](./references/checklist.md) to inspect correctness, data/state safety, security, performance, API compatibility, and tests.
   - For every suspected issue, verify it against the actual code before reporting it. Do not speculate without evidence.

4. **Check verification**
   - Confirm whether tests cover the happy path, boundary conditions, and failure paths.
   - When permitted, run existing targeted tests or checks to distinguish real breakage from theoretical concerns.

5. **Write the review**
   - Lead with a brief verdict (`Approve`, `Approve with minor suggestions`, or `Request changes`) and a 1–2 sentence summary.
   - Group findings by severity:
     - **Critical / Must fix**: Bugs, data loss, security flaws, broken contracts, or missing critical error handling.
     - **Important / Should fix**: Subtle edge cases, maintainability hazards, missing tests for changed behavior, or avoidable performance regressions.
     - **Suggestion / Nit**: Optional simplifications or clarity improvements.
   - For each finding, include: file path and line range, what breaks or degrades, why it matters, and a concrete fix.
   - Note what you verified (e.g., tests run) and what could not be verified.

## Quality Bar

- Never invent issues to fill a section; if there are no findings in a category, omit it.
- Prefer one precise, verified bug report over five vague concerns.
- Respect existing repository conventions instead of imposing personal style preferences.
