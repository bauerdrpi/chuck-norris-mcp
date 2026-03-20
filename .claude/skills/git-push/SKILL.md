---
name: git-push
description: This skill should be used when the user asks to "push", "git push", "push to remote", "push changes", or mentions pushing their commits. Ensures all pre-commit checks pass before pushing.
---

# Git Push

Before pushing, verify that all pre-flight checks pass. Run **four Agent tool** calls simultaneously, all with `subagent_type: "general-purpose"`:

**Agent 1 — Lint check** (`model: "sonnet"`): Run the project's linter on the source directory. Detect platform for the correct runtime path (`uname -s`; MINGW → `.venv/Scripts/python.exe`, Linux/macOS → `.venv/bin/python`). Project root via `git rev-parse --show-toplevel`. Auto-detect the linter from config files (`.flake8`, `pyproject.toml` with `[tool.ruff]` or `[tool.flake8]`, `.eslintrc*`). Auto-detect the source directory from `pyproject.toml` or conventions. If there are failures, read the files and fix the issues. Re-run to confirm. Repeat up to 3 times. Report pass/fail and any files modified.

**Agent 2 — Test check** (`model: "sonnet"`): Run the project's test suite. Same platform detection. Auto-detect test runner and test directory from `pyproject.toml` (`[tool.pytest.ini_options]`), `package.json`, or conventions (`tests/`, `test/`). If there are failures, read the failing test and source files, determine if the bug is in source or test, fix it, and re-run. Repeat up to 3 times. Report pass/fail and any files modified.

**Agent 3 — Dep check** (`model: "haiku"`): Check dependency hygiene. Read the dependency file (`pyproject.toml`, `requirements.txt`, or `package.json`) and `CLAUDE.md` (if it exists). If `CLAUDE.md` defines dependency rules, verify them. Check for common issues (unpinned deps, dev/prod mixing, duplicates). Report pass/fail.

**Agent 4 — SDD review** (`model: "sonnet"`): Review changes since the last push against project specifications. Read spec documents from the project's `docs/` directory (look for `DESIGN.md`, `docs/spec/*.md`, and `.claude/DECISIONS.md`). Run `git diff @{push}..HEAD` (or `git diff origin/main..HEAD` as fallback) to see unpushed changes. For each changed file, verify conformance to the spec hierarchy. If no spec documents are found, skip this check and report "No spec documents found — SDD review skipped." Report conformance per spec layer (pass or violation with details).

## After checks complete

- If **lint, tests, or dep check have failures**: report errors and **do NOT push**. If any agents fixed files, commit the fixes first (use an Agent tool call with `model: "haiku"` to create the commit), then re-evaluate.
- If **SDD review finds violations**: report them to the user as warnings. Ask whether to proceed or fix first.
- If any agents modified files in this repo, commit those changes first using an **Agent tool** call with `model: "haiku"` and `subagent_type: "general-purpose"`, with this prompt:

---

Create a git commit for the pre-push fixes. Follow these steps exactly:

1. Run `git status` (never use -uall flag), `git diff HEAD`, and `git log --oneline -5` in parallel.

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

- Once all checks pass (and any fixes are committed), push using an **Agent tool** call with `model: "haiku"` and `subagent_type: "general-purpose"`, with this prompt:

---

Push the current branch to the remote. Follow these steps exactly:

1. Run `git status` to confirm clean working tree and check how many commits ahead of remote.
2. Run `git log --oneline @{push}..HEAD` (or `git log --oneline origin/<branch>..HEAD`) to show what will be pushed.
3. Run `git push` (never force-push to main/master).
4. Run `git status` after to verify success.
5. Return: branch name, number of commits pushed, and the commit range.

Do NOT force-push. Do NOT push to a different branch than the current one.

---

After all agents complete, relay a concise summary to the user: lint, tests, dep check, SDD conformance, and push result (or why it was blocked).
