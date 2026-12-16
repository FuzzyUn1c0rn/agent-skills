# Designing boundaries

Start with the system's architectural style and the constraints that explain
it. Check what changes together and which decisions should vary independently.
Use these tests where they address the observed problem.

## Direction and ownership

Trace source dependencies, runtime calls and the types crossing a boundary.
They can point in different directions. Check that callers can express intent
without knowing implementation details and that infrastructure does not quietly
decide domain policy.

Where a policy should be independent of a provider, consider a contract owned
by the policy, implemented by an adapter and wired at the composition point.
Keep provider types outside that contract. Apply the
[Clean Architecture dependency rule](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html)
where it serves the design. In a data-oriented pipeline, for example, explicit
ownership of buffers and phase ordering may solve the problem without a
per-item interface.

## Does the module earn its place?

- **Caller knowledge.** Count the concepts a caller must coordinate, including
  order, flags, side effects, errors and resource lifetime. A small method
  count can hide a complicated protocol. Prefer a cohesive interface that
  absorbs real complexity. See [Ousterhout on deep modules](https://se-radio.net/2022/07/episode-520-john-ousterhout-on-a-philosophy-of-software-design/).
- **Deletion test.** Imagine removing the module. Which decisions disappear
  and which spread to the callers? Check whether even a thin wrapper protects
  compatibility, an invariant or an ownership boundary. One implementation
  can justify that role. See [codebase design principles](https://github.com/mattpocock/skills/blob/main/skills/engineering/codebase-design/SKILL.md#principles).
- **Duplication.** Compare semantics, timing, failure handling and reasons
  to change. Two similar calculations may implement independently evolving
  policies. Extract the shared decision only if it should stay shared.
- **Next change.** Trace a plausible requirement before and after the proposal.
  Name affected modules, callers and tests. Then change an implementation
  detail instead. Show where each change stops and what new coordination,
  indirection or runtime cost the boundary introduces.
