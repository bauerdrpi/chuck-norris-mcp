# Common Architectural Drift Patterns

Generic drift patterns to watch for in spec-driven projects. Adapt to your project's specific specs.

## D-01: Frontend Security Check Without Backend Validation

**Detection:** Security/capability checks only in frontend code, no matching backend validation.
**Fix:** Add matching backend validation. Frontend checks become UX hints only.

## D-02: Data Filtering Outside the Data Layer

**Detection:** `if user.role`, `filter(r => r.field)` removing data outside the designated data access layer.
**Fix:** Remove filter. Data layer applies access control at query time. Render what it returns.

## D-03: Hardcoded Domain Vocabulary

**Detection:** Literal domain terms in templates/UI instead of configurable vocabulary.
**Fix:** Replace with vocabulary abstraction (config, i18n, or vocab service).

## D-04: Invented Enum/Constant Values

**Detection:** Ad-hoc strings where canonical constants should be used.
**Fix:** Use only canonical values from the project's constants module.

## D-05: Sensitive Data in Request Bodies

**Detection:** Session/auth data passed in request bodies instead of being read from session/context.
**Fix:** Read from session/context server-side.

## D-06: Auto-State-Progression

**Detection:** State transitions triggered automatically by other state transitions (cascade).
**Fix:** Each state transition should be an explicit action, not an automatic chain.

## D-07: Missing Fallback for Optional Config

**Detection:** Accessing optional config fields without null checks or defaults.
**Fix:** Always use safe access with sensible defaults.

## D-08: Bypassing Access Control

**Detection:** Operations performed without checking required capabilities/permissions.
**Fix:** Gate on the appropriate capability/permission check.

## D-09: Concern Mixing Across Modules

**Detection:** Module A's concerns appearing in Module B's configuration or code.
**Fix:** Move the concern to the correct module.

## D-10: Action from Wrong Boundary

**Detection:** Actions dispatched from a layer/component that shouldn't own them.
**Fix:** Move action to the correct boundary or update spec.

## D-11: Mutable Immutable Objects

**Detection:** Write operations on objects that should be frozen/immutable, without checking immutability state.
**Fix:** Guard: if object is frozen/sealed, reject writes.

## D-12: Workflow Engine in Workers

**Detection:** `if type === ... then create(...)` patterns creating sequencing logic in task handlers.
**Fix:** Tasks publish results, orchestrators sequence. No implicit chaining.

## D-13: Direct Data Store Access

**Detection:** Direct database/store client imports outside the designated data access layer.
**Fix:** Use the project's data access layer/API.

## D-14: Framework Misconfiguration

**Detection:** Framework features used in ways that conflict with project architecture (e.g., `root_path` conflicts with reverse proxy setup).
**Fix:** Follow project's documented configuration patterns.

## D-15: Retry Logic Hiding Failures

**Detection:** `retry`, `backoff`, `tenacity`, `sleep` wrapping calls that should fail fast.
**Fix:** Let failures propagate. Handle at the appropriate boundary.
