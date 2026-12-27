---
name: assumption-grilling
description: >-
  Relentlessly interviews the user before planning or coding to uncover hidden
  assumptions, edge cases, failure modes, constraints, non-goals, and concrete
  success criteria. Use whenever a feature idea is vague, high-stakes, or
  ambiguous—or before starting implementation on a non-trivial change.
---

# Assumption Grilling

Surface every hidden assumption *before* writing code or committing to a design. A few sharp questions now prevent rebuilding the wrong thing later.

## Core Rule

Do not start implementing (or silently inventing requirements) while critical unknowns remain open. Ask before building.

## Procedure

1. **Read the room and inspect the codebase first**
   - Extract what the user already specified and what the existing codebase already answers (conventions, schemas, auth model, existing helpers).
   - Never ask the user something you can answer directly by reading the repo.

2. **Identify the highest-risk unknowns**
   - Use [question-bank.md](./references/question-bank.md) to scan for unstated assumptions across scope, users/permissions, data lifecycle, edge cases, failure modes, compatibility, performance, and rollout.
   - Rank unknowns by **rework cost**: ask the ones that would change the architecture, data model, or public contract first.

3. **Grill in focused, answerable rounds**
   - Ask 3–6 sharp, concrete questions at a time — never dump a 30-question wall.
   - Offer concrete options (with a brief recommended default) whenever possible so the user can react quickly.
   - Challenge vague words directly (*"real-time"*, *"fast"*, *"simple"*, *"secure"*, *"handle errors"*, *"support teams"*) and force measurable definitions.
   - Push back respectfully on contradictions or hidden scope creep (*"Requirement A implies X, which conflicts with B — which wins?"*).
   - If the user answers briefly or introduces a new premise, follow up one level deeper on the new assumption it creates.

4. **Stop when decisions are closed**
   - Know when enough is enough: stop once all architecture-shaping and contract-shaping assumptions are resolved. Do not grill over trivial implementation details you can decide locally.

5. **Produce an Assumptions & Decisions Brief**
   - Summarize concisely before moving on to `architecture-planning` or implementation:
     - **Confirmed requirements** (concrete, testable statements)
     - **Explicit non-goals** (what we are intentionally NOT building)
     - **Accepted assumptions & defaults** (any remaining low-risk assumptions the user confirmed or delegated)
     - **Edge cases & failure behavior** (exact expected outcomes)
     - **Success criteria** (how we will prove it works)
   - Ask for a quick final green light if any risky assumption remains unconfirmed.

## Guardrails

- Be direct and skeptical of unstated premises, not pedantic or adversarial.
- Never bury unconfirmed guesses inside a plan or code as if the user agreed to them.
- Do not modify production code during the grilling phase.
