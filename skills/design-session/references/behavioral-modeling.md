# Model behavior

Walk through the ordinary case in the actor's terms. Identify the trigger,
conditions, choices, state owner, effects and visible outcome. For interactive
experiences, consider what the participant can perceive, learn, anticipate
and recover from. Check whether feedback or incentives encourage behavior
that undermines the intended experience.

## Stress a rule at the moment it matters

Choose a boundary with two plausible outcomes. Change one condition and follow
the consequences. Useful probes include repetition, interruption, concurrent
actions, missing resources, loss of access and transfer of control. Ask only
about cases whose answers change the design.

Suppose a player earns a reward just before a checkpoint and then retries.
Keeping the reward may make retrying profitable if the pickup also returns.
Resetting it may contradict the success message. Decide when earning becomes
final, what persists and how the player can tell. Then test a second retry.

The same reasoning applies to a job that completes just before its caller
times out. Distinguish what actually happened from what the caller knows.
Determine how a retry discovers the previous result and which effects may
repeat before selecting a technical mechanism.

## Make rules testable

For a complex lifecycle, sketch a small transition table or Mermaid state
diagram. Show the prior state, event, permitted actor, next state and observable
effects. Mark uncertain transitions as open. Check invalid actions and terminal
states as well as successful paths.

State invariants in plain language and try to break each with a short sequence.
For example, if a reward can be granted only once per run, try a retry followed
by a reconnect. Carry resolved cases into acceptance checks. Keep timing,
presentation and tuning values provisional unless changing them would break
a guarantee or alter a consequential experience.
