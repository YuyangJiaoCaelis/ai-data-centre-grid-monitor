from __future__ import annotations

import os

from common import DATA_DIR, FIGURE_DIR, OUTPUT_DIR, as_float, ensure_output_dirs, read_csv_rows, write_csv_rows

os.environ.setdefault("MPLCONFIGDIR", str(FIGURE_DIR / ".matplotlib-cache"))

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


POLICIES = {
    "No demand response": {
        "max_power_reduction_pct": 0.00,
        "price_trigger_usd_mwh": 999.0,
        "qos_penalty_multiplier": 0.0,
    },
    "Moderate flexibility": {
        "max_power_reduction_pct": 0.10,
        "price_trigger_usd_mwh": 95.0,
        "qos_penalty_multiplier": 0.45,
    },
    "High flexibility": {
        "max_power_reduction_pct": 0.20,
        "price_trigger_usd_mwh": 80.0,
        "qos_penalty_multiplier": 0.75,
    },
}

DISPLAY_POLICY_NAMES = {
    "No demand response": "Baseline operation",
    "Moderate flexibility": "Moderate flexibility",
    "High flexibility": "High flexibility",
}


def simulate_policy(policy_name: str, policy: dict[str, float]) -> tuple[list[dict[str, object]], dict[str, object]]:
    rows = read_csv_rows(DATA_DIR / "demand_response_inputs.csv")
    pue = 1.22
    trace: list[dict[str, object]] = []

    total_base_cost = 0.0
    total_actual_cost = 0.0
    total_base_energy = 0.0
    total_actual_energy = 0.0
    total_deferred_it_mwh = 0.0
    total_carbon_kg = 0.0
    base_peak_facility_mw = 0.0
    actual_peak_facility_mw = 0.0

    for row in rows:
        hour = int(row["hour"])
        base_it = as_float(row, "base_it_load_mw")
        price = as_float(row, "grid_price_usd_mwh")
        target_facility = as_float(row, "grid_target_facility_mw")
        carbon_intensity = as_float(row, "carbon_intensity_kg_mwh")

        base_facility = base_it * pue
        reduction_pct = 0.0
        if price >= policy["price_trigger_usd_mwh"] or base_facility > target_facility:
            target_reduction = max((base_facility - target_facility) / base_facility, 0.0)
            reduction_pct = min(max(target_reduction, 0.0), policy["max_power_reduction_pct"])

        actual_it = base_it * (1 - reduction_pct)
        actual_facility = actual_it * pue
        deferred_it = base_it - actual_it

        base_cost = base_facility * price
        actual_cost = actual_facility * price

        total_base_cost += base_cost
        total_actual_cost += actual_cost
        total_base_energy += base_facility
        total_actual_energy += actual_facility
        total_deferred_it_mwh += deferred_it
        total_carbon_kg += actual_facility * carbon_intensity
        base_peak_facility_mw = max(base_peak_facility_mw, base_facility)
        actual_peak_facility_mw = max(actual_peak_facility_mw, actual_facility)

        trace.append(
            {
                "policy": policy_name,
                "hour": hour,
                "base_facility_mw": round(base_facility, 2),
                "actual_facility_mw": round(actual_facility, 2),
                "grid_target_facility_mw": round(target_facility, 2),
                "price_usd_mwh": round(price, 2),
                "reduction_pct": round(reduction_pct * 100, 2),
                "deferred_it_mwh": round(deferred_it, 2),
            }
        )

    qos_penalty_pct = total_deferred_it_mwh / sum(as_float(row, "base_it_load_mw") for row in rows) * 100
    qos_penalty_pct *= policy["qos_penalty_multiplier"]

    summary = {
        "policy": policy_name,
        "facility_energy_mwh": round(total_actual_energy, 1),
        "electricity_cost_usd": round(total_actual_cost, 0),
        "cost_saving_vs_no_dr_usd": round(total_base_cost - total_actual_cost, 0),
        "peak_facility_load_mw": round(actual_peak_facility_mw, 1),
        "peak_reduction_vs_no_dr_mw": round(base_peak_facility_mw - actual_peak_facility_mw, 1),
        "deferred_it_energy_mwh": round(total_deferred_it_mwh, 1),
        "qos_penalty_proxy_pct": round(qos_penalty_pct, 2),
        "carbon_tonnes": round(total_carbon_kg / 1000, 1),
    }
    return trace, summary


def run_simulation() -> tuple[list[dict[str, object]], list[dict[str, object]]]:
    traces: list[dict[str, object]] = []
    summaries: list[dict[str, object]] = []
    for policy_name, policy in POLICIES.items():
        trace, summary = simulate_policy(policy_name, policy)
        traces.extend(trace)
        summaries.append(summary)
    return traces, summaries


def plot_power_trace(traces: list[dict[str, object]]) -> None:
    fig, ax = plt.subplots(figsize=(10, 5))
    for policy_name in POLICIES:
        policy_trace = [row for row in traces if row["policy"] == policy_name]
        hours = [int(row["hour"]) for row in policy_trace]
        actual = [float(row["actual_facility_mw"]) for row in policy_trace]
        ax.plot(hours, actual, marker="o", linewidth=2, label=DISPLAY_POLICY_NAMES[policy_name])

    target = [float(row["grid_target_facility_mw"]) for row in traces if row["policy"] == "No demand response"]
    hours = [int(row["hour"]) for row in traces if row["policy"] == "No demand response"]
    ax.plot(hours, target, linestyle="--", color="#8a8a8a", label="Grid target")

    ax.set_title("Simplified AI Data-Centre Demand-Response Scenario")
    ax.set_xlabel("Hour")
    ax.set_ylabel("Facility load, MW")
    ax.grid(alpha=0.25)
    ax.legend()
    fig.tight_layout()
    fig.savefig(FIGURE_DIR / "demand_response_power_trace.png", dpi=200)
    plt.close(fig)


def plot_tradeoff(summaries: list[dict[str, object]]) -> None:
    labels = [DISPLAY_POLICY_NAMES[str(row["policy"])] for row in summaries]
    cost_savings = [float(row["cost_saving_vs_no_dr_usd"]) / 1000 for row in summaries]
    qos = [float(row["qos_penalty_proxy_pct"]) for row in summaries]

    fig, ax1 = plt.subplots(figsize=(9, 5))
    x = range(len(labels))
    ax1.bar(x, cost_savings, color="#3e7c59", width=0.42, label="Cost saving, $k")
    ax1.set_ylabel("Cost saving vs baseline, $k/day")
    ax1.set_xticks(list(x))
    ax1.set_xticklabels(labels, rotation=10, ha="right")
    ax1.grid(axis="y", alpha=0.25)

    ax2 = ax1.twinx()
    ax2.plot(list(x), qos, color="#b35c44", marker="o", linewidth=2, label="Service-risk indicator")
    ax2.set_ylabel("Service-risk indicator, %")

    ax1.set_title("Demand-Response Trade-Off: Cost vs Service Risk")
    fig.tight_layout()
    fig.savefig(FIGURE_DIR / "demand_response_tradeoff.png", dpi=200)
    plt.close(fig)


def run() -> dict[str, object]:
    ensure_output_dirs()
    traces, summaries = run_simulation()

    write_csv_rows(
        OUTPUT_DIR / "demand_response_trace.csv",
        traces,
        [
            "policy",
            "hour",
            "base_facility_mw",
            "actual_facility_mw",
            "grid_target_facility_mw",
            "price_usd_mwh",
            "reduction_pct",
            "deferred_it_mwh",
        ],
    )
    write_csv_rows(
        OUTPUT_DIR / "demand_response_summary.csv",
        summaries,
        [
            "policy",
            "facility_energy_mwh",
            "electricity_cost_usd",
            "cost_saving_vs_no_dr_usd",
            "peak_facility_load_mw",
            "peak_reduction_vs_no_dr_mw",
            "deferred_it_energy_mwh",
            "qos_penalty_proxy_pct",
            "carbon_tonnes",
        ],
    )

    plot_power_trace(traces)
    plot_tradeoff(summaries)

    return {
        "summaries": summaries,
        "traces": traces,
    }


if __name__ == "__main__":
    result = run()
    for summary in result["summaries"]:
        print(summary)
