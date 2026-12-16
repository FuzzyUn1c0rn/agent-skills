# Reusable suites and results

Use Python 3.10+ and the standard library. Run the commands from this skill's
directory with absolute paths for external inputs. The helpers operate on data
and files. The coordinator runs the trials and evaluates their outputs.

## Prepare

Copy [the sample suite](../assets/suite.json) to a temporary directory and
adapt it. It illustrates simulated revision tests using fictional inputs.
Give each experiment a fresh ID. Use separate experiments for live and simulated
trials. The first variant is the baseline. One variant is valid for conformance.
Record the variant identities, test conditions, critical rules, budget and
rubric alongside the suite before dispatch. Use short distinct IDs.

Cases can include an optional `fixtures` array of file paths relative to the
suite directory. Use sanitized local files. Inspect them before sharing.
Give each worker just the case prompt and relevant fixture contents under
the intended conditions. Keep the suite and grading criteria private.
For requested reusable suites prefer `evals/<target>/suite.json` in the
project, with fixtures alongside it. Keep raw runs and private data outside Git.

```text
python -B scripts/validate_suite.py SUITE.json
python -B scripts/prepare_variant.py SOURCE NEW_DIRECTORY
python -B scripts/prepare_variant.py SOURCE --fingerprint
```

[Validate the suite](../scripts/validate_suite.py) before dispatch. Use
[prepare_variant.py](../scripts/prepare_variant.py) once per needed snapshot,
pointing at an inspected skill folder and a new destination in disposable
storage outside source and installed skill directories. Keep the skill's
original folder name under separate parent directories. The helper copies
the package, excluding Git internals and Python caches, and fingerprints
relative names and contents. Inspect any edits and fingerprint again.
A no-skill control needs no copy. Never replace the installed skill to test it.

## Record and compare

Keep one UTF-8 JSON object per line in a separate results file. For example,
a fictional judgment for the first case might look like this.

```json
{"experiment":"retrospective-simulation-01","case":"duplicate","variant":"original","repeat":1,"status":"pass","evidence":"run-01/report.md, finding 1","critical":[],"metrics":{"tool_calls":0,"tokens":310}}
```

Use one final row per case, variant and 1-based repetition. Record retry
history in the evidence. Include an evidence pointer or concrete rationale,
all critical violations as a list of strings, and optional nonnegative measured
metrics with consistent units. Omit unknown metrics. Use `pass` or `fail` for
a judged outcome, `blocked` for missing prerequisites and `invalid` for an
unusable trial. Leave unattempted runs absent. Never label a violation a pass.

```text
python -B scripts/summarize_results.py SUITE.json RESULTS.jsonl
```

[Summarize results](../scripts/summarize_results.py) only after checking that
each row matches its planned conditions. The summary distinguishes incomplete
coverage from failure and compares each candidate with the first variant on
the same case and repetition. Metric means use pairs where both passed and
both supplied the metric. Check for selection bias if pass rates differ.
Inspect raw evidence for every regression or critical incident. The helper
does not assign a verdict.
