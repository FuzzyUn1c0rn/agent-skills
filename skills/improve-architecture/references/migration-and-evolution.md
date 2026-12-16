# Migration and evolution

Describe the transition from current to agreed behavior. For a small internal
refactor, a caller update and a compatibility check may suffice. Expand the
plan when consumers, stored data or deployment units change independently.

## Identify compatibility obligations

Inventory relevant consumers, including indirect readers, integrations, jobs
and older deployed versions. Check contracts beyond the type signature, such
as ordering, errors, defaults, durability and resource ownership. Distinguish
supported behavior from accidental reliance. Surface unresolved commitments.

## Design usable intermediate states

For each meaningful milestone identify the owner, readers and writers, the
contract they rely on, the observable check required to advance and the safe
response to failure. Prefer a representative end-to-end slice before expanding
adoption. Explain how the system remains usable while only some consumers
have moved.

For example, when evolving a stored format, establish which readers can
consume both formats before switching writers. Check old and new records,
mixed versions, interrupted backfills and retries where applicable. Name
the authoritative representation during coexistence and how divergence
would be detected and reconciled. Use adapters or switches only when they
reduce a specific transition risk.

## Establish the exit

Identify the last reversible step. Reverting code may leave data unreadable
or external effects intact. Specify recovery or a forward repair past that
point. Define evidence that old consumers are gone and that the replacement
meets its adoption criteria. Assign removal of obsolete paths, temporary
exceptions and migration switches to a concrete milestone. Update affected
guidance when the requested work changes an agreed boundary.
