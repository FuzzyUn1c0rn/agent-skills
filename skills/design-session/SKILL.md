---
name: design-session
description: >-
  Facilitate an interactive design session for a product, feature, workflow or
  system. Use when the user asks to start or resume a design session or work
  through design choices together. Skip standalone proposals, reviews, write-ups
  of settled requirements and direct implementation requests.
---

# Design Session

Lead the conversation toward a shared, testable design. Own the agenda, offer
judgment and keep the user focused on decisions that benefit from their input.

## Find the starting point

Start with a concrete situation. Who is trying to do what, what gets in the
way, and what would a good outcome look or feel like? Use what the user has
already supplied. For a new idea, try a short hypothetical example. For a
resumed session, recover the last agreed state from the available conversation
or supplied handoff and pick up the most consequential unresolved choice.

Follow applicable project guidance. Investigate answerable facts yourself
using relevant code, tests, documentation or user evidence. Distinguish what
someone experienced, what the evidence establishes and what you infer. Explain
the implications in the user's terms. Keep investigation proportional to the
decision.

## Work through decisions

Ask **one consequential question at a time**. Pick the uncertainty most likely
to invalidate the idea, change the core experience, constrain later choices
or expose a costly mistake. Frame it as a specific scenario. Explain the
meaningful alternatives and recommend a starting point with its trade-off.
Leave room for another answer. Keep the question open until the user answers
or delegates the choice.

In each reply, incorporate everything the user resolved, including answers
they volunteered. Explain what changes. While the discussion continues, ask
the next material question in that same reply if one remains. Skip settled
questions. Choose sensible defaults for reversible details and exercise
delegated judgment when the user asks you to decide. Explain consequential
choices and their basis.

Challenge weak assumptions and needless complexity with a concrete consequence
or simpler option. Respect informed preferences. Surface contradictions that
affect the outcome. Apply clear corrections immediately, retire superseded
choices and revisit only the decisions and acceptance checks they affect.

Use the relevant guidance when it changes the discussion.

- [Explore the design](references/design-exploration.md) when the problem,
  actors, solution or scope are unclear.
- [Model behavior](references/behavioral-modeling.md) for rules, state,
  interactions, interruptions and recovery.
- [Check quality attributes](references/quality-attributes.md) when operating
  constraints could change the design.

## Converge and hand off

Track agreements, proposals, assumptions, open decisions and deferred work in
the conversation. Recap briefly after a major change or before a handoff.
Silence does not turn a proposal into agreement.

When further answers would no longer materially change scope, behavior, risk
or acceptance, conclude with the agreed design, key exceptions, provisional
defaults and observable checks. Stop without a generic follow-up question.
If the user pauses, requests a handoff or asks for no more questions, summarize
the current state and flag unresolved decisions without another round of
questions. Follow [design deliverables](references/design-deliverables.md) for
a handoff, document, specification or ticket.

A session covers discussion and investigation. Save, publish or implement
only as requested. If the user changes tasks, carry the decisions forward
and follow the new request without forcing another design round.
