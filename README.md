# Agentic Coding Skills

[![Validate Skills](https://github.com/thehvshah97/agentic-coding-skills/actions/workflows/validate-skills.yml/badge.svg)](https://github.com/thehvshah97/agentic-coding-skills/actions/workflows/validate-skills.yml)

A portable collection of modular `SKILL.md` workflows for AI coding agents. Built around the standard directory-and-frontmatter skill format so the same skills work cleanly across **Antigravity**, **Claude Code**, **OpenAI Codex**, and **Cursor**.

## Skill Catalog

| Skill | Purpose | Extras |
| --- | --- | --- |
| [`code-review`](./skills/code-review/SKILL.md) | High-signal code reviews and PR audits focused on correctness, regressions, security, and tests. | [`references/checklist.md`](./skills/code-review/references/checklist.md) |
| [`systematic-debugging`](./skills/systematic-debugging/SKILL.md) | Reproduce–isolate–hypothesize–fix–verify debugging loop before editing code. | — |
| [`test-driven-development`](./skills/test-driven-development/SKILL.md) | Red–Green–Refactor workflow for feature work and regression tests. | — |
| [`assumption-grilling`](./skills/assumption-grilling/SKILL.md) | Interviews the user before planning or coding to surface hidden assumptions, edge cases, and non-goals. | [`references/question-bank.md`](./skills/assumption-grilling/references/question-bank.md) |
| [`scope-slicing`](./skills/scope-slicing/SKILL.md) | Breaks large features into small, shippable vertical slices with MVP cut lines and dependencies. | — |
| [`architecture-planning`](./skills/architecture-planning/SKILL.md) | Minimal technical designs, implementation plans, tradeoffs, and ADRs. | [`references/adr-template.md`](./skills/architecture-planning/references/adr-template.md) |
| [`safe-refactoring`](./skills/safe-refactoring/SKILL.md) | Behavior-preserving structural cleanups in small, test-verified steps. | — |
| [`security-audit`](./skills/security-audit/SKILL.md) | Threat mapping, vulnerability audits, secrets hygiene, and dependency checks. | [`references/checklist.md`](./skills/security-audit/references/checklist.md) |
| [`performance-profiling`](./skills/performance-profiling/SKILL.md) | Measure-first optimization loop: baseline, profile, single change, and re-measure. | — |
| [`verification-before-done`](./skills/verification-before-done/SKILL.md) | Strict pre-handoff gate requiring fresh test, build, and runtime evidence before claiming completion. | — |
| [`git-workflow`](./skills/git-workflow/SKILL.md) | Clean staging, atomic commits, safe conflict resolution, and PR descriptions. | — |
| [`pr-authoring`](./skills/pr-authoring/SKILL.md) | Scope auditing, self-review, sizing, and high-signal PR titles and descriptions. | [`pr-template.md`](./skills/pr-authoring/references/pr-template.md), [`example-pr.md`](./skills/pr-authoring/references/example-pr.md) |
| [`jobfit`](./skills/jobfit/SKILL.md) | Zero-hallucination job search triage, ID-based resume tailoring, grounded cover letters/cold emails, and gap reporting (standalone or with the `jobfit` CLI). | [`references/experience-schema.md`](./skills/jobfit/references/experience-schema.md) |
| [`uml-class-studio`](./skills/uml-class-studio/SKILL.md) | Creates UML class diagrams for the current codebase (as-is) or proposed architectures/code changes (before/after or diff diagrams), with Mermaid, JSON/legacy CSV export, and optional Java/TS skeletons. | [`references/diagram-schema.md`](./skills/uml-class-studio/references/diagram-schema.md) |

## Quick Start

See [INSTALL.md](./INSTALL.md) for per-tool setup instructions (project-local and global).

To copy all skills into a project using the `.agents/skills/` convention:

```bash
mkdir -p /path/to/your-project/.agents/skills
cp -R skills/* /path/to/your-project/.agents/skills/
```

## Authoring New Skills

1. Copy the starter template:
   ```bash
   cp -R templates/skill-template skills/my-new-skill
   ```
2. Edit `skills/my-new-skill/SKILL.md`:
   - Set `name` to match the folder name (lowercase kebab-case).
   - Write a crisp third-person `description` explaining **what** the skill does and **when** an agent should activate it.
   - Keep `SKILL.md` focused and concise; put bulky checklists, schemas, or templates in `references/` and link to them with relative paths (e.g. `[checklist.md](./references/checklist.md)`).
   - Add reusable helper commands in `scripts/` if needed.
3. Validate the repository:
   ```bash
   python3 scripts/validate_skills.py
   ```

## Repository Structure

```text
agentic-coding-skills/
├── README.md
├── INSTALL.md
├── LICENSE
├── scripts/
│   └── validate_skills.py     # Zero-dependency skill validator
├── templates/
│   └── skill-template/
│       └── SKILL.md           # Starter template for new skills
└── skills/
    └── <skill-name>/
        ├── SKILL.md           # Required instructions + YAML frontmatter
        └── references/        # Optional detailed checklists/templates
```

## Validation

Run the validator (Python 3 standard library only, no extra installs):

```bash
python3 scripts/validate_skills.py
```

It checks:
- Every directory under `skills/` contains a `SKILL.md` file.
- YAML frontmatter defines non-empty `name` and `description` fields.
- `name` uses lowercase kebab-case, matches its folder name, and is unique.
- Local relative Markdown links inside `SKILL.md` resolve to real files.

## License

[MIT](./LICENSE)
