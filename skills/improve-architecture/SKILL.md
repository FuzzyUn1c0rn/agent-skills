---
name: improve-architecture
description: >-
  Review software architecture, trace ownership and dependency problems, compare
  designs, assess architectural drift, or plan and implement structural changes.
  Use for decisions about module boundaries, shared contracts or migrations.
  Skip routine fixes and code walkthroughs unless they reopen such a decision.
---

# Improve Architecture

## Scope the decision

Follow the target repository's applicable instructions, including any local
rules about when to use architecture guidance, evidence and delivery. If they
name a project-specific guide or skill, follow the indicated source. Resolve
project paths in that repository. Use its terminology, architecture records
and subsystem documentation where available. With no design records, infer
the current structure from evidence and label any inferred intent.

Match the work to the request. Keep explanations, reviews, proposals and plans
read-only unless the user asks for an artifact or changes. When implementing,
follow the project's delivery workflow and preserve supported behavior outside
the requested change. A proposed design is not an accepted decision.

## Trace the system

Start with the outcome at risk, the affected consumers and the qualities that
matter most. Follow a representative operation from its real entry point to
its observable result. Identify who owns the data, who decides what should
happen and who carries it out. Check alternate paths such as first use, reset
or recovery that could bypass the apparent boundary.

- For a focused question, trace just the relevant callers and contracts.
- For a broader review, drift assessment or changes to an existing plan, use
  [architecture assessment](references/architecture-assessment.md). Identify
  which assumptions, milestones and checks still hold.
- When designing a boundary or refactoring, use [design principles](references/design-principles.md).
  Compare the cost of leaving the code alone with the smallest coherent change.
  Show how a realistic next change would affect callers, tests and owners.

## Research established approaches

Treat a decision as consequential when it materially affects shared contracts,
persisted data, trust, operational guarantees, performance budgets or the cost
of reversing course. Before recommending a consequential new direction or
reopening such a decision, use [research and trade-offs](references/research-and-tradeoffs.md).
Compare established approaches and seek independent challenge. Checking
conformance to an existing contract can usually be settled by local evidence.

## Plan and verify

- For migrations, milestone readiness reviews and implementation specs, use
  [migration and evolution](references/migration-and-evolution.md). Check
  compatibility and recovery before recommending advancement. In a spec,
  state the chosen design, module and interface owners, dependency rules,
  milestones, observable acceptance criteria and unresolved choices.
- For implementation, performance comparisons or checks that protect a
  boundary, use [verification and enforcement](references/verification-and-enforcement.md).
  Define evidence before editing. Verify through the interface consumers use.

## Deliver the result

Lead with the conclusion and its consequence. Keep a focused answer narrow.
For a broad review, give a short map of the system and prioritize findings
by impact and strength of evidence. Link specific files, callers, decisions or
measurements. Separate observations, inferences and open assumptions.
Recommend retaining the design when justified.

When ownership changes, show the current and proposed owners separately.
Use a compact Mermaid diagram or file layout when it makes a dependency or
sequence easier to inspect.
Explain trade-offs, what would change the recommendation and what remains
unverified. When recording an agreed decision, use the project's conventions
and preserve the reasons, alternatives and conditions for revisiting it.
