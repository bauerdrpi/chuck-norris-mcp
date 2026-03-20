---
name: test-check
description: This skill should be used when the user asks to "run tests", "run unit tests", "run pytest", "check tests", or when another skill needs to verify tests pass before committing. Also triggers on "test suite" or "test check".
---

# Test Check

Use the **Agent tool** with `model: "sonnet"` and `subagent_type: "general-purpose"` to run tests and fix any failures. Pass the following as the prompt:

---

Run the project's test suite and fix any failures.

1. Determine the project root: `git rev-parse --show-toplevel`

2. Detect the test runner and test directory:
   - Check `pyproject.toml` for `[tool.pytest.ini_options]` (Python/pytest)
   - Check for `tests/`, `test/`, or `__tests__/` directories
   - Check `package.json` for `scripts.test` (Node)
   - If a `.claude/CLAUDE.md` or `CLAUDE.md` exists, check for test-running instructions

3. Detect the platform runtime path:
   - Run `uname -s`
   - For Python — Windows (MINGW/MSYS): `.venv/Scripts/python.exe`, Linux/macOS: `.venv/bin/python`
   - For Node — use `npx` or `npm test`

4. Run the test suite:
   - Python: `<python> -m pytest <test_dir> -v`
   - Node: `npm test` or the configured test command

5. If there are failures:
   a. Read the failing test file and the source file it tests to understand the failure.
   b. Determine whether the bug is in the **source code** or the **test**:
      - If recent changes broke an existing test, fix the **source code** to match expected behavior.
      - If a test has stale assertions that don't match intentional source changes, fix the **test**.
      - If a test has missing stubs/mocks for new imports, add them.
   c. Apply fixes using the Edit tool.
   d. Re-run the failing tests to confirm.
   e. Once individual fixes pass, run the full suite again to check for regressions.
   f. Repeat up to 3 times if new failures appear.

6. Report results:
   - If all pass (with or without fixes): "Tests passed (X passed)." and list any files that were modified.
   - If failures remain after 3 fix attempts: report the failing test names, error messages, and file:line locations.

---

After the Agent returns, relay the results to the user.
