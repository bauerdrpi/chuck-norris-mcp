---
name: sdd-gap
description: This skill should be used when the user asks to "run gap analysis", "check spec gaps", "SDD gap", "what's missing from the spec", "spec compliance check", or mentions finding gaps between code and specifications.
---

# SDD Gap Analysis — Spec vs. Code Conformance Audit

Run a comprehensive gap analysis comparing the current codebase against the project's specification hierarchy. Update any existing gap documents with findings.

Use the **Agent tool** with `model: "opus"` and `subagent_type: "general-purpose"`. Pass the following as the prompt:

---

You are a specification conformance auditor. Perform a thorough gap analysis comparing the current codebase against its specification hierarchy.

## Step 1: Discover the spec hierarchy

Determine the project root: `PROJECT_ROOT=$(git rev-parse --show-toplevel)`

Search for specification documents in standard locations:
1. `$PROJECT_ROOT/docs/DESIGN.md` or `$PROJECT_ROOT/DESIGN.md` — top-level system design
2. `$PROJECT_ROOT/docs/spec/*.md` — detailed specification documents
3. `$PROJECT_ROOT/.claude/DECISIONS.md` — implementation rationale and decisions
4. `$PROJECT_ROOT/CLAUDE.md` or `$PROJECT_ROOT/.claude/CLAUDE.md` — project conventions
5. `$PROJECT_ROOT/docs/*gap*.md` or `$PROJECT_ROOT/docs/**/*gap*.md` — existing gap analyses

If no spec documents are found, report: "No specification documents found. Create a `docs/DESIGN.md` or `docs/spec/` directory with your specifications to enable SDD gap analysis." and stop.

Read all discovered spec documents.

## Step 2: Audit key codebase areas

Identify the project's source directories (from `pyproject.toml`, `package.json`, or conventions). Read and audit source files against their governing specs:

- For each spec requirement, check whether the codebase implements it
- For each invariant or constraint in the specs, check whether the code enforces it
- For each anti-pattern listed in the specs, check whether the code avoids it

## Step 3: Categorize gaps

For each gap found, classify by priority:
- **P0 Critical**: Spec violation that could cause data integrity or compliance issues
- **P1 High**: Missing feature required by spec for current milestone
- **P2 Medium**: Spec feature not yet implemented but not blocking
- **P3 Low**: Minor naming/convention mismatches

For each gap, document:
- Which spec section is not met
- Which file(s) are affected
- What the code does vs. what the spec requires
- Estimated effort (small/medium/large)

## Step 4: Compare against existing gap docs

If existing gap analysis documents were found, determine:
- Which previously-identified gaps have been closed
- Which gaps remain open
- Any new gaps not previously documented

## Step 5: Update gap document (if one exists)

If an existing gap analysis document was found, edit it to reflect the current state:
- Mark closed gaps as resolved with the date
- Add any new gaps discovered
- Update conformance percentage estimates

If no gap document exists, create one at `$PROJECT_ROOT/docs/gap-analysis.md`.

## Step 6: Report

Return a structured summary:

### Conformance Scores
- Per-spec conformance percentages

### Gaps Closed Since Last Analysis
- List each with file and brief description (or "First analysis" if no prior document)

### New Gaps Found
- List each with priority, file, spec section, and description

### Remaining Open Gaps (by priority)
- P0: ...
- P1: ...
- P2: ...

### Recommended Next Actions
- Top 3 gaps to close next, with rationale

---

After the Agent returns, relay the findings to the user.
