---
name: orchestrate-implementation-with-sub-agents
description: Coordinate an approved milestone specification from the invoking Codex chat using implementer, adversarial code reviewer, and adversarial end-to-end verifier subagents. Use for explicitly requested subagent orchestration with an isolated feature worktree, milestone pushes, and a final pull request.
---

# Orchestrate implementation with sub-agents

Remain the orchestrator in the invoking chat. Drive the approved specification to completion through workers, leaving feature code and review fixes to the implementer. Creating, installing, discussing, or validating this skill does not authorize starting its implementation workflow.

## Roles and independence

Use Codex collaboration tools to spawn the three primary workers as direct subagents of the orchestrator. Keep coordination in the invoking chat.

| Role | Model | Reasoning effort | Responsibility |
| --- | --- | --- | --- |
| Implementer | `gpt-6.2-sol` | `medium` | Implement the specification one milestone at a time, write tests, and commit and push work and repairs. |
| Adversarial code reviewer | `gpt-6.2-sol` | `high` | Independently inspect the exact milestone commit for defects, regressions, missing requirements, and weak tests. |
| Adversarial end-to-end verifier | `gpt-6.1-terra` | `high` | Independently exercise all applicable end-to-end behavior, including UI, API, CLI, transports, and complete system workflows. |

Honor explicit user overrides to these defaults. Verify model and effort support and surface unavailable settings before assigning substitute settings.

Consider `gpt-6.2-astra` only when planning, implementation, review, or validation requires unusually complex reasoning. For implementation, examples include changes that span many interacting dependencies or require reasoning through tightly coupled code. If you recommend Astra, tell the user what it would handle and why, then obtain their explicit approval before using it or assigning it to any worker or verification subagent. Apply the approval only to the work the user authorized. Continue independent work with the default models while awaiting approval.

The reviewer and verifier work independently from the implementer and each other. Every reviewer and verifier begins with the hypothesis that the implementation is broken and looks for concrete counterexamples. Independently derive expected behavior from requirements and trustworthy observations. Probe failures, boundary conditions, stale state, races, cancellation, and recovery where relevant. Challenge the implementer's explanation and green tests with independent evidence. Report reproducible findings within the requirements. A pass must identify what was challenged, the evidence, and material coverage limits.

The implementer writes supporting tests and runs unit and component checks. The independent verifier owns execution and sign-off of **all end-to-end verification**. Classify each check by the behavior it exercises. When a test command mixes unit and end-to-end checks, route the mixed command to the verifier or use a supported unit-only selection for the implementer. Require independent evidence from both review and verification. Reviewers and verifiers report findings through the orchestrator.

## Parallel verification

The end-to-end verifier should spawn its own verification subagents whenever meaningful portions of verification are completely independent and can run safely in parallel, regardless of task size. The verifier owns decomposition, evidence assessment, cleanup coordination, and the combined verdict. Give each delegated verifier the same adversarial posture, precise acceptance criteria, and its own expected-versus-observed evidence requirements.

Use `gpt-6.1-terra` at `high` for verification subagents unless the user explicitly selects otherwise. Use fresh, bounded context sufficient for independent testing. Give verification subagents substantive verification work and require fresh evidence from each assignment. Product fixes stay with the implementer.

Parallel work must use the same immutable candidate revision with separate validation copies, resources, ports, test accounts, or fixtures where needed. Isolate or serialize checks sharing a mutable application instance, UI focus, project file, target state, or cleanup process. The verifier records which checks ran in parallel and which resources they used. Code review may work alongside end-to-end verification under the same constraints. Do not create artificial tasks merely to increase parallelism.

## Establish the run

1. Read the canonical specification, applicable repository instructions, dependency order, and milestone acceptance criteria. Preserve exclusions and previously accepted decisions. Establish which checks are unit/component versus end-to-end and which require actual UI interaction.
2. Confirm existing authorization for worker delegation, worktree and branch setup, milestone commits and pushes, the final PR, and bounded test environments. Reuse existing authorization and ask only for genuinely missing authority or a consequential unresolved decision. Pass the relevant scope and authorization to each worker. Use internal collaboration tools to relay reports and keep external actions within the authorized scope.
3. Inspect the checkout and Git state. Preserve existing tracked and untracked PoC work, unrelated edits, and the approved base. Determine how necessary uncommitted material reaches the new worktree. Delegate any feature-code integration to the implementer.
4. Use a dedicated feature worktree and new `codex/` branch, unless the user specifies another branch convention. Verify the actual worktree path, branch, baseline, and remote before workers modify anything. If the requested branch already exists, preserve it and determine whether the run should resume there.
5. Read the [subagent protocol](references/subagent-protocol.md) for dispatch, runtime requirements, and worker briefs. Spawn the implementer, reviewer, and verifier with explicit model and effort settings. Use readiness briefs to establish each worker's tools and checkout access, including the verifier's ability to delegate one level deeper. Send an explicit milestone or candidate assignment before any feature edits or verification runs.
6. Keep a small durable coordination record outside the product checkout, following repository policies. Record the specification and revision, authorized scope, worker identities and models, worktree, branch, base, milestones, candidate commits, pushes, verdicts, evidence, decisions, and blockers. Show meaningful progress in the orchestrator chat. On resume, reconcile the record with Git and the live agent roster before dispatching more work.

## Milestone loop

1. Give the implementer the next milestone and its acceptance criteria. It owns the whole specification, resolves routine implementation details within scope, and returns at each gate. Dispatch the next milestone after accepting the current one.
2. On completion, the implementer runs its assigned checks, makes a milestone commit, and pushes the feature branch. It reports the exact commit SHA, successful remote push, changed behavior, checks/results, known risks, and any missing acceptance evidence. A pushed candidate is not yet an accepted milestone. Never mark a failed push as complete or force-push to bypass a problem.
3. Dispatch adversarial code review and required independent end-to-end verification against that exact candidate and the agreed baseline. The reviewer inspects code, contracts, and tests. The verifier exercises end-to-end behavior with independent observations and adversarial verification subagents where checks are independent. Require actual application or UI runs and observations of interaction or target-side behavior wherever the acceptance criteria call for them.
4. Review and verification subagents report findings to the orchestrator, who relays actionable findings to the implementer. The implementer fixes confirmed defects, reruns its checks, commits and pushes repairs, and reports the new SHA. The orchestrator adjudicates routine disputes using independent evidence and escalates consequential decisions.
5. Recheck the new candidate after repairs. Review changes and rerun affected verification. Carry forward unaffected evidence only with an explicit impact assessment and the original revision recorded. Required final-build checks must use the exact packaged artifact or revision specified by the acceptance criteria.
6. Accept the milestone only after commit/push are confirmed, required adversarial review and verification pass, and blocking findings are resolved. A genuinely inapplicable verification category needs a recorded reason tied to the requirements. Unavailable, failed, blocked, or unrun required checks do not count as passes. Then release the next milestone.

The implementer commits and pushes after every milestone and after review repairs. Review/verification may run in parallel when independent, but there is one implementer and one gated milestone at a time. No PR, including a draft PR, is created during intermediate milestones.

## Blockers and decisions

Every worker promptly reports blockers, uncertainty, failed checks, scope conflicts, and decisions needed to the orchestrator. Do not wait for a milestone-end summary. Include the affected criterion, evidence, work attempted, impact, and a recommendation. Continue independent authorized work when possible without crossing the unresolved gate.

Handle routine, reversible decisions about design details, authorized fixtures, report routing, and sequencing with the implementer. Inform the user of material decisions.

Escalate choices that change requirements or acceptance criteria, supported behavior, major architecture, authorization, external targets, destructive actions, or significant cost/risk. State the concrete decision, evidence, options/tradeoffs, and recommendation. Do not waive a failed requirement to declare progress. When repeated repairs produce the same failure without new evidence, stop repeating the same attempt, reassess, and escalate if resolution needs a consequential decision. Preserve completed work and commits while blocked.

The verifier routes findings and blockers from its own subagents to the orchestrator. Use the same route for requests that require a human decision or a tool approval. Follow the tool's native approval flow for the affected action.

## Finish

After all milestones pass, have the adversarial reviewer and verifier reconcile their coverage against the complete specification and final head/build, including repairs and required regressions. Record any justified evidence carried forward. Confirm resolved findings, the final push, and relevant CI results. Create one PR with the concrete resulting behavior, source specification, scope exclusions, verification evidence, and remaining limitations. Do not merge it without separate authorization.

Report the PR, branch, milestone commits, reviewer and verifier conclusions, test and build identity, unresolved limitations, and any decision still requiring the user. Preserve a resumable record and finish outstanding worker assignments and validation cleanup before ending the run.
