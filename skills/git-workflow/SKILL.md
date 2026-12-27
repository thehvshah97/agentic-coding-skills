---
name: git-workflow
description: >-
  Maintains clean git hygiene for branching, atomic commits, rebasing, conflict
  resolution, and pull request descriptions. Use when asked to commit changes,
  split a messy diff, write a commit/PR message, clean up branch history, or
  resolve merge/rebase conflicts safely.
---

# Git Workflow & Commit Hygiene

Keep git history clear, atomic, reversible, and free of accidental artifacts.

## Procedure

1. **Inspect working state before acting**
   - Run `git status`, `git diff`, and `git diff --staged`.
   - Check the current branch and recent history (`git branch --show-current`, `git log -n 10 --oneline`) to match the repository's commit message convention (e.g., Conventional Commits).

2. **Check for unsafe or unwanted files**
   - Never stage secrets, `.env` files, credentials, build artifacts, large binaries, editor clutter, or unrelated edits.
   - Verify whether new untracked files belong in the commit or in `.gitignore`.

3. **Create atomic, coherent commits**
   - Group related changes together (e.g., a fix + its regression test). Split unrelated concerns (e.g., refactor vs. feature) into separate commits.
   - Stage intentionally by file path or hunk (`git add <path>` / `git add -p`) rather than blind `git add -A`.
   - Write imperative, specific commit messages:
     - Subject: concise summary (~50–72 chars) stating *what* changed (e.g., `fix(auth): reject expired refresh tokens`).
     - Body (when non-obvious): explain *why*, tradeoffs, and any breaking changes or ticket links.

4. **Handle conflicts & history carefully**
   - When resolving merge/rebase conflicts, read both sides completely and understand the intent — do not blindly accept `ours` or `theirs`.
   - After resolving conflicts, re-run affected tests before completing the merge/rebase.
   - Never force-push (`--force`), rewrite shared branches (`main`/`master`), amend published commits, or run destructive commands (`git reset --hard`, `git clean -fd`) without explicit user confirmation. Prefer `--force-with-lease` if a force push on a personal feature branch is explicitly requested.

5. **Draft pull request descriptions**
   - Include: **Summary** (what and why), **Changes** (key areas touched), **Verification** (exact test/build commands and results), and **Notes / Follow-ups** (migrations, breaking changes, risks, screenshots if UI).

## Guardrails

- Never bypass git hooks (`--no-verify`) unless the user explicitly asks and understands why.
- Always report the exact branch name, commit hash(es), and any remaining unstaged/untracked files after committing.
- If a pre-commit hook fails, fix the underlying issue and create a fresh commit (do not amend an unrelated previous commit).
