# Collecting evidence

Apply the user's source limits to every lookup. For a review restricted to
supplied material, trace links only within that material. Report missing
descendants as gaps without searching other sources.

## Select the runs

- For the current conversation, use visible turns and known IDs first. For a
  specified thread, read it directly. Avoid listing unrelated history.
- For a workspace or multi-run review, use Codex desktop `list_threads` in
  `history` mode when available. Page with the returned cursor. Check archived
  results separately if in scope. Filter metadata by host, workspace and date
  before reading bodies. Confirm a worktree belongs to the target repository
  before grouping it. Use event times for activity in a date window, since a
  thread can start earlier or continue later. State the time zone.
- For a skill review, establish actual use through invocation or execution
  evidence. Exclude catalog entries, quoted examples and discussions of the
  skill itself. For a targeted question, include comparable opportunities where
  the suspected problem did not occur.
- If sampling is necessary, describe the selection and how much remains
  unexamined. Include routine successes as well as visibly troubled runs.

## Follow the evidence

Use `read_thread` with the thread ID and corresponding host when available.
Start with turns and limited output. Follow both turn and item pagination
using the returned cursors. Request `includeOutputs` and increase
`maxOutputCharsPerItem` selectively for disputed commands, results and
handoffs. Check for truncation before concluding that a step was omitted.

Follow explicit spawn results, parent IDs and recorded handoffs recursively.
Keep a visited set keyed by host and thread ID. Track the assignment, return
message and any follow-up for reused workers. Distinguish a separate chat
handoff from a native child. Similar titles, roles or timing alone cannot
establish lineage. Record unavailable links and distinguish a parent's account
from a child's own actions.

If tools lack the needed detail, use in-scope exports or accessible local
session logs. For a known Codex ID, look for a matching rollout filename under
`$CODEX_HOME/sessions` or `~/.codex/sessions` when unset. Confirm identity
from metadata. Read structured events selectively, matching calls to results
by ID. Retain only relevant user and assistant messages, actions, results and
event metadata. Skip private reasoning, encrypted content and unrelated payloads.
Never replay logged commands. If no usable evidence is accessible, ask for
the specific missing transcript or identifier.

## Count fairly

Count a parent summary, forwarded worker message and original tool error as
one incident when they refer to the same event. Also account for inherited
history, forks, retries and summaries after context compression. Use distinct
root runs and relevant opportunities as denominators. For example, two missed
handoffs in one of four runs with delegation affected one of four runs.

Use measured times, token counts or costs only when the source supports the
metric. Parallel durations overlap, usage snapshots may be cumulative, and
time between messages may include waiting for the user. Report a concrete
proxy such as repeated calls when the actual cost is unknown.
