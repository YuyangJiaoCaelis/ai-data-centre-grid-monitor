"""Reproduce the synthetic scheduling and illustrative screening results."""

import json
import subprocess
import sys
from common import ROOT, OUTPUT, CUTOFF, write_rows
from demand_response_scenario import simulate, POLICIES, DEFAULTS
from scoring import all_results


def main():
    OUTPUT.mkdir(exist_ok=True)
    summaries = []
    traces = []
    economics = []
    for name in POLICIES:
        trace, summary = simulate(name)
        summaries.append(summary)
        traces += trace
        if name != "Baseline":
            for delay_value in [0, 1, 5, 10]:
                for control_cost in [0, 1000, 5000]:
                    _, s = simulate(
                        name,
                        config={
                            "delay_cost_usd_per_it_mwh_hour": delay_value,
                            "control_cost_usd": control_cost,
                        },
                    )
                    economics.append(
                        {
                            "policy": name,
                            "assumed_delay_value_usd_per_it_mwh_hour": delay_value,
                            "assumed_control_cost_usd": control_cost,
                            "matched_completed_work": s["same_completed_work_as_baseline"],
                            "energy_bill_difference_usd": s["electricity_bill_difference_usd"],
                            "assumed_net_benefit_usd": s["assumed_net_benefit_usd"],
                        }
                    )
    tables, robust, stress = all_results()
    write_rows(OUTPUT / "demand_response_summary.csv", summaries)
    write_rows(OUTPUT / "demand_response_trace.csv", traces)
    write_rows(OUTPUT / "customer_cost_sensitivity.csv", economics)
    write_rows(OUTPUT / "grid_stress_summary.csv", tables["grid"])
    write_rows(OUTPUT / "company_readthrough_scores.csv", tables["company"])
    write_rows(OUTPUT / "robustness_checks.csv", robust)
    write_rows(OUTPUT / "input_sensitivity.csv", stress)
    (OUTPUT / "model_config.json").write_text(
        json.dumps(
            {
                "information_cutoff": CUTOFF,
                "method_rebuild_date": "2026-11-27",
                "policies": POLICIES,
                "config": DEFAULTS,
            },
            indent=2,
        )
    )
    tests = subprocess.run(
        [sys.executable, "-B", "-m", "unittest", "discover", "-s", str(ROOT / "tests"), "-v"],
        capture_output=True,
        text=True,
    )
    (OUTPUT / "validation_results.txt").write_text(tests.stdout + tests.stderr)
    company = [r for r in robust if r["screen"] == "company"]
    unique = sum(r["unique_two_equal_baseline"] for r in company)
    tied = sum(r["boundary_tie"] for r in company)
    result = {
        "validation_passed": tests.returncode == 0,
        "information_cutoff": CUTOFF,
        "revised_on": "2026-11-27",
        "company_unique_baseline_top_two_cases": unique,
        "company_boundary_tie_cases": tied,
        "dr_summaries": summaries,
        "input_basis": "synthetic workload and price profile",
    }
    (OUTPUT / "run_log.json").write_text(json.dumps(result, indent=2))
    if tests.returncode:
        print(tests.stdout + tests.stderr, file=sys.stderr)
        raise SystemExit(tests.returncode)
    print(f"Saved scheduling results for {len(summaries)} policies; tests passed.")


if __name__ == "__main__":
    main()
