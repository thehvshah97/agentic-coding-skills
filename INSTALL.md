# Installing Skills Across Coding Agents

Each folder under `skills/` is a self-contained skill package (`SKILL.md` plus optional `references/`). Copy or symlink either the full `skills/` directory or individual skill folders into your tool's skill discovery path.

> **Tip:** Symlinking (`ln -s`) lets you pull updates from this repository once and keep every tool up to date. Replace `/path/to/agentic-coding-skills` below with the path where you cloned this repo.

---

## Antigravity

- **Project-local** (shared with your team via VCS):
  ```bash
  mkdir -p .agents/skills
  cp -R /path/to/agentic-coding-skills/skills/* .agents/skills/
  ```
- **Global** (available in all projects):
  ```bash
  mkdir -p ~/.gemini/config/skills
  ln -s /path/to/agentic-coding-skills/skills/* ~/.gemini/config/skills/
  ```

## Claude Code

- **Project-local**:
  ```bash
  mkdir -p .claude/skills
  cp -R /path/to/agentic-coding-skills/skills/* .claude/skills/
  ```
- **Global**:
  ```bash
  mkdir -p ~/.claude/skills
  ln -s /path/to/agentic-coding-skills/skills/* ~/.claude/skills/
  ```

## OpenAI Codex

- **Project-local** (standard `.agents/skills` discovery path):
  ```bash
  mkdir -p .agents/skills
  cp -R /path/to/agentic-coding-skills/skills/* .agents/skills/
  ```
- **Global**:
  ```bash
  mkdir -p ~/.agents/skills
  ln -s /path/to/agentic-coding-skills/skills/* ~/.agents/skills/
  ```

## Cursor

- **Project-local**:
  ```bash
  mkdir -p .cursor/skills
  cp -R /path/to/agentic-coding-skills/skills/* .cursor/skills/
  ```
- **Global**:
  ```bash
  mkdir -p ~/.cursor/skills
  ln -s /path/to/agentic-coding-skills/skills/* ~/.cursor/skills/
  ```

*(Cursor also supports `.agents/skills/` and `.claude/skills/` in modern versions.)*

---

## Installing a Single Skill

Copy or symlink just the folder you want, keeping any subdirectories (`references/`, `scripts/`, etc.) intact:

```bash
cp -R /path/to/agentic-coding-skills/skills/code-review .agents/skills/code-review
```

## Verifying Installation

After installing, start a new session in your coding agent and ask a prompt matching a skill's description (for example, *"Review my current git diff"* or *"Debug why this test is failing"*), or ask the agent to list available skills.
