# Autonomy and continuation

## Establish the boundary

Translate the user's words into the next eligible assignment and the point
where control returns to them. State the interpretation briefly. Resolve
routine sequencing yourself. Ask only if materially different interpretations
remain, such as which of two active milestones the user wants finished.

| Instruction | Dispatch limit |
| --- | --- |
| “Do the next subtask and stop.” | Finish one eligible subtask, including its checks. Leave its successor undispatched. |
| “Through milestone 3.” | Complete the authorized dependencies and tasks up to and including milestone 3. |
| “Finish the specification.” | Follow dependency order through the agreed scope, including integrated verification. Exclude new backlog items. |
| “Continue.” | Resume the interrupted scope. At a completed checkpoint with no further range specified, take only the next unambiguous unit in the same plan. |
| “Don't push yet.” | Suspend publication, including queued pushes. Continue authorized local work. |

Separate advancing, committing, exporting, pushing, publishing an asset,
opening or updating a PR, merging and closing a ticket. Establish who can do
each applicable action, when, to which target and for which version. Reuse
valid authorization. Recheck the latest limits immediately before acting.
Keep publication with one designated owner. Never equate technical acceptance
with a user's reserved product or artistic approval.

## Change course

Freeze affected dispatches first. For an immediate stop, interrupt affected
workers and cancel pending actions where supported. For a narrower stopping
point, redirect or interrupt only work outside it. Account for nested workers,
running commands, queued jobs and pending approvals. An interruption request
alone does not confirm that an operation stopped.

Check actual files, live application state and external effects. Identify
finished, partial, outstanding and uncertain actions. Report any operation
that could not be stopped. Preserve edits and evidence. Avoid destructive
rollback or restarting work just to reach a clean checkpoint.

Isolate partial work outside the narrowed scope from the candidate under
review. Check the actual contents and dependencies of the remaining unit.
If separation would discard work or leave an incomplete deliverable, report
the overlap and withhold acceptance until it is resolved.

## Resume safely

For long runs keep a compact, durable handoff in the project's designated
location or authorized local storage outside tracked deliverables. If storage
is unavailable, include a resumable summary in chat. Record only what a
successor needs, excluding secrets.

- Objective, source revision, decisions, exclusions, dependencies, current
  stop, publication permissions and next eligible work.
- Worker IDs, roles, settings, useful context, current assignments and
  ownership of files, sessions, resources and pending operations.
- Candidate and baseline identities, paths, findings, verdicts, evidence
  locations, outstanding checks and actual publication state.

On continuation compare the record with current instructions, live workers,
workspace, actual artifacts and any relevant remote state. Reconcile drift
before resending work. Check whether a previous action already succeeded
before retrying it. Replace unavailable workers only after checking for
unfinished writes or external operations. A saved record cannot start a run
or renew expired authority.
