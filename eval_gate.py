#!/usr/bin/env python3
# LLM eval gate — companion artefact to:
# https://www.aiobs.cloud/llm-eval-gates-ci/
# Three rules: critical cases pass, aggregate Wilson lower bound clears
# threshold, no regression vs the approved baseline. Stdlib only.
"""LLM eval gate: critical cases, aggregate lower bound, baseline regressions.

Input JSON: {"cases": [{"id": str, "passed": bool, "critical": bool}, ...]}
Baseline JSON: {"passed_ids": [str, ...]}  (approved, committed to the repo)
Exit code 0 = merge allowed, 1 = blocked, 2 = bad input (also blocks).
"""
import argparse, json, math, sys

def wilson_lower(passed: int, total: int, z: float = 1.959964) -> float:
    if total == 0:
        return 0.0
    p = passed / total
    denom = 1 + z * z / total
    centre = (p + z * z / (2 * total)) / denom
    half = z * math.sqrt(p * (1 - p) / total + z * z / (4 * total * total)) / denom
    return max(0.0, centre - half)

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("results")
    ap.add_argument("--baseline", required=True)
    ap.add_argument("--min-lower-bound", type=float, default=0.80)
    ap.add_argument("--allow-regressions", type=int, default=0)
    args = ap.parse_args()

    try:
        cases = json.load(open(args.results))["cases"]
        baseline = set(json.load(open(args.baseline))["passed_ids"])
    except (OSError, KeyError, json.JSONDecodeError) as exc:
        print(f"GATE ERROR: unreadable input ({exc}). Blocking.")
        return 2

    ids = [c["id"] for c in cases]
    if len(ids) != len(set(ids)):
        print("GATE ERROR: duplicate case IDs. Blocking.")
        return 2
    missing = baseline - set(ids)
    if missing:
        print(f"GATE ERROR: baseline cases missing from run: {sorted(missing)}. Blocking.")
        return 2

    passed = [c for c in cases if c["passed"]]
    critical_failed = [c["id"] for c in cases if c.get("critical") and not c["passed"]]
    regressions = sorted(baseline & {c["id"] for c in cases if not c["passed"]})
    lower = wilson_lower(len(passed), len(cases))

    ok = True
    print(f"Cases: {len(passed)}/{len(cases)} passed "
          f"({len(passed)/len(cases):.1%}), Wilson lower bound {lower:.1%} "
          f"(threshold {args.min_lower_bound:.0%})")
    if lower < args.min_lower_bound:
        ok = False; print("BLOCK: aggregate lower bound below threshold.")
    print(f"Critical failures: {critical_failed or 'none'}")
    if critical_failed:
        ok = False; print("BLOCK: critical case failed.")
    print(f"Regressions vs approved baseline: {regressions or 'none'} "
          f"(allowed {args.allow_regressions})")
    if len(regressions) > args.allow_regressions:
        ok = False; print("BLOCK: previously passing case regressed. "
                          "Fix it, or update the baseline in this PR with a reason.")
    print("GATE: PASS" if ok else "GATE: FAIL")
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())
