# Subagent coordination and worker briefs

Read this when starting or resuming a run or preparing worker messages. The invoking chat coordinates the implementer, reviewer, and verifier. The verifier coordinates its own children. Use the collaboration actions exposed by the active Codex runtime. The action names below refer to the `collaboration` tools.

## Runtime and worktrees

- Check support for spawning, model and effort selection, follow-up turns, and delegation from the verifier. On multi-agent V1, the verifier needs an effective `agents.max_depth` of at least `2`. V2 ignores that setting. See the [Codex configuration schema](https://github.com/openai/codex/blob/main/codex-rs/core/config.schema.json). Account for the three worker roles when scheduling children within the active runtime's capacity. Report missing required capabilities to the orchestrator and continue work that can proceed. Get authorization before changing client settings.
- Create or verify the feature worktree with Git from the intended repository, for example `git worktree add -b <branch> <feature-path> <approved-base>` when starting a new branch. Pass the absolute checkout path in each brief. Subagents can start in the orchestrator's directory. Have them confirm the assigned path, branch, and revision before operating and set the working directory explicitly on commands and tools that use it. Preserve tracked and untracked PoC changes in the source checkout and coordinate any needed transfer with the implementer.
- Give the reviewer and verifier isolated checkouts or copies at the exact candidate revision with the agreed baseline available. Use a detached Git worktree when a local checkout is needed. Only the implementer changes feature code or writes to the feature branch. Place verification artifacts and logs outside the feature worktree.
- Spawn each role with `spawn_agent`, a stable task name, and explicit model and reasoning effort. With the `collaboration` tools, set `fork_turns: "none"` for these overrides. Use clean briefs for independent review and verification. Include the specification, applicable instructions, scope and exclusions, worktree or validation paths, branch and revision when known, assigned role and model, authorized resources and actions, and reporting requirements. Pass raw artifacts and requirements for independent judgment.
- Begin with an assignment to read instructions, confirm available tools and paths, and return readiness or blockers. The verifier checks its ability to spawn children as part of readiness. Assign feature edits and verification explicitly after setup. If native collaboration tools are unavailable, surface the blocker in the orchestrator chat.

## Messaging and monitoring

- Record the resolved agent identities from spawn or `list_agents`. Workers return a report at the end of each assignment so they can become idle at the gate. Dispatch the next assignment or repair with `followup_task`, which starts or resumes the worker. Use `send_message` for updates and prompt blocker reports during active work. Each assignment identifies its milestone, candidate and baseline when known, authorized actions, and stopping point.
- The orchestrator relays review and verification findings to the implementer and sends successor SHAs back to the relevant workers. Each verification subagent reports to the verifier. The verifier checks those reports and sends evidence and blockers to the orchestrator. Human approvals go through the orchestrator with the affected action and candidate or target.
- Process delivered worker reports and completion notices. Use bounded `wait_agent` waits for updates and `list_agents` for status when needed. Treat message delivery, agent status, and a verdict as separate evidence. Before accepting a report, check the assignment, candidate and baseline, and any artifact identity against the current gate. Preserve the reports and supporting artifacts in the coordination record.
- Reuse available role agents across milestones and repairs. On resume, reconcile the recorded assignments and SHAs with Git and the live roster. If a needed role no longer exists, recreate it with the original role settings and an evidence-based handoff for the current gate. Check for outstanding work before reassigning mutable resources. The verifier collects its children's reports and finishes their work and cleanup before returning its verdict.

## Implementer brief

Adapt the brief to the approved run and include the applicable user authorization.

> Implement the assigned milestone in the feature worktree and branch. Own the feature code, supporting tests, milestone commits, pushes, and repairs. Run the assigned unit and component checks. The independent adversarial verifier owns end-to-end execution and sign-off, including any mixed suite containing end-to-end tests. Report the exact candidate and baseline SHAs, remote push confirmation, changed behavior, check results, artifact identity, risks, and acceptance coverage. Report blockers promptly to the orchestrator and return at the current gate. Wait for explicit follow-up before beginning the next milestone. Leave PR creation to the orchestrator at final delivery and keep implementation with the designated implementer.

The handoff includes the canonical specification, repository instructions, current acceptance criteria, base and feature paths, preserved PoC material, authorized test resources, and any prior findings and decisions.

## Adversarial code reviewer brief

> Independently review the exact candidate against the assigned milestone and full specification constraints. Start with the hypothesis that the code is broken and actively look for counterexamples, including incorrect behavior, regressions, state or concurrency failures, missing requirements, misleading results, and tests that miss the real failure. Inspect raw source and diffs and derive expected behavior independently. You may run appropriate non-end-to-end checks to investigate a finding. Keep the review read-only with respect to product code. Report reproducible findings to the orchestrator with severity, file and line, criterion, trigger, impact, and evidence. Distinguish blockers from optional improvements. A clean review can pass when supported by evidence. State the reviewed commit, coverage, and limits in your verdict.

The handoff includes baseline and candidate SHAs, requirements, repository instructions, validation path, and prior findings for targeted re-review.

## Adversarial end-to-end verifier brief

> Independently try to break the feature through its actual interfaces and complete workflows. Own all applicable end-to-end verification, including UI, API, CLI, transports, and system interactions. Start from the hypothesis that the feature is broken and seek counterexamples with independent oracles and target-side observations. Challenge normal and failure behavior, boundary conditions, retries, stale state, races, cancellation, and recovery where relevant to the specification. Exercise the required interactions on the exact candidate or build and report expected versus observed outcomes and evidence for each criterion.
>
> Spawn your own adversarial verification subagents for meaningful checks that can run independently in parallel, regardless of size. Use `gpt-6.1-terra` with `high` effort and fresh context unless the user explicitly overrides the child settings. Give each child its acceptance criteria, exact revision and artifact, independent test resources, authorized actions, cleanup responsibilities, and expected-versus-observed reporting requirements. Check capacity and keep any checks on shared mutable resources serial. If nesting fails, report the actual tool limitation to the orchestrator and continue independent authorized checks. Collect and scrutinize each child's evidence. You own the combined verdict, cleanup coordination, and reporting to the orchestrator. Route product findings to the implementer through the orchestrator.

The handoff includes acceptance scenarios, actual app and target access, approved test boundaries, exact candidate and build identity, resource ownership, setup and cleanup instructions, and previous evidence for reruns. Report an unavailable required UI or environment as a blocker.

## Worker reports

Use a concise report with enough evidence for the orchestrator to assess the gate:

- Identify the role, milestone, baseline and candidate SHAs, branch and worktree, and relevant build or artifact.
- State the outcome and list criteria covered and outstanding. Use candidate ready, pass, rework, or blocked.
- Provide test commands and results, source references, reproduction steps, expected and observed behavior, and supporting logs, traces, or UI observations as appropriate. Identify observations that challenge the claimed behavior.
- For findings, report severity, criterion, trigger, impact, evidence, and proposed correction. Label optional suggestions.
- For delegated verification, report child assignments and identities, the frozen revision, isolated resources, and unresolved evidence conflicts.
- Report push confirmation for implementation, any blocker or decision needed, and the next action.

A worker reporting a blocker should identify the decision and impact immediately. Record unavailable and unrun checks explicitly. Accept a gate based on evidence for the current revision.
