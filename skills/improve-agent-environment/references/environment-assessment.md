# Environment assessment

Choose a representative change an unfamiliar contributor would make. Start at
the repository's documented entry point and follow the path to a verifiable
result. For a larger survey, sample distinct workflows such as fixing a bug,
adding a feature and verifying a release artifact. State what was sampled.

Use the following questions to locate friction. Investigate plausible causes
with concrete examples. Skip dimensions that do not affect the task.

| Dimension | What to inspect |
| --- | --- |
| Examples agents inherit | Compare the easiest example to find with the maintained implementation. Check callers, legacy patterns, suppressions, generated files and intentional compatibility code before labeling an example misleading. |
| Architecture and APIs | Trace a boundary from caller to implementation. Can an ordinary caller construct invalid state, skip required initialization or bypass a shared invariant? What behavior do other callers depend on? |
| Automated constraints | Compare types, lint, tests and CI with the team's stated rules. Which violations pass, which valid changes fail, and do the checks run on the relevant paths? |
| Discoverability | Starting with the user's vocabulary, locate the owning module, canonical example, domain terms and design decision. Identify where names, stale links or competing entry points send a contributor elsewhere. |
| Development tooling | Trace prerequisites, configuration, build, launch, fixtures, cleanup and recovery. Identify implicit machine state, manual steps and differences between local and CI commands. |
| Verification and observability | Can a contributor reach the exact behavior, reproduce the trigger, control inputs, inspect the outcome and compare revisions? Check whether the available evidence could pass while the feature is broken. |
| Instructions and skills | Compare applicable instructions at each directory with actual commands and available skills. Locate contradictions, duplication, obsolete restrictions and repeated procedures with no discoverable entry point. |
| Autonomy and collaboration | Trace a handoff through revision, acceptance criteria, permissions and evidence. Check whether parallel workers contend for ports, caches, data or artifacts, and whether a resumed task can recover progress. |

For each credible issue, look for counterevidence such as a supported wrapper,
a narrower instruction or a deliberate boundary. In a read-only review, use
available artifacts and non-mutating inspection. Describe a proposed experiment
if reproducing the issue would change state or require unavailable access.
