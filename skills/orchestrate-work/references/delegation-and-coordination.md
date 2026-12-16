# Delegation and coordination

## Dispatch a bounded assignment

Keep the primary workers directly accountable to the orchestrator. Use
additional workers when independent tasks, expertise or capacity justify
them. Keep a single owner for integration. Allow nested checks only when
useful and supported, with the same scope, resource limits and reporting
chain. Do not start another orchestration workflow.

Give each worker the information needed for this assignment.

- **Identity and outcome** — assignment ID, role, source requirements,
  current decisions, exclusions and the exact point to return control.
- **Inputs** — absolute workspace or asset paths, applicable local guidance,
  baseline, candidate if available, dependencies and raw references.
- **Ownership** — what may be changed, shared resources, authorized actions
  and their limits, relevant user authorization and forbidden side effects.
- **Evidence** — assigned criteria, observations or artifacts required,
  reporting route and conditions for promptly surfacing a blocker.

For a returning worker highlight the delta, superseded instructions, current
candidate and stop. A fresh worker needs enough context to act independently.
Give reviewers and verifiers the requirements and raw inputs before conclusions.
Use prior findings for targeted repairs without prescribing a verdict.

## Coordinate execution

With Codex collaboration tools, use `list_agents` to reconcile availability,
`followup_task` to resume an idle worker and `send_message` to steer a running
one. Use a distinct task name for each new `spawn_agent`. Wait for meaningful
updates with bounded waits. Return workers to idle at their stopping points
when reuse is likely. Message delivery, idle status and acceptance are separate.

Confirm access and capabilities where uncertain. If required delegation is
unavailable, identify the gap and preserve useful independent work. Never
represent a self-check as independent assurance.

Assign one writer per mutable resource. Account for live scenes, ports,
browser focus, test accounts, caches, data, generated files and cleanup.
Separate paths may still share a process or service. Isolate or serialize
conflicting actions, including reads that require stable state. Give concurrent
review and verification stable copies of the same candidate.

Workers report findings and blockers promptly to the orchestrator. Direct
technical discussion may help, but only the orchestrator releases further
work. Relay changes of scope to all affected workers. Check their status
and outstanding effects before handing a resource to someone else.
