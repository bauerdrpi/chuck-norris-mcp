---
name: lint-check
description: This skill should be used when the user asks to "lint", "run flake8", "check lint", "run linting", or when another skill needs to verify code quality before committing. Also triggers on "check code quality".
---

# Lint Check

Use the **Agent tool** with `model: "sonnet"` and `subagent_type: "general-purpose"` to run linting and fix issues. Pass the following as the prompt:

---

Run the linter on the project and fix any issues found.

1. Determine the project root: `git rev-parse --show-toplevel`

2. Detect the linter and source directory:
   - Check for config files at the root: `.flake8`, `setup.cfg` (with `[flake8]`), `pyproject.toml` (with `[tool.flake8]` or `[tool.ruff]`), `.eslintrc*`, `biome.json`
   - For Python projects, prefer ruff if `[tool.ruff]` exists, otherwise flake8
   - Determine the source directory from `pyproject.toml` `[tool.setuptools.packages.find]` or common conventions (`src/`, package name matching project name)
   - If unclear, lint the entire project root (excluding `.venv/`, `node_modules/`, etc.)

3. Detect the platform and runtime path:
   - Run `uname -s`
   - For Python — Windows (MINGW/MSYS): `.venv/Scripts/python.exe`, Linux/macOS: `.venv/bin/python`
   - For Node — use `npx` or `node_modules/.bin/`

4. Run the linter on the source directory.

5. If there are failures:
   a. Read the failing files and fix the issues using the Edit tool. Common Python fixes:
      - **F401** (unused import): remove the unused import
      - **F841** (unused variable): remove or use the variable
      - **E711** (comparison to None): use `is None` / `is not None`
      - **W291/W293** (trailing whitespace): remove trailing spaces
      - **E302/E303** (blank lines): adjust blank line count
   b. After fixing, re-run the linter to confirm everything passes.
   c. Repeat up to 3 times if new issues appear.

6. Report results:
   - If clean (with or without fixes): "Lint passed." and list any files that were modified.
   - If issues remain after 3 fix attempts: report the remaining errors with file paths and line numbers.

---

After the Agent returns, relay the results to the user.
