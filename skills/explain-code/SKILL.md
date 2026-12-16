---
name: explain-code
description: >-
  Explain existing code through concrete examples and source-grounded walkthroughs.
  Use when the user wants to understand a function, feature or system, trace
  control or data flow, or understand the assumptions, correctness and security
  implications of its behavior.
---

# Explain Code

Lead with the answer in the user's terms. Explain what the code does, where
the behavior starts and why the result matters to the caller. Match the depth
to the question and the reader's familiarity. For a small expression, a short
example and the decisive language rule may suffice. For a system, give a
compact map of responsibilities before following one operation across them.
Keep an explanation read-only unless the user also requests changes.

## Walk through a real path

Read enough of the implementation, callers and dependencies to explain the
requested behavior. Link claims to relevant files and lines. For a supplied
snippet, anchor the explanation to its identifiers and state what remains
outside the excerpt. Separate documented intent from plausible design rationale.
Explain a trade-off only when it helps the reader understand the implementation.

Follow one representative input or event through to its observable outcome.
Use concrete values, preferably the user's example. Explain **control flow**
through the calls, branches and ordering that decide what runs. Explain
**data flow** by tracking important values, transformations, state changes
and destinations. Include effects that outlive the return value. When a
second case clarifies a boundary, change one input and show where paths diverge.

Use a short analogy if it helps. When a diagram clarifies relationships, follow
[visual explanations](references/visual-explanations.md). Default to fenced
`mermaid` with real code identifiers unless the user requests another format.
Keep line-by-line calculations in the walkthrough.

## Explain guarantees and limits

Identify the assumptions the result depends on and where each important
invariant is enforced. Distinguish observed execution from source-based
predictions. State when configuration, inputs or missing context could change
the answer.

- For edge cases, stateful behavior, concurrency or failure paths, use
  [behavior and correctness](references/behavior-and-correctness.md).
- Consider security implications as part of the walkthrough. When identity,
  permissions, sensitive data or trust boundaries matter, use
  [security considerations](references/security-considerations.md) to explain
  the relevant controls, what they guarantee and their limits.

Call out surprising branches and common gotchas that affect the example.
Tie each material concern to its source, trigger and observable consequence.
Explain relevant protections and distinguish confirmed defects from conditional
risks, valid surprises and deliberate trade-offs. Name the missing evidence
when it would change the conclusion. Omit speculative findings and unrelated
checklists. A straightforward explanation can end with the result.
