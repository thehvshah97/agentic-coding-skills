---
name: architecture-planning
description: >-
  Produces concrete, minimal technical designs, implementation plans, and
  Architecture Decision Records (ADRs) before non-trivial coding work. Use when
  asked to design a feature, plan a multi-file change, evaluate tradeoffs, or
  draft a spec/RFC/ADR.
---

# Architecture Planning

Turn ambiguous or multi-file requests into a crisp, decision-complete plan grounded in the actual codebase before writing implementation code.

## Procedure

1. **Clarify requirements and non-goals**
   - Restate the goal, hard constraints (compatibility, latency, security, deadlines), and explicit non-goals.
   - Identify unknowns that genuinely block design; ask concise targeted questions instead of inventing requirements.

2. **Inspect the existing codebase**
   - Map the relevant modules, entry points, data flows, storage schemas, and existing conventions.
   - Reuse existing patterns and dependencies unless there is a concrete reason they cannot meet the requirement.

3. **Evaluate options & tradeoffs**
   - For non-trivial decisions, compare 2–3 realistic options (including the simplest viable option).
   - Score them on correctness, complexity, operational risk, migration/rollback cost, and future maintainability.
   - Recommend one option clearly and explain why the others were rejected.

4. **Draft the design or ADR**
   - For lasting architectural decisions, use [adr-template.md](./references/adr-template.md).
   - For feature implementation plans, specify:
     - **Architecture & data flow**: Components, interfaces, state transitions, and failure handling.
     - **File-level changes**: Exact files to create, modify, or remove, and the responsibility of each.
     - **Rollout & rollback**: Migrations, feature flags, backward compatibility, and safe reversal.
     - **Risks & mitigations**: Key failure modes and how each is prevented or detected.

5. **Break into verifiable milestones**
   - Order steps so each leaves the codebase building and passing tests.
   - Attach a concrete verification check to every step (test command, smoke test, or manual check).

## Guardrails

- Prefer simple, boring solutions over speculative abstractions.
- Flag any assumptions explicitly rather than hiding them in prose.
- Do not modify production code until the plan is aligned when the task is design-first or high-risk.
