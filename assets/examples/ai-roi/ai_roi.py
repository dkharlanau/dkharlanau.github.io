"""Simple pilot comparison. Money uses one currency; results are undiscounted."""
import argparse
import json
import math
from pathlib import Path


def calculate(x):
    def number(key):
        value = x[key]
        if type(value) not in (float, int) or not math.isfinite(value) or value < 0:
            raise ValueError(f"{key}: expected a finite non-negative number")
        return value

    bm, pm = number("baseline_minutes"), number("pilot_minutes")
    ba, pa = number("baseline_accepted"), number("pilot_accepted")
    cases = number("cases_per_month")
    months = number("months")
    if not cases or not months or any(n != int(n) for n in (cases, ba, pa, months)):
        raise ValueError("Case counts and months must be whole numbers; volume and months must be positive")
    if max(ba, pa) > cases:
        raise ValueError("Accepted counts cannot exceed the number of cases")
    rate = number("hourly_cost")
    share = number("usable_share")
    if share > 1 or type(x["critical_quality_pass"]) is not bool:
        raise ValueError("usable_share must be 0 to 1 and critical_quality_pass must be true or false")
    setup, run = number("setup_cost"), number("monthly_run_cost")
    hours = (bm - pm) / 60
    # Slower work is a cost, not an opportunity to apply a favourable utilization assumption.
    benefit = hours * rate * (share if hours >= 0 else 1)
    cost = setup + run * months
    net = benefit * months - cost
    steady_net = benefit - run
    return {
        "quality_gate_pass": x["critical_quality_pass"] and pa >= ba,
        "baseline_cost_per_accepted": bm / 60 * rate / ba if ba else None,
        "pilot_cost_per_accepted_before_setup": (pm / 60 * rate + run) / pa if pa else None,
        "hours_freed_per_month": hours,
        "valued_capacity_per_month": benefit,
        "total_incremental_cost": cost,
        "net_economic_value": net,
        "economic_roi_percent": 100 * net / cost if cost else None,
        "simple_payback_months": setup / steady_net if steady_net > 0 else None,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(calculate(json.loads(args.inputs.read_text())), indent=2))
    except (KeyError, TypeError, ValueError, OSError) as e:
        parser.error(str(e))


if __name__ == "__main__":
    main()
