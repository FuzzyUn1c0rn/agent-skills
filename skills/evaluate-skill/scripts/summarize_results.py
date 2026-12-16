"""Summarize measured trials with matched comparisons against the first variant."""

import argparse
import json
import math
from collections import Counter
from pathlib import Path
from statistics import mean

from validate_suite import check_strings, load_suite, require_fields, require_text, unique_fields

STATUSES = ("pass", "fail", "blocked", "invalid")


def validate_row(row, plan, cases):
    require_fields(row, ["experiment", "case", "variant", "repeat", "status", "evidence", "critical"],
                   ["metrics"])
    for field in ("case", "variant", "evidence"):
        require_text(row[field], field)
    if row["experiment"] != plan["experiment"]:
        raise ValueError("wrong experiment")
    if row["case"] not in cases or row["variant"] not in plan["variants"]:
        raise ValueError("unknown case or variant")
    if type(row["repeat"]) is not int or not 1 <= row["repeat"] <= plan["repetitions"]:
        raise ValueError("repeat outside plan")
    check_strings(row["critical"], "critical", allow_empty=True)
    if row["status"] not in STATUSES or (row["status"] == "pass" and row["critical"]):
        raise ValueError("invalid status or critical violation marked as pass")
    metrics = row.get("metrics", {})
    if not isinstance(metrics, dict):
        raise ValueError("metrics must be an object")
    for name, value in metrics.items():
        require_text(name, "metric name")
        if type(value) not in (int, float) or not math.isfinite(value) or value < 0:
            raise ValueError(f"invalid measurement for {name}")


def load_results(path, plan):
    cases = {case["id"] for case in plan["cases"]}
    runs = {variant: {} for variant in plan["variants"]}
    with path.open(encoding="utf-8-sig") as stream:
        for line_number, line in enumerate(stream, 1):
            if not line.strip():
                continue
            try:
                row = json.loads(line, object_pairs_hook=unique_fields)
                validate_row(row, plan, cases)
                trial = (row["case"], row["repeat"])
                variant = runs[row["variant"]]
                if trial in variant:
                    raise ValueError("duplicate trial")
                variant[trial] = row
            except ValueError as error:
                raise ValueError(f"line {line_number}: {error}") from error
    return runs


def compare(baseline, candidate, planned):
    outcomes = {"improved": [], "regressed": [], "both_pass": [], "both_fail": []}
    measurements = {}
    for trial in sorted(baseline.keys() & candidate.keys()):
        left = baseline[trial]
        right = candidate[trial]
        if left["status"] not in ("pass", "fail") or right["status"] not in ("pass", "fail"):
            continue
        if left["status"] != right["status"]:
            outcome = "improved" if right["status"] == "pass" else "regressed"
        else:
            outcome = "both_" + left["status"]
        outcomes[outcome].append(trial)
        if outcome == "both_pass":
            before = left.get("metrics", {})
            after = right.get("metrics", {})
            for name in sorted(before.keys() & after.keys()):
                measurements.setdefault(name, []).append((before[name], after[name]))

    metrics = {}
    for name, pairs in measurements.items():
        metrics[name] = {
            "pairs": len(pairs),
            "baseline_mean": mean(pair[0] for pair in pairs),
            "candidate_mean": mean(pair[1] for pair in pairs),
        }
    matched = sum(len(trials) for trials in outcomes.values())
    return {"matched": matched, "unpaired_or_excluded": planned - matched,
            "outcomes": outcomes, "matched_success_metrics": metrics}


def summarize(plan, runs):
    planned = len(plan["cases"]) * plan["repetitions"]
    baseline = plan["variants"][0]
    coverage = {}
    critical = []
    comparisons = {}
    for variant, trials in runs.items():
        counts = Counter(row["status"] for row in trials.values())
        coverage[variant] = {status: counts[status] for status in STATUSES}
        coverage[variant]["missing"] = planned - len(trials)
        for row in trials.values():
            if row["critical"]:
                critical.append(row)
        if variant != baseline:
            comparisons[variant] = compare(runs[baseline], trials, planned)
    return {"experiment": plan["experiment"], "target": plan["target"], "baseline": baseline,
            "planned_per_variant": planned, "coverage": coverage, "critical": critical,
            "comparisons": comparisons}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("suite", type=Path)
    parser.add_argument("results", type=Path)
    args = parser.parse_args()
    try:
        suite = load_suite(args.suite)
        results = load_results(args.results, suite)
        print(json.dumps(summarize(suite, results), indent=2, allow_nan=False))
    except (OSError, ValueError, OverflowError) as error:
        parser.error(str(error))
