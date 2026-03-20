---
name: gitlab-mr
description: This skill should be used when the user asks to "create a merge request", "create an MR", "open an MR", "push and create MR", "gitlab merge request", "submit MR", or mentions creating a merge request on GitLab.
---

# GitLab Merge Request

Before creating the MR, run pre-flight checks. Use **three Agent tool** calls in parallel, all with `subagent_type: "general-purpose"`:

**Agent 1 — Lint fix** (`model: "sonnet"`): Run the project's linter on the source directory. Detect platform for the correct runtime path (`uname -s`; MINGW → `.venv/Scripts/python.exe`, Linux/macOS → `.venv/bin/python`). Project root via `git rev-parse --show-toplevel`. Auto-detect the linter from config files (`.flake8`, `pyproject.toml` with `[tool.ruff]` or `[tool.flake8]`, `.eslintrc*`). Auto-detect the source directory from `pyproject.toml` or conventions. If there are failures, read the files and fix the issues. Re-run to confirm. Repeat up to 3 times. Report pass/fail and any files modified.

**Agent 2 — Test fix** (`model: "sonnet"`): Run the project's test suite. Same platform detection. Auto-detect test runner and test directory from `pyproject.toml` (`[tool.pytest.ini_options]`), `package.json`, or conventions (`tests/`, `test/`). If there are failures, read the failing test and source files, determine if the bug is in source or test, fix it, and re-run. Repeat up to 3 times. Report pass/fail and any files modified.

**Agent 3 — Dep check** (`model: "haiku"`): Check dependency hygiene. Read the dependency file and `CLAUDE.md` (if it exists). If `CLAUDE.md` defines dependency rules, verify them. Report pass/fail.

## After all checks complete

- If **lint or tests have unfixable failures**: report errors and **do NOT push**. Ask the user to resolve.
- If **all pass**: proceed to create the MR using a fourth **Agent tool** call with `model: "sonnet"` and `subagent_type: "general-purpose"`, with this prompt:

---

Create a GitLab merge request for the current branch.

## Step 1: Find glab CLI

Determine the project root: `PROJECT_ROOT=$(git rev-parse --show-toplevel)`

Check for glab in these locations (in order):
1. `command -v glab`
2. Search sibling directories for `bin/glab.exe` (Windows) or `bin/glab` (Unix)

If glab is not found in any location, stop and ask the user:
"glab CLI not found. Install it from https://gitlab.com/gitlab-org/cli#installation and try again. Or provide the path to your glab binary."

Use the found path as `<glab>` for all subsequent commands.

## Step 2: Verify auth

Run: `<glab> auth status 2>&1`

Check the output for the GitLab hostname matching the git remote:

- If that hostname shows "Logged in" → proceed.
- If that hostname shows 401 or "Invalid token" → ask the user for a PAT:
  "glab auth for <hostname> is expired. Please provide a GitLab Personal Access Token (needs `api` scope)."
  Once the user provides the token, run: `<glab> auth login --hostname <hostname> --token <provided_token>`
  Then re-check auth status to confirm.
- If that hostname is not listed at all → ask the user for a PAT:
  "glab is not configured for <hostname>. Please provide a GitLab Personal Access Token (needs `api` scope)."
  Run: `<glab> auth login --hostname <hostname> --token <provided_token>`

## Step 3: Gather context

Run these in parallel:

- `git status` (never use -uall)
- `git branch --show-current`
- `git log --oneline -10`
- `git diff main...HEAD`

## Step 4: Prepare branch

- If there are uncommitted changes, ask the user whether to commit them first (do NOT auto-commit).
- If the current branch is `main`, create a new branch from HEAD with a descriptive name based on the changes, then switch to it.

## Step 5: Push and create MR

1. Push the branch: `git push -u origin <branch-name>`

2. Create the MR:
   ```bash
   <glab> mr create \
     --title "<MR title>" \
     --description "<MR description>" \
     --target-branch main \
     --remove-source-branch \
     --no-editor
   ```

   MR title: short (under 70 chars), imperative.
   MR description format (use a HEREDOC for the body):
   ```
   ## Summary
   - bullet points of changes

   ## Test plan
   - [ ] testing steps
   ```

3. Return the MR URL to the user. If anything fails, report the error clearly.

---

After all agents complete, relay a concise summary: lint, tests, dep check, and the MR URL (or why it was blocked).
