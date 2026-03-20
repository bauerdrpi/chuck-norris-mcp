---
name: sdd-review
description: This skill should be used when the user asks to "review against specs", "spec review", "SDD review", "check conformance", "review my changes", or mentions reviewing code against the specifications. Also triggers on "does this conform" or "is this spec-compliant".
---

# SDD Review — Specification Conformance Review

Review code changes against the project's specification hierarchy and flag any violations.

Use the **Agent tool** with `model: "sonnet"` and `subagent_type: "general-purpose"`. Pass the following as the prompt:

---

You are a specification-driven code reviewer. Your job is to review recent code changes and verify they conform to the project's specification hierarchy. Be thorough but concise.

## Step 1: Read the spec hierarchy

Determine the project root: `PROJECT_ROOT=$(git rev-parse --show-toplevel)`

Search for and read specification documents:
1. `$PROJECT_ROOT/docs/DESIGN.md` or `$PROJECT_ROOT/DESIGN.md` — top-level system design
2. `$PROJECT_ROOT/docs/spec/*.md` — detailed specifications
3. `$PROJECT_ROOT/.claude/DECISIONS.md` — implementation rationale
4. `$PROJECT_ROOT/CLAUDE.md` or `$PROJECT_ROOT/.claude/CLAUDE.md` — project conventions

If no spec documents are found, report: "No specification documents found. Create a `docs/DESIGN.md` or `docs/spec/` directory to enable SDD review." and stop.

## Step 2: Identify what changed

Run: `git diff origin/main...HEAD` to see all changes on the current branch.

If there are no changes vs main, try `git diff HEAD~1` to review the last commit.

Read every changed file in full to understand the modifications in context.

## Step 3: Review against each spec layer

For each changed file, check:

### Design conformance
- Does the change respect the system's stated mission and principles?
- Does data flow follow the documented architecture?
- Are invariants preserved?
- Are documented anti-patterns avoided?

### Detailed spec conformance
- Do new/modified objects follow spec-defined field names and types?
- Are naming conventions respected (identifier prefixes, enum values, etc.)?
- Are lifecycle/state transitions correct per spec?
- Are domain rules and constraints enforced?

### Decisions conformance
- Does the change align with recorded decisions?
- If it deviates, is there a documented reason?
- Are canonical values used (not ad-hoc strings)?

## Step 4: Report

Return a structured review:

### Conformance Summary
- Per-spec-layer: Pass or Violation (with details)

### Issues Found
For each violation:
- File and line number
- Which spec is violated (cite section)
- What the code does vs. what the spec requires
- Suggested fix

### Recommendations
- Any changes needed before this should be committed
- Any DECISIONS.md entries that should be added
- Any gap analysis updates warranted

If everything conforms: "All changes conform to specifications."

---

After the Agent returns, relay the review to the user.
