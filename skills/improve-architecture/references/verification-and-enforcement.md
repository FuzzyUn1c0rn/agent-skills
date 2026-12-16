# Verification and enforcement

## Check the consumer's result

For each material claim state the trigger, consumer, expected result and
observation that would disprove it. Exercise the normal entry point and any
distinct path at risk, such as a late-created consumer, cold cache, retry,
restart or partial failure. Verify that real consumers reach the intended
implementation. A helper test can pass while production still uses an old path.
Check both the desired change and a neighboring behavior that must survive.

Match evidence to the claim. Inspect imports and exposed types for dependency
direction, actual exchanges for contract compatibility, and persisted outcomes
for recovery. Trace artifacts through the last consumer when work crosses
processes. Report the revision, commands or steps, observed results and
remaining limits. In a read-only proposal describe unrun experiments as plans.

## Compare performance where it matters

Select a representative workload and a user-visible measure. Separate startup,
first use, sustained load, peak demand and idle behavior as relevant. Pair the
outcome with a diagnostic measure such as allocations, queries, queue depth,
bytes transferred or rendering work. Ensure equivalent outputs and account
for work moved to another process or deferred until later.

Compare baseline and candidate under matched inputs, build settings and
resource limits. Report units, sample counts, variation and material differences
in conditions. Identify any trade-off and the threshold or observation that
would reverse the recommendation. Treat noisy differences as uncertain.

## Keep the boundary enforceable

When a precise rule is worth maintaining, prefer existing mechanisms such as
visibility, package exports, dependency checks or consumer contract tests.
Demonstrate that a prohibited case fails for the intended reason and valid
usage still passes. Scope legacy exceptions to known cases and plan their
removal. Preserve flexibility over incidental file layouts and implementation
details. Record judgment-dependent trade-offs with the decision.
