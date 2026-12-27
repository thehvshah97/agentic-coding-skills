---
name: safe-refactoring
description: >-
  Improves code structure, readability, and maintainability without changing
  observable behavior, using small verified steps protected by tests. Use when
  asked to refactor, simplify, decompose, deduplicate, rename, or clean up
  existing code.
---

# Safe Refactoring

Restructure code in small, behavior-preserving increments with a green test baseline at every step.

## Core Rule

Never mix behavior changes (features or bug fixes) with structural refactoring in the same commit or step. If you spot a bug while refactoring, note it and fix it separately.

## Procedure

1. **Confirm scope & lock in behavior**
   - Define the specific code smell or goal (e.g., long function, duplication, tangled responsibilities, unclear naming) and the boundaries of the refactor.
   - Run existing tests, type checks, and linters to establish a green baseline.
   - If the target code lacks adequate test coverage, write **characterization tests** capturing current behavior first.

2. **Plan small, reversible moves**
   - Break the refactor into named mechanical steps (e.g., extract helper, inline trivial wrapper, move module, rename symbol, replace conditional with lookup/polymorphism).
   - Keep public APIs, exports, error messages, and side-effect ordering unchanged unless explicitly asked to migrate them.

3. **Execute one step at a time**
   - Make a single cohesive structural change.
   - Check all callers and references (including dynamic/string references, configs, tests, and docs).
   - Re-run targeted tests and type checks after each step.
   - If a step unexpectedly breaks behavior, revert that step and inspect why instead of stacking fixes.

4. **Check for over-engineering**
   - After editing, inspect the diff: did the change actually reduce complexity and cognitive load?
   - Avoid creating single-use wrappers, premature generalization, or deep indirection chains.
   - Remove dead code, unused imports, and obsolete comments left behind by the refactor.

5. **Final verification**
   - Run the full relevant test suite, build, and linter.
   - Summarize what structural improvements were made, confirm behavior was preserved, and report exact verification results.
   - Call out any pre-existing bugs or follow-up opportunities you intentionally left untouched.
