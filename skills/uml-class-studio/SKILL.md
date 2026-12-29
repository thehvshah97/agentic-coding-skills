---
name: uml-class-studio
description: >-
  Creates UML class diagrams for the current codebase (as-is architecture) or
  for proposed architectures and code changes (before/after or annotated diff
  diagrams) to make designs easier to understand. Outputs inline Mermaid
  classDiagrams, importable UML Class Studio v1 diagram.json files, legacy
  Classes/Relationships CSV, and optional Java/TypeScript skeletons. Use when
  asked to diagram a repo or module, explain a refactor, plan an architecture,
  visualize a PR or code change, or export a diagram for UML Class Studio.
---

# uml-class-studio

Generates clear, grounded **UML class diagrams** in two modes: mapping the **current codebase** or illustrating a **proposed architecture / code change** so reviewers and teammates grasp the structure quickly.

## Output Targets

- **Default:** Inline Mermaid `classDiagram` so the diagram renders immediately in chat, PRs, and Markdown docs.
- **Interactive (when requested or when a `uml-class-studio` project is used):** A versioned `diagram.json` file matching [diagram-schema.md](./references/diagram-schema.md) that opens directly via **File → Import JSON / Legacy CSV** (or legacy CSV if explicitly requested).
- **Code skeletons (optional):** Clean Java or TypeScript skeletons generated from the same model.

## Modes

### Mode A: Diagram the Current Codebase (As-Is)

Use when invoked in a repository to explain how existing code is structured.

1. **Scope the codebase**
   - Respect the user's target folder, module, or feature; otherwise start from the entry points and core domain/service layers.
   - Skip generated code, vendor/build folders (`node_modules`, `dist`, `target`, `.venv`), and trivial leaf helpers unless asked.
   - Keep each diagram focused (~5–15 core types). For larger repos, produce one high-level overview diagram plus optional per-module diagrams.

2. **Extract real types and relationships**
   - Read source files directly before drawing—capture exact names, stereotypes (`class`, `abstract`, `interface`), key attributes, and key public methods.
   - Classify relationships accurately per [diagram-schema.md](./references/diagram-schema.md):
     - **Inheritance** (`extends` / `implements`)
     - **Composition** (strong whole–part ownership, created/owned by parent)
     - **Aggregation** (weak whole–part reference, injected/shared)
     - **Association** (uses or holds a reference)
   - Include multiplicities (`1`, `0..1`, `1..*`, `*`) when evident from field types or collections (`List<T>`, `T[]`, `Set<T>`).

3. **Render and summarize**
   - Emit a clean Mermaid `classDiagram` ordered from base types/interfaces at the top to concrete implementations and owned parts below.
   - Add a brief summary citing the actual file paths behind each core type so readers can jump straight into code.
   - When emitting `diagram.json`, lay out nodes on a non-overlapping grid (~240–320 px horizontal, ~180–220 px vertical spacing).

### Mode B: Explain a Proposed Architecture or Code Change

Use when planning a feature, refactor, ADR, PR review, or design comparison.

1. **Anchor in the existing design**
   - Read the affected files in the current workspace first (if the change touches existing code).
   - Identify only the affected types and their immediate collaborators so the diagram stays readable.

2. **Show the delta clearly**
   - Choose the clearest format for the change size:
     - **Annotated diff diagram** (small/medium changes): single Mermaid `classDiagram` tagging changed types with `<<new>>`, `<<modified>>`, or `<<removed>>` (see [diagram-schema.md](./references/diagram-schema.md)).
     - **Before vs After pair** (structural refactors): two side-by-side/sequential Mermaid `classDiagram` blocks showing the old coupling and the proposed structure.
   - Highlight responsibility shifts (extracted interface, dependency inversion, composition instead of inheritance, new handler chain, etc.).

3. **Explain the trade-offs concisely**
   - Pair the diagram with 3–5 concise bullets explaining:
     - What changed and **why**
     - Which files/modules are added, modified, or removed
     - Any coupling reduced or edge case handled
   - Optionally emit an importable `diagram.json` for the proposed state or starter Java/TypeScript code skeletons if the user is moving into implementation.

## Code Generation Rules (When Requested)

- Build a structured intermediate model—never mutate source strings with fragile `indexOf` or fixed brace offsets.
- Apply relationships deterministically: Inheritance → Composition → Aggregation → Association.
- In Java, map class → interface inheritance to `implements` and flag invalid multiple class inheritance instead of emitting `extends A, B`.
- Deduplicate field names when multiple relationships target the same type (e.g., `customer`, `customer2`).
- Map `*` / `n` target multiplicities to `List<T>` (Java) or `T[]` (TypeScript), emitting Java imports only when needed.

## Verification

- **Grounded in reality:** Every existing class, field, method, and relationship in an as-is or "Before" diagram exists in the workspace files you inspected.
- **No dangling links:** Every relationship endpoint in Mermaid, `diagram.json`, or legacy CSV references a declared class/interface (self-relationships allowed for recursive types).
- **Readable layout:** Diagrams avoid hairballs (>15 nodes without splitting) and label multiplicities/roles only where they add clarity.
- **Valid output:** Mermaid syntax is balanced, `diagram.json` uses `version: 1` with lowercase relationship types, and any generated Java/TypeScript compiles or type-checks cleanly.

## Guardrails

- **No invented classes:** Never fabricate existing codebase types, methods, or edges; clearly separate **existing** code from **proposed** additions.
- **Keep diagrams focused:** Prefer two clean, scoped diagrams over one unreadable wall of boxes.
- **Clean metadata:** When exporting or reworking legacy diagrams/projects, omit stale `@author` comments, course IDs, or personal contact info unless asked to keep them.
