---
name: verification-before-done
description: >-
  Enforces a strict pre-handoff verification gate requiring fresh command
  output and runtime checks before claiming work is complete, fixed, or passing.
  Use before finalizing any code change, bug fix, refactor, migration, or PR.
---

# Verification Before Done

Never say *"done"*, *"fixed"*, *"passes"*, or *"should work"* without fresh, concrete evidence from the current state of the code.

## Core Rule

Evidence before claims. A check run *before* your last edit does not count as proof that the final code works.

## Procedure

1. **Inspect what actually changed**
   - Run `git status` and `git diff --stat` (and inspect modified hunks if needed).
   - Confirm no unintended files, stray debug logs, temp scripts, or unrequested edits are sitting in the working tree.

2. **Match claims to concrete checks**
   - Identify every claim you intend to make (*"tests pass"*, *"build succeeds"*, *"bug is fixed"*, *"no lint errors"*, *"API returns 200"*) and map each to the command that proves it:
     - **Unit / integration tests**: targeted tests for changed areas + broader relevant suite.
     - **Static checks**: type checker, linter, formatter check (as configured in the repo).
     - **Build / compile**: production build or packaging step if applicable.
     - **Runtime / behavior check**: reproduce the original bug scenario, hit the modified CLI/endpoint, or inspect the rendered output when practical.

3. **Run fresh checks after the final edit**
   - Execute each required command now — do not reuse stale output from earlier turns.
   - Read the **actual exit code and output summary** (check pass/fail/skipped counts, warnings, and errors).
   - Watch for silent traps: `0 tests collected`, skipped regression tests, mocked-out assertions, or commands that ran against the wrong directory/package.

4. **Handle failures and gaps honestly**
   - If any check fails, fix the issue and re-run verification — do not rationalize away failures as "probably unrelated" without checking whether they pre-existed.
   - If a check **cannot** be run (missing credentials, external service, slow CI-only suite, sandbox block), state explicitly what was **not** verified and why.

5. **Report clearly**
   - List each command executed and its exact result (e.g., `pytest tests/test_auth.py` → `18 passed, 0 failed`).
   - Separate **Verified**, **Not verified**, and any **Pre-existing issues** discovered.
   - Keep the summary concise and factual — avoid speculative confidence.

## Guardrails

- Never weaken, skip, or delete failing tests just to get a green run.
- Do not fabricate output or extrapolate *"lint passed so types probably pass too"*.
- Do not skip verification for "tiny one-line edits" — those routinely break builds, imports, or edge cases.
