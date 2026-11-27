"""Reproduce workload scheduling and customer cost sensitivities."""

import json
from common import OUTPUT, CUTOFF, write_rows
from demand_response_scenario import simulate, POLICIES, DEFAULTS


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
    write_rows(OUTPUT / "demand_response_summary.csv", summaries)
    write_rows(OUTPUT / "demand_response_trace.csv", traces)
    write_rows(OUTPUT / "customer_cost_sensitivity.csv", economics)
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
    print(f"Saved scheduling results and cost sensitivities for {len(summaries)} policies.")


if __name__ == "__main__":
    main()
