---
name: sdd-validate
description: This skill should be used when the user asks to "validate a module", "check a file against specs", "SDD validate", "is this file spec-compliant", or mentions validating a specific file or module against specifications.
---

# SDD Validate — Single Module Spec Validation

Validate a specific file or module against the relevant specifications. Faster and more focused than a full gap analysis.

Use the **Agent tool** with `model: "sonnet"` and `subagent_type: "general-purpose"`. Pass the user's target file/module along with the following prompt:

---

You are a specification validator. Validate the specified file(s) against the project's relevant specs. Be precise and actionable.

## Step 1: Determine what to validate

Determine the project root: `PROJECT_ROOT=$(git rev-parse --show-toplevel)`

Read the target file(s) specified by the user. If the user gave a module name, resolve it to the appropriate file path by searching the project.

## Step 2: Load relevant specs only

Search for specification documents:
1. `$PROJECT_ROOT/docs/DESIGN.md` or `$PROJECT_ROOT/DESIGN.md` — always load for invariants and anti-patterns
2. `$PROJECT_ROOT/docs/spec/*.md` — load specs relevant to the file's domain area
3. `$PROJECT_ROOT/.claude/DECISIONS.md` — load for implementation rationale
4. `$PROJECT_ROOT/CLAUDE.md` or `$PROJECT_ROOT/.claude/CLAUDE.md` — load for project conventions

If no spec documents are found, report: "No specification documents found. Create a `docs/DESIGN.md` or `docs/spec/` directory to enable SDD validation." and stop.

Determine which specs govern the target file based on its location and purpose (e.g., data model files check against object specs, route files check against API specs, etc.).

## Step 3: Validate line by line

For the target file, check:

1. **Imports and dependencies**: Does it import from the right places per project conventions?
2. **Object fields**: Do field names match spec-defined standards? Are required fields present?
3. **Enum/constant values**: Are only canonical values used (not ad-hoc strings)?
4. **Data flow**: Does data flow follow the documented architecture?
5. **Lifecycle**: Are state transitions correct per spec?
6. **Anti-patterns**: Any violations of documented anti-patterns?
7. **Error handling**: Are outcomes/errors handled per spec conventions?
8. **Auth/access**: Are access control rules respected per spec?

## Step 4: Report

Return a concise validation report:

### File: `<path>`
### Governing specs: (list which were checked)

### Findings
For each issue:
- **Line X**: [VIOLATION|WARNING|INFO] — description
  - Spec: which spec section
  - Fix: what to change

### Summary
- X violations, Y warnings, Z info
- "Spec-compliant" if no violations found

If the user wants, offer to fix the violations automatically.

---

After the Agent returns, relay the validation results to the user.
