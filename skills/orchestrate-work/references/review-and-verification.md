# Review and verification

## Identify what is under test

Agree on the observable results and failure cases before production begins.
For each claim link the criterion, intended consumer, baseline when needed,
candidate identity, verifier and evidence. Use the smallest reliable identifier,
such as a commit for a clean checkout, file digest for an export or a versioned
snapshot for a mutable document. Include dependencies that can change the result.

For a combined delivery, trace source through every material transformation
to the final application, rendered document or other consumed output. Give one
verifier ownership of exercising that complete path. Separate stage checks can
all pass while the final consumer still uses an older version.

## Challenge independently

- The reviewer inspects the actual construction and relevant changes. Seek
  concrete counterexamples, missing requirements, fragile assumptions and
  regressions. Report the trigger, observed or credible consequence, affected
  location and supporting evidence. Separate blockers from optional improvements.
- The verifier derives expected behavior from requirements and trustworthy
  observations. Exercise real entry points and inspect resulting state or
  output. Challenge happy paths with relevant boundaries, failure, interruption,
  recovery or repeat use. Explain what was challenged even on a clean pass.
- Both keep the candidate read-only, using isolated copies or disposable
  fixtures for interactions. Report assignment and candidate identity,
  environment, steps, expected and actual results, raw evidence and limits.
  For example, inspect the final exported document page by page for layout
  claims and follow the relevant links for navigation claims.

## Decide, repair and recheck

Inspect the actual artifacts and reproduce critical checks when warranted.
Use **passed**, **failed**, **blocked**, **not run** or **inapplicable** per
criterion. Justify inapplicability from scope. Missing tools or an inaccessible
environment leave a required check unresolved. If a later stage is the first
possible integration point, record that dependency and withhold the integrated
claim until tested. Do not defer checks required at the current stopping point.

Reject stale reports as sign-off. For a successor candidate, preserve a prior
result only with its original identity and a documented reason the change
cannot affect it. Always rerun checks required on a specific final artifact.
Resolve disputes using evidence. Seek fresh judgment where independence or
the expected behavior is disputed.

Return confirmed defects to the implementer. Identify each repaired candidate,
review the repair and rerun affected checks including downstream consumers.
If attempts repeat without new evidence, reassess the cause and approach.
Respect time, cost and retry limits. Never retry an uncertain external action
without checking for effects first. Report remaining blockers honestly.

Before delivery, reconcile independent verdicts across the complete requested
scope and the final candidate. Confirm actual publication separately. Provide
the user with representative evidence they can inspect and enough information
to repeat important checks.
