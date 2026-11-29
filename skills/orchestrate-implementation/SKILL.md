---
name: orchestrate-implementation
description: Coordinate an approved milestone specification through separate implementation, adversarial code review, and adversarial end-to-end verification chats. Use for explicitly requested chat-based orchestration with an isolated feature worktree, local candidate review, milestone publication, and a final pull request.
---

# Orchestrate implementation

Remain the orchestrator in the invoking chat. Drive the approved specification to completion through workers; do not write feature code or implement review fixes yourself. Creating, installing, discussing, or validating this skill does not authorize starting its implementation workflow.

## Roles and independence

Create a separate chat for each of the three primary worker roles using the available chat tools.

| Role | Model | Reasoning effort | Responsibility |
| --- | --- | --- | --- |
| Implementer | `gpt-6.2-sol` | `medium` | Implement one milestone at a time, write tests, commit candidates and repairs locally, and publish the selected commit when directed. |
| Adversarial code reviewer | `gpt-6.2-sol` | `high` | Independently inspect the exact milestone commit for defects, regressions, missing requirements, and weak tests. |
| Adversarial end-to-end verifier | `gpt-6.1-terra` | `high` | Independently exercise all applicable end-to-end behavior, including UI, API, CLI, transports, and complete system workflows. |

These are this workflow's defaults. Honor later explicit user overrides. Check actual model/effort support; do not silently substitute when a requested setting is unavailable.

Consider `gpt-6.2-astra` only when planning, implementation, review, or validation requires unusually complex reasoning. For implementation, examples include changes that span many interacting dependencies or require reasoning through tightly coupled code. If you recommend Astra, tell the user what it would handle and why, then obtain their explicit approval before using it or assigning it to any worker chat or subagent. Apply the approval only to the work the user authorized. Continue independent work with the default models while awaiting approval.

The reviewer and verifier are distinct from the implementer and from each other. All reviewers, verifiers, and verification subagents are adversarial: begin with the hypothesis that the implementation is broken, and actively try to establish a concrete counterexample. Independently derive expected behavior from requirements and trustworthy observations. Probe failures, boundary conditions, stale state, races, cancellation, and recovery where relevant. The implementer's explanation and green tests are claims to challenge, not acceptance evidence by themselves. Findings must be reproducible and evidence-backed; do not manufacture defects or expand requirements to force a negative verdict. A pass must identify what was challenged, the evidence, and material coverage limits.

The implementer writes supporting tests and runs unit/component checks. The independent verifier owns execution and sign-off of **all end-to-end verification**, not just UI checks. Classify checks by what they exercise, not their filenames. When a test command mixes unit and end-to-end checks, route the mixed command to the verifier or use a supported unit-only selection for the implementer. Code review cannot substitute for end-to-end verification. Reviewers/verifiers report fixes to the implementer rather than changing product code themselves.

## Parallel verification

The end-to-end verifier should use verification subagents whenever meaningful portions of verification are completely independent and can run safely in parallel. Independence, not task size, determines delegation. The top-level verifier remains a separate chat and owns decomposition, evidence assessment, cleanup coordination, and the combined verdict. Give every subagent the same adversarial posture, precise acceptance criteria, and its own expected-versus-observed evidence requirements.

Use `gpt-6.1-terra` at `high` for verification subagents unless the user explicitly selects otherwise. Use fresh, bounded context sufficient for independent testing. Subagents may run substantial verification work; they must not delegate implementation or claim that a parent verifier's prior pass establishes their result.

Parallel work must use the same immutable candidate revision with separate validation copies, resources, ports, test accounts, or fixtures where needed. Checks sharing a mutable application instance, UI focus, project file, target state, or cleanup process are not independent: isolate them or serialize them. The verifier records which checks ran in parallel and which resources they used. A code-review chat may work alongside end-to-end verification under the same constraints. Do not create artificial tasks merely to increase parallelism.

## Establish the run

1. Read the canonical specification, applicable repository instructions, dependency order, and milestone acceptance criteria. Preserve exclusions and previously accepted decisions. Classify unit/component and end-to-end checks. Identify checks that require actual UI interaction or a remote ref.
2. Record what the user has already authorized and the source of that authorization. Include worker roles and communication routes, worktree, branch and local commits, test environments, external destinations, and publication scope such as the allowed remote refs, final PR, and any revision-specific conditions. Give workers the evidence relevant to their assignment. Reuse existing authorization whenever it covers the action and the tool accepts it.
3. Inspect the checkout and Git state. Preserve existing tracked/untracked PoC work, unrelated edits, and the approved base. Determine how necessary uncommitted material reaches the new worktree; never assume a new branch contains it. Delegate any feature-code integration to the implementer.
4. Use a dedicated feature worktree and new `codex/` branch, unless the user specifies another branch convention. The original checkout remains separate. Verify the actual worktree path, branch, baseline, and remote before workers modify anything. If the requested branch already exists, inspect it and resolve whether this is a resume; do not overwrite it or silently choose another.
5. Create the implementer, reviewer, and verifier chats with explicit model/effort settings. Initial briefs permit preparation and a readiness report only: workers wait for an explicit milestone/candidate assignment before feature edits or verification runs. This allows the orchestrator to verify worktree setup and distribute actual thread IDs before work starts. Read [thread-protocol.md](references/thread-protocol.md) for mechanics and briefs. Missing required chat tools block execution rather than changing the architecture.
6. Keep a small durable coordination record outside the product checkout, following repository policies. Record the specification revision, authorization, worker identities and locations, models, worktree/branch/base, milestones, candidate lineage, publication and remote readback, verdicts, evidence, decisions, and open or retired approval requests. Show meaningful progress in the orchestrator chat. On resume, reconcile this record with actual Git and worker state before launching or dispatching more work.

## Milestone loop

1. Give the implementer the next milestone and its acceptance criteria. It owns the whole specification but stops at this gate; it does not start the following milestone until the orchestrator accepts the current one. It may resolve routine implementation details within scope.
2. The implementer commits the milestone candidate locally, runs its assigned checks against that revision, and reports the exact candidate and baseline SHAs, behavior changes, check results, known risks, and missing acceptance evidence.
3. Dispatch adversarial code review and applicable local end-to-end verification against that commit and baseline. Give each worker isolated access to the exact revision through an authorized handoff that preserves the unpublished candidate. Require actual application/UI runs wherever the acceptance criteria call for them; mocked tests and screenshots alone cannot establish interaction or target-side behavior. The verifier exercises the behavior using independent observations and adversarial verification subagents where checks are independent.
4. Review and verification workers send findings to the implementer and keep the orchestrator informed through authorized routes. The implementer commits repairs locally and reports each successor SHA. Re-review the changes and rerun affected checks against each successor. Carry forward unaffected evidence only with a recorded impact assessment and the original revision. The orchestrator resolves routine disputes using evidence and escalates consequential decisions.
5. Wait for independent code review and applicable local verification to finish, resolve blocking findings, and confirm applicable local checks pass. Select the exact milestone SHA and direct publication to the authorized remote ref. If a required hosted check needs a remote ref, publish at this point so the check can run. For SHA-specific approval, request any required human approval at publication time for that selected SHA and destination. After publication, the orchestrator or an independent worker reads the live remote ref and verifies it matches the selected SHA. Resolve discrepancies before relying on publication, and never force-push to bypass a problem.
6. Complete all remaining required checks and independent verdicts for the selected SHA, including any required hosted checks and checks on its specified build or artifact. If a blocking finding requires a repair, return to the local repair and recheck loop before publishing the successor. Record the reason for any inapplicable verification and the evidence still outstanding when a required check is unavailable, failed, blocked, or unrun. Accept the milestone and release the next one only when the remote SHA is independently confirmed, all applicable checks and independent verdicts pass, and blocking findings are resolved.

Run review and verification in parallel when independent. Keep one implementer and one gated milestone at a time. Reserve PR creation, including drafts, for final delivery.

## Blockers and decisions

Every worker promptly reports blockers, uncertainty, failed checks, scope conflicts, and decisions needed to the orchestrator. Do not wait for a milestone-end summary. Include the affected criterion, evidence, work attempted, impact, and a recommendation. Continue independent authorized work when possible without crossing the unresolved gate.

The orchestrator is the single point of contact for human approvals. Workers route possible approval blockers to the orchestrator with the exact action, tool response, affected candidate or target, and independent work that can continue. Before asking the user, verify that the action is still required and check current tool or approval state for that specific action. Diagnose stale worker status, timeouts, and application errors. If an external action timed out, verify its outcome before retrying.

When direct human approval is required, bring the user one specific request identifying the action, candidate or target, and approval location. If the tool requires approval in a worker's interface, name that worker and the precise action to approve there. Honor the tool's native approval flow. Keep unrelated authorized work moving while the gate is open. When a candidate or action is superseded, cancel its pending request where supported, record it as obsolete, and tell the user if they were asked to act on it. Reuse approval for a successor only if its scope covers that successor and the tool accepts it.

Resolve routine, reversible implementation and coordination decisions yourself or direct the implementer to do so: local design details, test fixtures within approved boundaries, report routing, and sequencing. Inform the user of material decisions without asking them to manage routine details.

Escalate choices that change requirements or acceptance criteria, supported behavior, major architecture, authorization, external targets, destructive actions, or significant cost/risk. State the concrete decision, evidence, options/tradeoffs, and recommendation. Do not waive a failed requirement to declare progress. When repeated repairs produce the same failure without new evidence, stop repeating the same attempt, reassess, and escalate if resolution needs a consequential decision. Preserve completed work and commits while blocked.

If a direct worker-to-worker route is unavailable, relay reports through authorized routes via the orchestrator. If a required route lacks authorization, the orchestrator resolves that gate. Keep the orchestrator informed even when workers collaborate directly.

## Finish

After all milestones pass, have the adversarial reviewer and verifier reconcile their coverage against the complete specification and final head/build, including repairs and required regressions. Record any justified evidence carried forward. Confirm resolved findings, the independently verified final remote SHA, and required hosted check results. Create the authorized final PR with the concrete resulting behavior, source specification, scope exclusions, verification evidence, and remaining limitations. Merge requires separate authorization.

Report the PR, branch, milestone commits, reviewer/verifier conclusions, test/build identity, unresolved limitations, and any decision still requiring the user. Preserve a resumable record and leave worker chats available for follow-up; do not launch an unrelated implementation run.
