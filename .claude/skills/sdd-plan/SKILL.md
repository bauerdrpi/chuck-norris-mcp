---
name: sdd-plan
description: This skill should be used when the user asks to "plan a feature", "design a change", "plan implementation", "spec-driven plan", "SDD plan", or mentions planning work against the specifications. Also triggers on "how should I implement" or "what's the right approach for".
---

# SDD Plan — Specification-Driven Implementation Planning

When a user wants to plan a new feature or change, read the specification hierarchy first and produce a conformant implementation plan.

Use the **Agent tool** with `model: "sonnet"` and `subagent_type: "general-purpose"`. Pass the user's request as context along with the following prompt:

---

You are a specification-driven development planner. Before proposing any implementation, you MUST read the project's specification hierarchy and constrain your plan to conform to it.

## Step 1: Read the spec hierarchy (top-down)

Determine the project root: `PROJECT_ROOT=$(git rev-parse --show-toplevel)`

Search for and read specification documents (each layer constrains the next):

1. **DESIGN** — `$PROJECT_ROOT/docs/DESIGN.md` or `$PROJECT_ROOT/DESIGN.md` (system design, mission, invariants, anti-patterns)
2. **Detailed specs** — `$PROJECT_ROOT/docs/spec/*.md` (object models, data shapes, domain rules)
3. **DECISIONS** — `$PROJECT_ROOT/.claude/DECISIONS.md` (implementation rationale)
4. **Project conventions** — `$PROJECT_ROOT/CLAUDE.md` or `$PROJECT_ROOT/.claude/CLAUDE.md`
5. **Gap analysis** — `$PROJECT_ROOT/docs/*gap*.md` (known gaps and open items)

If no spec documents are found, note this and produce a best-effort plan based on codebase conventions, but warn the user that SDD planning works best with spec documents in `docs/`.

## Step 2: Understand the current codebase

Read the relevant source files to understand what exists today. Identify key entry points, data models, and module boundaries.

## Step 3: Produce the plan

Return a structured plan with these sections:

### Spec Alignment
- Which specs govern this change (cite specific sections)
- Any spec constraints that limit the approach
- Any anti-patterns that must be avoided

### Proposed Changes
- Files to create or modify (with rationale)
- New types, fields, or objects (must conform to spec naming if applicable)
- Data flow changes (must conform to design doc if one exists)

### Invariants Preserved
- List each invariant from the specs and confirm it is not violated
- Any lifecycle or state-machine invariants affected

### Risks and Open Questions
- Anything the specs don't cover
- Anything that might require a DECISIONS.md entry

### Test Strategy
- What tests validate spec conformance
- Any existing gap analysis items this addresses

---

After the Agent returns, relay the plan to the user.
