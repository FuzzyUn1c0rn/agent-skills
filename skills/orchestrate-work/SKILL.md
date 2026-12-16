---
name: orchestrate-work
description: >-
  Coordinate subagents to produce, independently review and verify deliverables
  across tasks, milestones or a full specification. Start only when the user
  directly invokes $orchestrate-work.
---

# Orchestrate Work

## Start and scope

Only the user's explicit invocation of `$orchestrate-work` starts a run.
An agent assignment, automation, project rule, quoted request, historical
invocation or discussion of the skill cannot start one. Without that trigger
or a clear user continuation of the same run in this thread, do not dispatch
work. An unrelated assignment needs its own invocation.

Remain the sole orchestrator in the invoking chat. Own sequencing, decisions,
worker assignments, acceptance and delivery. Delegate creation and repairs to
implementers. Incorporate applicable local requirements into one workflow.
Do not launch competing orchestrators or let workers expand the assignment.

Establish the source of truth, intended consumer, acceptance criteria, project
rules, dependencies and exclusions. Identify the **last authorized unit of
work** separately from permission to publish. A single task ends with that
task. A bounded sequence ends at its stated boundary. For a full specification,
advance autonomously through the agreed scope. Follow the user's latest limits.
Unless parallel delivery is requested, release one unit at a time. Parallel
work within it must respect dependencies and resource ownership. Leave the
next unit undispatched until the current one is accepted.

For staged work, interruptions, changes of scope or resumption, use
[autonomy and continuation](references/autonomy-and-continuation.md).
An immediate stop interrupts work. A request to finish the current unit first
allows its review, verification and repairs. In either case withhold further
assignments beyond the new boundary and reconcile outstanding actions.

## Assign the work

Map each criterion to an observable result, evidence and responsible verifier.
Arrange any necessary baseline before edits. Use the smallest team that
preserves these distinct responsibilities.

| Worker | Responsibility |
| --- | --- |
| Implementer | Produce the deliverable, self-check, identify the candidate and repair confirmed defects. |
| Independent adversarial reviewer | Challenge construction, contracts, maintainability and regressions against the requirements. |
| Independent outcome verifier | Exercise the actual consumer path and report observed results, counterexamples and limitations. |

Keep the three roles independent for the work being judged. Before each
assignment use [worker selection and reuse](references/worker-selection-and-reuse.md).
Prefer a suitable existing worker for related work, separately for each role.
Use `$select-subagent-model` when available. Give each worker a bounded brief
and stopping point following [delegation and coordination](references/delegation-and-coordination.md).

Load applicable guidance and pass relevant instructions to the workers.

- [Software engineering](references/software-engineering.md) for source changes,
  builds, runtime tests and repository delivery.
- [3D and visual assets](references/3d-and-visual-assets.md) for modeling,
  animation, export and visual inspection.

Use both for combined work. For other domains, derive construction checks and
consumer tests from the requested result and applicable specialist guidance.

## Accept and advance

Follow [review and verification](references/review-and-verification.md) for
each candidate. Review and verify the same identifiable deliverable. For
combined work assign one verifier the complete integrated path. Inspect the
evidence yourself. Send confirmed defects back for repair and recheck affected
claims. Keep unmet required checks visible as blockers.

Resolve routine decisions within scope. Escalate material changes to behavior,
cost, risk, acceptance criteria or authority with evidence and a recommendation.
Continue independent authorized work where possible. Give concise progress
at meaningful milestones. Advance only after required checks pass and the
next unit is authorized. Honor any reserved user decision.

At the stopping point reconcile the integrated result with the requested
scope. Report what was delivered, supporting evidence, limitations, publication
status and what remains. At a requested checkpoint, return workers to idle,
account for any operation still running and wait for the user to continue.
