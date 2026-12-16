# Architecture assessment

## Work from consequences

Select representative operations and state the coverage of the review. Turn
each important quality into a scenario. For a reliability requirement, ask
what a caller should observe if a process stops after writing data but before
acknowledging a request. For maintainability, identify a likely change and
the decisions that would have to move together. Use documented thresholds
when available. Label proposed thresholds for discussion.

## Trace coupling beyond imports

Follow the relevant dependencies in both directions. Check what callers must
know and what the implementation assumes about its callers.

| Evidence | Question |
| --- | --- |
| Imports, exposed types, build targets and runtime registration | Does the actual dependency direction match the intended boundary? Can a caller bypass the interface? |
| Shared records, schemas, caches or message formats | Who may write, validate and evolve the representation? Which other consumers silently depend on it? |
| Lifecycle, ordering and concurrency | Who coordinates initialization, cancellation, retries, cleanup and competing updates? What happens on partial failure or duplicate delivery? |
| Configuration, deployment and shared resources | Which components require coordinated releases, settings, capacity or recovery? Could one failure affect unrelated work? |
| Identity and trust boundaries | Where are permissions checked and sensitive data isolated? Which guarantees would move with the responsibility? |

Use change history when coordinated edits are relevant. Confirm why files
changed together before inferring coupling. A bulk rename is weak evidence.

## Assess drift

Compare the code at the relevant revision with the decision in force. Separate
current behavior, accepted targets, open proposals, temporary coexistence,
documented exceptions and unexplained deviations. Check the actual change
since a plan was written, including relevant commits and affected consumers.

For each discrepancy, explain whether the implementation, documentation or
decision needs attention and why. Name any conflicting decision record and
the new evidence that might justify reopening it. Identify completed work,
obsolete steps and remaining risks. Avoid treating unfinished migration work
as a defect solely because the target differs.
