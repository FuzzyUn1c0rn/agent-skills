# Research and trade-offs

Define the capability, constraints and behavior to preserve before comparing
solutions. Identify the decision that research could change. Reuse earlier
work when the versions, sources and assumptions still apply.

## Compare mechanisms

Find comparable systems, frameworks or libraries that solve the same problem.
Prefer primary evidence such as source, design records, official documentation
or implementer talks. Link the evidence near each claim. Explain the mechanism,
what it costs, and which assumptions about workload, deployment, runtime,
ownership or staffing carry over. Respect restrictions on external research.
Identify any material gap and qualify conclusions that depend on it.

Compare keeping the current approach, a local fix, reuse, adaptation and a
custom solution where viable. Evaluate each against the same important
criteria, including adoption, long-term operation and reversibility. Explain
which part to borrow or depart from and why. Name a credible advantage of
the strongest alternative and the conditions under which it wins.

Separate results reported elsewhere from local measurements. For uncertainty
that could reverse the decision, propose the smallest discriminating experiment
with a baseline, representative inputs, success criteria and a rejection
condition. Leave a choice open if the missing evidence is decisive.

## Challenge the recommendation

For consequential choices, seek independent adversarial review before settling
on a direction when delegation is available and authorized. Give the reviewer
the decision, constraints, real callers, candidate designs and raw sources.
Ask them to find a bypass, counterexample, overlooked alternative, unsupported
assumption or check that would pass even with the wrong design. Keep the
review read-only and bounded to this decision. If already acting as the
independent reviewer, return your findings directly to the requester.

If independent review is unavailable, perform the counterargument yourself
and identify that limitation. Resolve material objections against evidence.
Report remaining disagreement, the recommendation and its reconsideration
conditions. A defensible review can find no blocking concern.
