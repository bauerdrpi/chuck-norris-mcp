---
name: git-commit
description: This skill should be used when the user asks to "commit", "commit changes", "git commit", "stage and commit", "create a commit", or mentions committing their work.
---

# Git Commit

Before committing, run pre-flight checks in parallel. Use **three Agent tool** calls simultaneously, all with `subagent_type: "general-purpose"`:

**Agent 1 — Lint fix** (`model: "sonnet"`): Run the project's linter on the source directory. Detect platform for the correct runtime path (`uname -s`; MINGW → `.venv/Scripts/python.exe`, Linux/macOS → `.venv/bin/python`). Project root via `git rev-parse --show-toplevel`. Auto-detect the linter from config files (`.flake8`, `pyproject.toml` with `[tool.ruff]` or `[tool.flake8]`, `.eslintrc*`). Auto-detect the source directory from `pyproject.toml` or conventions. If there are failures, read the files and fix the issues. Re-run to confirm. Repeat up to 3 times. Report pass/fail and any files modified.

**Agent 2 — Test fix** (`model: "sonnet"`): Run the project's test suite. Same platform detection. Auto-detect test runner and test directory from `pyproject.toml` (`[tool.pytest.ini_options]`), `package.json`, or conventions (`tests/`, `test/`). If there are failures, read the failing test and source files, determine if the bug is in source or test, fix it, and re-run. Repeat up to 3 times. Report pass/fail and any files modified.

**Agent 3 — Dep check** (`model: "haiku"`): Check dependency hygiene. Read the dependency file (`pyproject.toml`, `requirements.txt`, or `package.json`) and `CLAUDE.md` (if it exists). If `CLAUDE.md` defines dependency rules, verify them. Check for common issues (unpinned deps, dev/prod mixing, duplicates). Report pass/fail.

## After checks complete

- If **lint, tests, or dep check have failures**: report errors and **do NOT commit**.
- If **all pass**: proceed to commit using an **Agent tool** call with `model: "haiku"` and `subagent_type: "general-purpose"`, with this prompt:

---

Create a git commit for the current changes. Follow these steps exactly:

1. Run `git status` (never use -uall flag), `git diff HEAD`, and `git log --oneline -5` in parallel to understand what changed and the repo's commit style.

2. Stage the relevant changed files by name (prefer specific files over `git add -A`). Never stage files that look like secrets (.env, credentials, tokens).

3. Write a concise commit message (1-2 sentences) that focuses on the "why" not the "what". Match the existing commit style.
   Use a HEREDOC to pass the message:
   ```
   git commit -m "$(cat <<'EOF'
   message here
   EOF
   )"
   ```

4. Run `git status` after to verify success.

5. Return a short summary: what was committed and the commit hash. If there were no changes to commit, say so.

Do NOT push. Do NOT amend existing commits. Do NOT use --no-verify.

---

After all agents complete, relay a concise summary to the user: lint, tests, dep check, and commit result (or why it was blocked).
