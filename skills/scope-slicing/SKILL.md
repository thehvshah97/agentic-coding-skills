---
name: scope-slicing
description: >-
  Breaks large, ambiguous, or multi-week features into small, shippable vertical
  slices with explicit MVP cut lines, dependencies, and per-slice verification.
  Use when asked to break down a feature, define an MVP, sequence PRs, or stop
  a change from ballooning into one massive diff.
---

# Scope Slicing

Turn a big goal into a sequence of thin, end-to-end shippable slices where every slice leaves the repo working, tested, and mergeable.

## Core Rule

Slice **vertically** (a thin path across data/logic/interface/tests that delivers real value), not horizontally (e.g., "all DB models now, all APIs next week, wire it up at the end").

## Procedure

1. **Pin the full target and hard deadline/goal**
   - Restate the end state, core user flow, and any non-negotiable constraints.
   - Flag unknowns that would block slicing (hand off to `assumption-grilling` if critical requirements are still blurry).

2. **Find the walking skeleton (Slice 0 / MVP)**
   - Identify the thinnest end-to-end flow that proves the core path works for the primary happy case.
   - Defer secondary options, bulk modes, polish, edge-case UI, caching, and speculative configurability to later slices.

3. **Order subsequent slices by risk and value**
   - Put the **riskiest assumption or trickiest integration** early so surprises surface while changes are cheap.
   - Group each slice so it:
     - Can ship behind a feature flag (or as inert additive code) if not yet user-facing.
     - Keeps PR size small enough for one focused review.
     - Has **no hidden forward dependencies** on later slices.

4. **Define explicit cut lines**
   - Mark each slice clearly:
     - **Must have (MVP)**: Required to ship the core outcome.
     - **Should have (Fast follow)**: Important completeness right after MVP.
     - **Could have / Defer**: Nice-to-haves explicitly pushed out of scope until proven needed.

5. **Attach a definition of done to every slice**
   - For each slice specify:
     - **Goal / user-visible outcome**
     - **Scope (in vs. out)**
     - **Dependencies** (prerequisite slices or migrations)
     - **Verification check** (exact test or smoke test proving the slice works)
     - **Merge safety** (backward compatibility / flag state)

## Output Format

Present a concise ordered table or numbered list of slices with Goal, In/Out, Dependencies, and Verification — then clearly recommend **which single slice to build first**.

## Guardrails

- Never bundle speculative abstractions into Slice 1 "just in case Slice 4 needs them."
- If a slice cannot be tested independently, re-cut the boundary.
- Treat any slice touching migrations, public APIs, or auth carefully so intermediate merged states stay safe.
