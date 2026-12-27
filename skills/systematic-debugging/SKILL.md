---
name: systematic-debugging
description: >-
  Diagnoses bugs, test failures, crashes, and unexpected behavior through a
  disciplined reproduce-isolate-hypothesize-fix-verify loop. Use whenever
  investigating an error, failing build/test, regression, or production issue
  before editing code.
---

# Systematic Debugging

Find and fix the root cause rather than patching symptoms. Do not edit code until you have a supported hypothesis.

## Core Rule

Never apply speculative "try this and see" fixes or silence errors with broad catch blocks, retries, or sleeps. Every change must be justified by observed evidence.

## Procedure

1. **Reproduce & capture evidence**
   - Run the failing command, test, or workflow and record the exact error message, stack trace, exit code, and inputs.
   - Check recent changes (`git status`, `git diff`, `git log -n 10 --oneline`) for context.
   - If the issue is intermittent, identify the triggering condition (state, timing, ordering, environment).

2. **Isolate the failure boundary**
   - Trace execution backward from the symptom to the first point where actual state diverges from expected state.
   - Narrow the scope with binary search, minimal reproduction cases, targeted logs, or `git bisect` for regressions.
   - Confirm assumptions by inspecting actual values (config, env, types, query results, versions), not by guessing.

3. **Form & test a falsifiable hypothesis**
   - State clearly: *"X fails because Y causes Z; if true, checking A will show B."*
   - Test the hypothesis with the smallest possible read-only probe or targeted test.
   - If the probe refutes the hypothesis, discard it and return to step 2 with the new evidence.

4. **Implement the minimal root-cause fix**
   - Fix the underlying cause at the right layer instead of adding workarounds at callers.
   - Keep the diff tightly scoped; do not mix in unrelated refactors.
   - If a fix attempt fails twice, stop and re-evaluate your mental model and evidence instead of stacking patches.

5. **Verify & prevent regression**
   - Add or update a regression test that reproduces the original failure and passes with the fix.
   - Remove any temporary debug logging or instrumentation.
   - Re-run the original failing command plus the relevant test suite or linter.

## Output Summary

Report concisely:
- **Root cause**: What actually broke and where (file + line).
- **Evidence**: How you reproduced and confirmed it.
- **Fix**: What changed and why it addresses the root cause.
- **Verification**: Exact test/command results confirming the fix.
