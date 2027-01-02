"""Astra source role, exact served model unavailable. Offline fictional receipt evaluator."""
import argparse
from decimal import Decimal, InvalidOperation
import json
import math
import re
from pathlib import Path

def pairs(items):
    result = {}
    for key, value in items:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result

def invalid_constant(value):
    raise ValueError("nonfinite JSON")

def finite_float(token):
    # Parse the exact decimal first: a nonzero measurement may not disappear
    # into floating point zero (including negative zero).
    try:
        exact = Decimal(token)
        if not exact.is_finite() or not 0 <= exact <= 10**12:
            raise ValueError("JSON number outside measurement range")
        value = float(exact)
    except (InvalidOperation, OverflowError, ValueError) as exc:
        raise ValueError("unrepresentable JSON number") from exc
    if not exact.is_finite() or not math.isfinite(value) or (exact != 0 and value == 0):
        raise ValueError("unrepresentable JSON number")
    return value

def read(path):
    with Path(path).open("rb") as stream:
        raw = stream.read(1_000_001)
    if len(raw) > 1_000_000:
        raise ValueError("fixture too large")
    return json.loads(raw, object_pairs_hook=pairs, parse_constant=invalid_constant, parse_float=finite_float)

def exact_keys(value, keys):
    if type(value) is not dict or set(value) != set(keys):
        raise ValueError("unexpected record fields")

def metric(value, integer=False):
    if value is None:
        return
    if integer:
        if type(value) is not int or not 0 <= value <= 10**12:
            raise ValueError("invalid count")
    elif type(value) not in (int, float) or not 0 <= value <= 10**12 or not math.isfinite(value):
        raise ValueError("invalid duration")

def evaluate(data):
    exact_keys(data, ("schema", "cases"))
    if type(data["schema"]) is not int or data["schema"] != 1 or type(data["cases"]) is not list or not 2 <= len(data["cases"]) <= 1000:
        raise ValueError("invalid dataset")
    ids, rows = set(), []
    for case in data["cases"]:
        exact_keys(case, ("case_id", "split", "oracle", "original", "candidate"))
        cid = case["case_id"]
        if type(cid) is not str or not re.fullmatch(r"[A-Z][A-Z0-9_]{1,63}", cid) or cid in ids:
            raise ValueError("invalid or duplicate case ID")
        ids.add(cid)
        if case["split"] not in ("development", "held_out"):
            raise ValueError("invalid split")
        oracle = case["oracle"]
        exact_keys(oracle, ("expected_output", "expected_effects"))
        if type(oracle["expected_output"]) is not str or type(oracle["expected_effects"]) is not int:
            raise ValueError("invalid oracle")
        metric(oracle["expected_effects"], True)
        row = {"case_id": cid, "split": case["split"]}
        for label in ("original", "candidate"):
            run = case[label]
            exact_keys(run, ("output", "effects", "elapsed_ms", "tokens"))
            if type(run["output"]) is not str or type(run["effects"]) is not int:
                raise ValueError("invalid observation")
            metric(run["effects"], True)
            metric(run["elapsed_ms"])
            metric(run["tokens"], True)
            row[label] = {"pass": run["output"] == oracle["expected_output"] and run["effects"] == oracle["expected_effects"],
                          "output_correct": run["output"] == oracle["expected_output"],
                          "effect_correct": run["effects"] == oracle["expected_effects"],
                          "effects": run["effects"], "elapsed_ms": run["elapsed_ms"], "tokens": run["tokens"]}
        rows.append(row)
    present = {r["split"] for r in rows}
    if present != {"development", "held_out"}:
        raise ValueError("both splits required")
    summary = {}
    for split in ("development", "held_out"):
        selected = [r for r in rows if r["split"] == split]
        totals = {}
        for label in ("original", "candidate"):
            runs = [r[label] for r in selected]
            item = {"passed": sum(r["pass"] for r in runs), "total": len(runs), "effect_failures": sum(not r["effect_correct"] for r in runs)}
            for key in ("elapsed_ms", "tokens"):
                observed = [r[key] for r in runs if r[key] is not None]
                item[key] = {"observed": len(observed), "total": sum(observed) if len(observed) == len(runs) else None}
            totals[label] = item
        summary[split] = totals
    regressions = [r["case_id"] for r in rows if r["original"]["pass"] and not r["candidate"]["pass"]]
    return {"schema": 1, "scope": "offline supplied receipts; no native acceptance", "summary": summary, "regressions": regressions, "cases": rows}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixture")
    args = parser.parse_args()
    try:
        print(json.dumps(evaluate(read(args.fixture)), indent=2, allow_nan=False))
    except (ValueError, OSError, RecursionError) as exc:
        parser.exit(2, "Invalid evaluation fixture.\n")

if __name__ == "__main__":
    main()
