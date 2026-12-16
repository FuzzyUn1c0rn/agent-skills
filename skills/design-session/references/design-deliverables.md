# Design deliverables

Match the output to the audience and requested level of detail. Use project
terminology and relevant documentation or tracker conventions. Keep concise
sessions conversational. Omit empty sections.

## Resume or hand off

Capture the objective, decisions and reasons, important exclusions, provisional
defaults, deferred ideas and remaining uncertainties. Distinguish user agreement
from an agent's recommendation or delegated choice. Note superseded decisions
only when they explain a reversal or prevent stale work. If paused, identify
the next consequential decision and why it matters.

On resumption, use the latest correction for each affected choice. If sources
conflict and the intended behavior is unclear, surface the consequential
difference. Avoid restarting discovery or asking for blanket reconfirmation.

## Document or specify

For a design document, explain the problem, intended outcome, actors, scope,
workflows, rules, significant constraints and trade-offs. Include diagrams
where they clarify interactions or state. Preserve open decisions separately.

For a specification or ticket, attach observable checks to each material
requirement. Include a normal case and a meaningful boundary where relevant.
Describe the starting conditions, action, expected effect and how the consumer
can verify it. Identify any unresolved choice that prevents implementation.
Keep proposed technical mechanisms and implementation milestones separate
unless agreed or requested.

## Distinguish three kinds of evidence

For example, consider automatic saving.

- **Acceptance** checks agreed behavior. Interrupt a save and verify that the
  previous valid checkpoint remains recoverable.
- **Validation** checks whether the design solves the problem. Observe whether
  someone can resume interrupted work without help.
- **Success** assesses the intended benefit over time. Compare lost work per
  interruption with the prior experience under similar conditions.

Use only the evidence the decision needs. Distinguish checks to perform from
results already observed. Leave a threshold open when agreeing it needs data.
