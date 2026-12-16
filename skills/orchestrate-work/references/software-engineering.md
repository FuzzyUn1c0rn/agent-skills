# Software engineering

## Establish one delivery workflow

Read the relevant specification and project instructions. Determine the
intended checkout, branch, base, candidate, test environment and delivery
target. Preserve unrelated edits and required uncommitted inputs. For resumed
work confirm the worktree and any existing review request match this task.
Use dedicated worktrees where required or helpful. Avoid resetting user work.

Resolve publication order once using the current user instructions, applicable
project workflow and existing permissions. When possible, review and verify
locally before publication. If an authorized remote branch or build is needed
for a hosted check, publish only the required candidate to the intended target
and verify its identity. An early push is provisional. Do not infer permission
to open a PR, merge or close a ticket. Never run two competing delivery
procedures or duplicate an existing PR.

## Divide checks by the behavior exercised

- Implementers own source changes, supporting tests and local unit or component
  checks. Identify the exact revision and any additional build inputs.
- Reviewers trace real callers, contracts and failure paths. Inspect the diff,
  dependencies and whether tests could pass with the reported defect intact.
- Independent verifiers own end-to-end execution and sign-off. Use a unit-only
  selection for the implementer or route mixed suites to the verifier. Automated
  end-to-end tests count when they actually exercise the required path.

Launch the correct build. For UI work, perform the interaction in the intended
client, inspect the resulting state and capture relevant views. For a CLI, run
the executable and inspect its output and side effects. For a service, exercise
its public interface and verify the resulting consumer-visible or persisted
state in an authorized environment. A mocked boundary cannot establish what
happened beyond it.

For a reported regression, reproduce the trigger on the baseline where feasible
and repeat it on the candidate. For performance claims, compare equivalent
workloads and outputs with settings, units, sample counts and variation.
Reconcile the tested build, final revision, applicable CI results and remote
state before reporting completion.
