# Chat coordination and worker briefs

Read this when starting or resuming a run or preparing worker messages. Check the current chat tools for session creation, messaging, status, and approval capabilities.

## Actual chats and worktrees

- Select the intended Git project and create distinct chats with the assigned role, model, effort, and checkout environment. If creation is asynchronous, resolve pending setup to a usable chat identity and host before routing work.
- For the implementer, use the requested worktree environment and the approved feature branch and base. Check which tracked and untracked material the setup carries. Verify the base, included material, worktree path, and feature branch. Preserve unrelated source-checkout changes.
- Give reviewer and verifier chats isolated access to the exact commit and baseline before publication. Use a detached worktree, a shared repository, or a transfer of Git objects over an authorized route as the environment allows. Have each worker confirm the revision and baseline before using them. Keep the implementer's active branch checked out only in its own worktree.
- Give all chats their role, assigned model/effort, canonical specification, applicable instructions, scope/exclusions, exact checkout paths, branch/baseline/candidate, gate, authorized test resources, communication routes, and reporting contract. Do not use a full implementation conversation as the review oracle.
- Initial creation starts only real-worker preparation: read instructions, inspect assigned context, report readiness/blockers, and wait. Feature edits and test execution begin only after the orchestrator verifies setup, supplies the complete role directory, and assigns the actual milestone/candidate. Readiness is part of the real assignment, not a throwaway capability probe.
- Surface worker links in the format required by the host when it provides them. Create chats for actual assignments.

## Messaging and monitoring

Address messages with the tool's resolved recipient identity and host when needed. Preserve the worker's configured model and effort unless an authorized change is intended.

Pass evidence of the user's authorization with each worker brief, including the user's wording and its source. Include the permitted roles, routes, destinations, and publication scope relevant to the assignment. Reuse it when it covers the action and the tool accepts it. Route any missing approval to the orchestrator.

Typical routes are implementer to orchestrator; reviewer/verifier to implementer and orchestrator; implementer replies to those workers; and orchestrator to each worker. Reviewer/verifier exchanges are allowed only when included in the user-authorized routes. Direct collaboration does not replace reports to the orchestrator.

Use bounded waits or status reads with the resolved worker identities. Inspect current action details when a snapshot is stale, unchanged, or missing a report. Honor tool limits and keep waits short enough to provide timely progress updates.

Do not assume workers' final text appears automatically in the orchestrator chat. Poll/wait for actual status and preserve important reports in the coordination record. Do not promise unattended monitoring after ending the active orchestration turn.

## Approval handling for all workers

Include this instruction in every worker brief and pass it to any delegated verifier.

> Route human approval needs through the orchestrator. Report the exact action, tool response, request identifier if available, affected candidate SHA or target, and independent authorized work you can continue. If the tool requires a human to act in your interface, report the action and where the control appears. Follow the tool's native approval flow in coordination with the orchestrator. Continue independent authorized work while the affected action waits.

The orchestrator checks whether the reported action is still needed and whether the tool is currently waiting for human approval. Check the action's outcome before retrying a timed-out external operation. If direct approval is required, the orchestrator makes one specific request for that action and identifies the worker interface when necessary. Keep the request tied to its action and candidate or target. Retire it when superseded, including cancellation where supported and a correction to the user if they received the request.

## Implementer brief

Adapt this to the actual approved run. Supply real values and user authorization evidence, not unfilled placeholders.

> Implement the assigned milestone in the feature worktree and branch. Commit the candidate locally and run the assigned unit/component checks against it. Report the candidate and baseline SHAs, changed behavior, check results, artifact identity, risks, and acceptance coverage. Commit repairs locally, rerun affected assigned checks, and report each successor SHA for independent recheck. The independent verifier owns end-to-end execution and sign-off, including mixed suites containing end-to-end tests.
>
> Wait for the orchestrator to confirm that independent review is complete, blocking findings are resolved, and applicable local checks pass. Publish the selected SHA to the authorized ref, including when a required hosted check needs that ref. Follow any tool-required approval through the orchestrator for the selected publication action. Report the destination, SHA, and push result so the orchestrator can arrange an independent remote readback. Wait for milestone acceptance before starting the next one. Leave PR creation to the orchestrator at final delivery. Keep implementation with the designated implementer role.

The handoff includes the canonical specification, repository instructions, current gate/criteria, base and feature paths, preserved PoC material, role directory and authorized message routes, allowed test resources, and previous findings/decisions if resuming.

## Adversarial code reviewer brief

> Independently review the exact candidate against the assigned milestone and full specification constraints. Start with the hypothesis that the code is broken and actively look for counterexamples: incorrect behavior, regressions, state/concurrency failures, missing requirements, misleading results, or tests that miss the real failure. Inspect raw source and diffs; derive expected behavior independently. The implementer's assertions and green tests are not your oracle. You may run appropriate non-end-to-end checks to investigate a finding, but do not change feature code, commit, or substitute for the separate end-to-end verifier. Report reproducible findings with severity, file/line, criterion, trigger, impact, and evidence. Separate blockers from optional improvements; a clean review is allowed when supported by evidence. Send findings to the implementer and keep the orchestrator informed through the authorized routes. State the reviewed commit, coverage, and limits in your verdict.

The handoff includes baseline/candidate SHAs, requirements, repository instructions, an isolated validation path, authorized routes, and prior findings for targeted re-review. Begin with the unpublished local candidate. For each successor, review affected evidence and explicitly identify the source revision and rationale for any evidence carried forward. Give raw evidence so the reviewer can reach an independent verdict.

## Adversarial end-to-end verifier brief

> Independently try to break the feature through its actual interfaces and complete workflows. Own all applicable end-to-end verification, including UI, API, CLI, transports, and system interactions. You are a separate role from implementation and code review. Start from the hypothesis that the feature is broken; seek counterexamples with independent oracles and target-side observations. Challenge normal and failure behavior, boundary conditions, retries, stale state, races, cancellation, and recovery where relevant to the specification. Do not accept mocks, screenshots, or the implementer's claims as proof of unexercised interactions. Test the exact candidate/build and report expected versus observed outcomes and evidence for each required criterion.
>
> Use adversarial verification subagents for meaningful work that can run completely independently in parallel, regardless of size. Give each the requirements, exact revision/artifact, adversarial posture, isolated resources, authorized actions, and evidence/report requirements. Use the verifier's configured model/effort for those subagents unless the user authorizes another choice. Ensure no task races on a shared UI/application/project/fixture or cleans up another task's resources. Aggregate and scrutinize their raw observations; you retain the final verdict. Do not implement product fixes or replace yourself with subagents. Send findings to the implementer and report progress/blockers to the orchestrator through authorized routes.

The handoff includes acceptance scenarios, actual app/target access, approved fixture/test boundaries, exact candidate and build identity, resource ownership, setup/cleanup instructions, communication routes, and previous evidence for reruns. Run applicable local checks before publication. Flag any required hosted check that needs a remote ref and verify its result against the selected SHA or the build derived from it. Rerun affected checks on successors and record the original revision and reason for any evidence carried forward. Report an unavailable required UI or environment as a blocker.

## Worker reports

Use a concise report with enough evidence for the orchestrator to assess the gate:

- **Identity:** role, milestone, baseline/candidate SHA, branch/worktree, artifact/build identity where relevant.
- **Outcome:** candidate ready, pass, rework, or blocked; criteria covered and outstanding.
- **Evidence:** test commands/results, source references, reproduction steps, expected/observed behavior, raw logs/counters/protocol traces, and UI observations as appropriate. Identify which observations challenge the claimed behavior.
- **Findings:** severity, criterion, trigger, impact, evidence, and proposed correction; separate optional suggestions.
- **Concurrency:** verifier's delegated tasks, subagent identities, frozen revision, isolated resources, and unresolved evidence conflicts.
- **Coordination:** authorized routes used, open blockers or decisions, and work that can continue. For publication, include the selected SHA, destination/ref, push result, independent remote readback when assigned, and pending hosted checks.

A worker reporting a blocker should identify the decision and impact immediately rather than waiting to fill every report field. Preserve unavailable/not-run checks explicitly. The orchestrator accepts a gate from evidence for the current revision, not from a reassuring completion message.
