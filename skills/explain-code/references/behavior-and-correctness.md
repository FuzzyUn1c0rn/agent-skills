# Behavior and correctness

## Find the rule behind the result

State the relevant contract in plain language. An assumption is something the
code relies on. An invariant is a property that must remain true at particular
points. Identify the owner and the evidence for each material guarantee.

| Evidence | What it establishes |
| --- | --- |
| A check, type constraint or transaction on the explained path | The specific property it enforces, within its actual scope |
| A specification, comment or interface contract | The intended behavior or obligation |
| A caller convention or naming pattern | A plausible assumption to qualify |
| A test or runtime observation | What happened for those inputs and conditions |

Show how language or framework semantics affect the example. Consider indexing
boundaries, missing versus empty values, coercion, aliasing, lazy evaluation,
serialization or callback timing only where they change the result.

For example, a zero-based list with ten items has a final index of nine.
A loop reaching index ten is explainable from its bounds. Whether it raises,
returns a sentinel or produces an incorrect result depends on the collection
and how the caller handles the value.

## Follow effects beyond the return

For stateful code, identify which component owns each transition. Distinguish
an in-memory change from a committed write and a scheduled task from completed
work. Follow relevant events, caches, files and external effects to the point
the consumer can observe them.

For asynchronous work, separate guaranteed ordering from one possible sequence.
For example, distinguish a call to enqueue an event, acknowledgment by the
queue, execution by a worker and a completed write. Arguments passed to the
producer establish only what was supplied. Explain any observable changes
to the payload and which failures can reach the original caller.
When failure matters, stop the example at the relevant operation. Explain
what already happened, which effects roll back, how errors reach the caller
and who handles cancellation, retries, recovery and cleanup.

## Calibrate the conclusion

Call a defect confirmed when established behavior contradicts a supported
requirement under a demonstrated or logically established condition. State
whether that conclusion comes from source reasoning or execution. A possible
failure needs its unresolved precondition. Explain a surprising but valid
outcome using the contract. Where intent is unknown, describe the effect and
leave the rationale open.
