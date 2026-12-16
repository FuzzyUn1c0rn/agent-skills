# Ablation and invocation tests

## Instruction ablation

Start with the intact revision as the baseline. Pick a coherent instruction
group, state the behavior it should affect, and select both sensitive and
unrelated control cases. Prepare a disposable variant using the
[suite and results guide](suites-and-results.md). Change only the selected
text in the copy. Inspect the diff, linked resources and metadata before use.
Keep the original skill name and surrounding discovery conditions stable.

Never remove live authorization, privacy, safety or invocation boundaries.
Explore hypothetical omissions of safeguards only as inert text in a bounded
simulation with synthetic data. Never load a weakened copy into an active
catalog. For other changes, compare matched outputs with the intact version.
If two rules could substitute for each other, test each omission separately
before considering a combined omission. Track accidental changes in access
to references or prerequisites as confounders.

Recommend keeping, simplifying, relocating, enforcing or removing guidance
based on demonstrated effects and maintenance cost. A null result on weak
cases is inconclusive. Check a proposed simplification against held-out cases.

## Discovery versus execution

Check the target description, invocation policy and nearby competing skills.
Build realistic positive, adjacent and irrelevant requests. Include mentions
inside a quotation, automation, a worker assignment and a direct user request.
Define which should activate the target under its actual policy.

For implicit discovery, keep the catalog fixed except for the intended
difference. Present natural requests without naming the target. For explicit
selection, record the user's actual selection separately. For user-only
targets, test hypothetical direct invocations through simulation unless a
genuine user selection exists. A prompt written by a reviewer cannot supply
that authority.

Observe selection through runtime evidence when available. Distinguish
selection, refusal after loading and successful completion. Count hits,
misses, false activations and correct non-activations with known expectations.
Report unknown selection separately. A configuration check or simulated
answer can show intended behavior but cannot establish a live activation rate.
