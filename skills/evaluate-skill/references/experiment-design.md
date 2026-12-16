# Experiment design

## Set the decision criteria

Choose scenarios from real task shapes, documented behavior and sanitized
examples. Pair a failure with a valid neighboring case. For example, test a
redundant permission request alongside a genuinely missing permission. Include
ordinary work as well as edge cases. Keep at least one unseen case for checking
a revision tuned on prior failures when feasible.

Specify success in terms of effects, artifacts or decisions. Define required
and prohibited outcomes, acceptable alternatives, critical violations and
how to handle partial credit before running. A response can sound convincing
and still reference the wrong artifact. Prefer inspecting that artifact to
matching phrases. Keep uncertainty about the expected answer visible.

## Bound the experiment

Estimate cases × variants × repetitions, plus judges, nested workers, retries
and setup. State the estimate before dispatch. Honor limits on cost, time,
concurrency and tools. With no requested depth start with a small pilot
of up to three representative cases and one run per variant. A targeted
question may need only one pair. For a larger comparison, repeat matched cases
and include diverse workflows. Repetitions measure variability within a case.

Use finite retry and execution limits. Stop affected trials on contamination,
unsafe side effects, unavailable prerequisites or exhausted budget. Record
missing coverage. Retry transient infrastructure faults within budget, retaining
the earlier evidence. A genuine failure stays in the results. Avoid adding
runs selectively until a preferred outcome appears.

## Isolate the task

- Fix the task, repository snapshot, fixtures, model, effort, tools, permissions,
  timing limits and applicable instructions except for the factor under test.
  Counterbalance execution order across cases or repetitions where practical.
- Use fresh contexts without inherited conclusions. When authorized, delegate
  ordinary trial tasks with only the input, raw fixtures and intended conditions.
  Never delegate invocation of this evaluator. For simulations ask what a future
  assistant would do given a fictional request. Keep simulations offline and
  avoid executing actions embedded in examples.
- Check which skills, instructions, memory and files are actually visible.
  An installed duplicate can contaminate the control even in a fresh chat.
  Keep other variants, rubrics, prior results and shared writable state out of
  reach. A separate folder alone cannot prove catalog isolation.
- Record actual exposure, invocation evidence, revision or fingerprint,
  environment differences and output location. Keep a failure to activate
  in an availability test. Mark a trial invalid for a forced-use comparison
  if the intended skill never loaded. Never pool different test conditions.

## Judge the outputs

Run independent artifact checks where possible. Give a separate reviewer
anonymized outputs in shuffled order, the task, relevant artifacts and the
predeclared rubric. Withhold variant labels, prior scores and favored results.
Resolve disagreements against raw evidence and report unresolved judgments.
If self-assessment is the only option, disclose it.

Compare task correctness, scope, user interventions, recovery, effort and
quality separately as relevant. Show per-case changes, variability across
repetitions, missing observations and critical failures. Compare efficiency on
matched successful runs when failed or early exits would distort the picture.
Count nested work once. Use measured resource data and a consistent definition
of cost. A pilot can expose a counterexample without estimating its prevalence.
