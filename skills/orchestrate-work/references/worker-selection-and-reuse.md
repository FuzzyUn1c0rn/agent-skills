# Worker selection and reuse

Decide separately for each responsibility. Start with the live roster and
assignment history. Match the next task to expertise, relevant context,
availability, independence, tools and required model capability. A ticket
boundary alone gives little information about whether a fresh start helps.

- **Reuse** the implementer for related changes or repairs, the reviewer for
  a corrected finding and the verifier for a repeatable comparison when each
  remains suitable. Return to an earlier worker when its subject recurs.
- **Start fresh** for unrelated work, stale assumptions that would distort
  judgment, a missing worker or a material capability mismatch. Reassess
  repeated stalls against evidence before changing workers. A missing fixture
  or unavailable tool may require an environment fix instead.
- **Supplement** a capable worker when a bounded specialist check or independent
  second opinion covers the gap. For a disputed interpretation, choose someone
  uninvolved in forming it. Consider fresh challenge at a risky integration
  point or after repeated missed defects.

Preserve independence across assignments. Check who actually created or
changed the work, including earlier components of an integrated candidate.
An author cannot independently sign off their own contribution by switching
roles. Changing the model alone cannot remove inherited assumptions.

For example, after a model refinement, reuse the artist for a material repair
and the visual verifier for matched views. For a new importer, assess code
expertise separately. A software reviewer may be needed even if the existing
verifier can still inspect the result in the application.

## Model and effort

Apply the available `$select-subagent-model` skill to the actual assignment,
including worker naming and supported settings. Respect user choices and
budget. If unavailable, check the runtime catalog and choose a supported
configuration for the required judgment and tools. Avoid duplicating a fixed
model table here.

Compare a suitable existing worker's retained knowledge with the benefit of
starting fresh. A follow-up retains the worker's configuration. When a
different model or effort is necessary, create a suitable replacement or
supplement and provide a focused handoff. For fresh workers use a clean
context, with `fork_turns: "none"` where supported. Record important reuse or
replacement decisions briefly. Routine follow-ups need no selection essay.
