---
name: test-driven-development
description: >-
  Guides feature implementation and bug fixes using a disciplined
  Red-Green-Refactor test-driven development cycle. Use when implementing new
  logic, fixing bugs with regression tests, or writing/strengthening automated
  unit and integration tests.
---

# Test-Driven Development (TDD)

Write a failing test for the desired behavior first, make it pass with the smallest sound change, then refactor while green.

## When to Use Full TDD vs. Pragmatic Adaptation

- **Full Red-Green-Refactor**: Pure logic, bug fixes, parsers, validators, state machines, API handlers, and business rules.
- **Pragmatic adaptation**: Exploratory prototypes, pure UI layout tweaks, or thin config wiring where characterization or smoke tests fit better. Note briefly if you adapt.

## Procedure

1. **Confirm the test runner and conventions**
   - Locate existing tests near the target code and check how tests are run and structured (fixtures, factories, mocking style, naming).
   - Pick the lowest test layer that faithfully exercises the behavior (unit > integration > e2e).

2. **RED — Write one focused failing test**
   - Describe one observable behavior per test, including its expected outcome.
   - Avoid testing private implementation details, mocking the unit under test, or asserting trivial constants.
   - Run the single test and **verify it fails for the expected reason** (assertion mismatch or missing symbol — not a syntax error or broken fixture).

3. **GREEN — Make it pass with minimal code**
   - Write only the production code needed to satisfy the failing test cleanly.
   - Do not add speculative flags, unused helpers, or untested branches.
   - Re-run the test and verify it passes.

4. **REFACTOR — Clean up while staying green**
   - Remove duplication, clarify naming, and simplify control flow introduced in step 3.
   - Keep changes scoped to the code you touched.
   - Re-run the targeted test suite to verify nothing regressed.

5. **Expand coverage deliberately**
   - Repeat steps 2–4 for key edge cases: empty/null inputs, boundary values, error paths, and concurrency/ordering constraints where relevant.

6. **Final verification**
   - Run the relevant test suite (and typecheck/lint if configured in the repo).
   - Confirm no tests were skipped, disabled, or weakened to force a pass.

## Guardrails

- For bug fixes, always demonstrate the regression test failing before the fix (or explain why reproduction wasn't possible).
- Keep tests deterministic: control clocks, randomness, filesystem temp dirs, and external I/O.
- Prefer real local fakes/in-memory implementations over brittle over-mocking.
