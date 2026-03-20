---
name: dep-check
description: This skill should be used when the user asks to "check dependencies", "dep check", "verify imports", "check athena imports", or when another skill needs to verify dependency hygiene before committing. Also triggers on "dependency check".
---

# Dependency Check

Use the **Agent tool** with `model: "haiku"` and `subagent_type: "general-purpose"` to run the check. Pass the following
as the prompt:

---

Check dependency hygiene for this Python project. Be concise.

1. Determine the project root: `git rev-parse --show-toplevel`

2. Find the dependency file — check for `pyproject.toml`, `requirements.txt`, or `setup.cfg` at the project root.

3. Read the dependency file and the project's `CLAUDE.md` (if it exists at `<root>/.claude/CLAUDE.md` or `<root>/CLAUDE.md`).

4. If `CLAUDE.md` defines **dependency rules** (e.g., "use X instead of Y", "do not depend on Z", "use lightweight client"), verify those rules are satisfied in the dependency file. Report any violations.

5. Check for common dependency hygiene issues:
   - Unpinned dependencies that should be pinned (in applications, not libraries)
   - Dev dependencies mixed into production dependencies
   - Duplicate or conflicting dependency entries

6. Report results:
   - If all checks pass: "Dep check passed."
   - If any violations found: list each with a clear explanation and suggested fix.

---

After the Agent returns, relay the results to the user.
