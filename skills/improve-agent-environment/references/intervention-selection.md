# Selecting an intervention

State the condition to protect and the behavior that must remain valid.
Compare viable options by prevention, detection, cost of adoption and upkeep,
regression risk, discoverability and effect on human contributors. Prefer a
local fix when it provides comparable protection. The order below guides
judgment without requiring a redesign before a smaller change.

1. **Correct the source of the mistake.** Repair a misleading canonical
   example, simplify an entry point or make an invariant part of the API.
   Inspect callers before consolidating implementations. Preserve intentional
   differences and public contracts.
2. **Enforce a precise rule.** Use existing types, lint, contract tests or CI.
   For legacy violations, allow only identified existing cases and prevent
   new ones. A total count can hide a new violation behind an unrelated
   removal. Check false positives and prune obsolete exceptions.
3. **Make the outcome observable.** Reuse the supported launcher or test
   harness. Add a reproducible fixture, diagnostic, isolated resource or
   comparison command where the current workflow loses evidence. A meaningful
   failure should be distinguishable from an unavailable environment.
4. **Place remaining judgment where it is used.** Correct an existing source
   before adding another. Put local conventions in the nearest applicable
   instructions, design rationale in the project's architecture records and
   reusable procedures in the skill that owns the workflow. Propose a new
   skill only for a distinct repeatable task with a clear trigger, boundaries
   and outcome. Require cross-project evidence before suggesting global rules.
5. **Keep human decisions visible.** Preserve required approvals, independent
   checks and consequential product decisions. Reduce avoidable interruptions
   by carrying the relevant scope and evidence into handoffs.

For example, if workers choose a deprecated fixture builder, check which
builder the starter example imports and whether both support the same cases.
Fix a stale example first if that explains the wrong turn. If new uses are
prohibited, enforce that rule at the import boundary while keeping supported
legacy migrations working. Test both a new caller and a legitimate old one.
