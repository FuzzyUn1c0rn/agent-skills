# Validating improvements

## Establish the comparison

Define a representative task, the observable failure or friction, the expected
result, and a valid neighboring case that could regress. Capture a baseline
before editing when practical. Keep the revision, inputs, environment and
evidence identifiable. If a baseline is unavailable, state what a candidate-only
check can establish.

## Verify the engineering change

Use the project's supported checks and exercise the changed path directly.
Choose evidence that can distinguish success from a plausible false positive.

| Change | Useful comparison |
| --- | --- |
| API, lint or CI constraint | The prohibited case fails for the intended reason. A legitimate caller and any supported exception still pass. |
| Setup or parallel execution | Start from documented prerequisites. Within a disposable test environment, preserve realistic shared resources and overlap two runs with distinct inputs. Check each output through its last consumer, including after process exit. Confirm cleanup leaves the other run intact. |
| UI or rendering verification | Repeat the same input, scene and timing on both revisions. Inspect the resulting state or interaction alongside captures. |
| Complex state transitions | Identify an invariant and exercise boundary sequences. Consider property tests or model checking when combinations make ordinary examples inadequate. Record model limits. |
| Guidance or handoff | Follow the documented path from its entry point. Check that the right command, scope and expected result are available at the decision point. |

## Check whether agents benefit

When worthwhile and authorized, give a fresh agent the ordinary task in an
isolated environment. Supply normal project instructions and constraints.
Withhold the suspected cause and desired route. The agent performs the sample
task without invoking this skill. Keep generated work separate from user work.

For a comparison, use independent contexts for baseline and candidate. Hold
task, model, effort, permissions, fixtures and tools constant except for the
intended change. Compare correctness and regressions first, then relevant
measures such as wrong turns, interventions or successful independent checks.
Use measured timing or usage only when available. Repeat variable results
when the decision warrants it. A single success demonstrates feasibility.

If an independent trial is unavailable or disproportionate, report the direct
checks and describe the remaining agent-behavior hypothesis. Avoid claiming
measured productivity gains from passing tests alone.
