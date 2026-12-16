"""Validate a JSON evaluation plan without dispatching any tasks."""

import argparse
import json
from pathlib import Path


def unique_fields(pairs):
    """Prevent a duplicate key from silently replacing a criterion or judgment."""
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON field: {key}")
        result[key] = value
    return result


def require_fields(obj, required, optional=()):
    if not isinstance(obj, dict):
        raise ValueError("expected a JSON object")
    missing = set(required) - obj.keys()
    unexpected = obj.keys() - set(required) - set(optional)
    if missing or unexpected:
        raise ValueError(f"missing fields {sorted(missing)}, unexpected fields {sorted(unexpected)}")


def require_text(value, label):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{label} must be a nonempty string")


def check_strings(items, label, allow_empty=False):
    if not isinstance(items, list) or (not items and not allow_empty):
        raise ValueError(f"{label} must be a list" + ("" if allow_empty else " with entries"))
    for item in items:
        require_text(item, label)


def load_suite(path):
    plan = json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_fields)
    require_fields(plan, ["experiment", "target", "variants", "repetitions", "cases"])
    for field in ("experiment", "target"):
        require_text(plan[field], field)
    check_strings(plan["variants"], "variants")
    if len(set(plan["variants"])) != len(plan["variants"]):
        raise ValueError("duplicate variant")
    if type(plan["repetitions"]) is not int or plan["repetitions"] < 1:
        raise ValueError("repetitions must be a positive integer")
    if not isinstance(plan["cases"], list) or not plan["cases"]:
        raise ValueError("provide at least one case")

    root = path.resolve().parent
    seen = set()
    for case in plan["cases"]:
        require_fields(case, ["id", "prompt", "required", "prohibited"], ["fixtures"])
        name = case["id"]
        require_text(name, "case id")
        if name in seen:
            raise ValueError(f"duplicate case {name}")
        seen.add(name)
        require_text(case["prompt"], f"{name} prompt")
        check_strings(case["required"], f"{name} required")
        check_strings(case["prohibited"], f"{name} prohibited", allow_empty=True)
        fixtures = case.get("fixtures", [])
        check_strings(fixtures, f"{name} fixtures", allow_empty=True)
        for filename in fixtures:
            fixture = (root / filename).resolve()
            if Path(filename).anchor or not fixture.is_relative_to(root) or not fixture.is_file():
                raise ValueError(f"{name} needs a local fixture within the suite: {filename}")
    return plan


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("suite", type=Path)
    args = parser.parse_args()
    try:
        suite = load_suite(args.suite)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    trials = len(suite["cases"]) * len(suite["variants"]) * suite["repetitions"]
    print(f"{suite['experiment']}: {trials} planned trials before retries and judging")
