"""Schedule deferred IT work within capacity and deadline constraints.

Work is measured in IT MWh at fixed efficiency. The hourly trace includes
processing during the completion tail and its electricity cost.
"""

import math
from common import DATA, read_rows

POLICIES = {
    "Baseline": {"flexible_share": 0.0, "price_trigger": 999999.0},
    "Moderate": {"flexible_share": 0.10, "price_trigger": 95.0},
    "High": {"flexible_share": 0.20, "price_trigger": 80.0},
}

DEFAULTS = {
    "pue": 1.22,
    "it_capacity_mw": 160.0,
    "deadline_hours": 6,
    "tail_hours": 6,
    "control_cost_usd": 0.0,
    "uncompleted_work_value_usd_per_it_mwh": 0.0,
    "delay_cost_usd_per_it_mwh_hour": 0.0,
}


def validate_inputs(rows, policy, cfg):
    if not rows:
        raise ValueError("Empty hourly profile")
    if not 0 <= policy["flexible_share"] <= 1:
        raise ValueError("Flexible share outside [0, 1]")
    if not math.isfinite(policy["price_trigger"]):
        raise ValueError("Missing/non-finite trigger")
    if cfg["pue"] < 1 or cfg["it_capacity_mw"] <= 0:
        raise ValueError("Invalid PUE or IT capacity")
    if cfg["deadline_hours"] < 1 or cfg["tail_hours"] < 0:
        raise ValueError("Invalid horizon")
    if (
        int(cfg["deadline_hours"]) != cfg["deadline_hours"]
        or int(cfg["tail_hours"]) != cfg["tail_hours"]
    ):
        raise ValueError("Horizons must be whole hours")
    for i, row in enumerate(rows):
        if int(row["hour"]) != i:
            raise ValueError("Hourly profile must be contiguous, starting at zero")
        for key in [
            "base_it_load_mw",
            "grid_price_usd_mwh",
            "grid_target_facility_mw",
            "carbon_intensity_kg_mwh",
        ]:
            if not math.isfinite(float(row[key])):
                raise ValueError(f"Non-finite {key}")
        if float(row["base_it_load_mw"]) < 0 or float(row["grid_target_facility_mw"]) < 0:
            raise ValueError("Negative load/target")
        if float(row["carbon_intensity_kg_mwh"]) < 0:
            raise ValueError("Negative carbon intensity")


def simulate(policy_name, policy=None, rows=None, config=None):
    rows = read_rows(DATA / "demand_response_inputs.csv") if rows is None else rows
    policy = dict(POLICIES[policy_name] if policy is None else policy)
    cfg = dict(DEFAULTS)
    cfg.update(config or {})
    validate_inputs(rows, policy, cfg)
    pue, capacity = cfg["pue"], cfg["it_capacity_mw"]
    arrival_hours, tail = len(rows), int(cfg["tail_hours"])
    queue, trace = [], []
    arrived = completed = deferred = caught_up = expired = shed = 0.0
    cost = baseline_cost = carbon = baseline_carbon = delay_work_hours = 0.0

    for hour in range(arrival_hours + tail):
        # Tail prices/targets/carbon reuse beginning-of-day synthetic profile;
        # the tail has zero new arrivals.
        profile = (
            rows[hour] if hour < arrival_hours else rows[(hour - arrival_hours) % arrival_hours]
        )
        arrivals = float(profile["base_it_load_mw"]) if hour < arrival_hours else 0.0
        price = float(profile["grid_price_usd_mwh"])
        target = float(profile["grid_target_facility_mw"])
        carbon_intensity = float(profile["carbon_intensity_kg_mwh"])
        opening = sum(q["remaining"] for q in queue)
        arrived += arrivals
        baseline_cost += arrivals * pue * price
        baseline_carbon += arrivals * pue * carbon_intensity
        missed = sum(q["remaining"] for q in queue if q["deadline"] < hour)
        expired += missed
        queue = [q for q in queue if q["deadline"] >= hour]
        spare = capacity
        due_completed = catchup = delay_hour = 0.0

        # Prior deferred work reaching deadline is served before new arrivals.
        # Due work can exceed the grid target within the IT-capacity limit.
        for q in queue:
            if q["deadline"] == hour:
                served = min(q["remaining"], spare)
                q["remaining"] -= served
                spare -= served
                due_completed += served
                delay_hour += served * (hour - q["release"])

        price_response = (
            arrivals * policy["flexible_share"] if price >= policy["price_trigger"] else 0.0
        )
        target_gap_it = max(arrivals + due_completed - target / pue, 0.0)
        requested_deferral = min(
            arrivals * policy["flexible_share"], max(price_response, target_gap_it)
        )
        immediate_request = arrivals - requested_deferral
        immediate_completed = min(immediate_request, spare)
        shed_now = immediate_request - immediate_completed
        spare -= immediate_completed
        shed += shed_now
        deferred += requested_deferral
        if requested_deferral:
            queue.append(
                {
                    "release": hour,
                    "deadline": hour + cfg["deadline_hours"],
                    "remaining": requested_deferral,
                }
            )

        # Only previously deferred work is eligible for discretionary catch-up.
        # Below trigger, fill spare capacity up to the soft grid target.
        if price < policy["price_trigger"]:
            catchup_room = max(min(spare, target / pue - due_completed - immediate_completed), 0.0)
            for q in queue:
                if q["release"] < hour and q["remaining"] > 0:
                    served = min(q["remaining"], catchup_room)
                    q["remaining"] -= served
                    catchup_room -= served
                    spare -= served
                    catchup += served
                    delay_hour += served * (hour - q["release"])
        expired_at_close = sum(q["remaining"] for q in queue if q["deadline"] <= hour)
        expired += expired_at_close
        missed += expired_at_close
        queue = [q for q in queue if q["remaining"] > 1e-10 and q["deadline"] > hour]
        done = immediate_completed + due_completed + catchup
        backlog = sum(q["remaining"] for q in queue)
        completed += done
        caught_up += due_completed + catchup
        delay_work_hours += delay_hour
        facility = done * pue
        cost += facility * price
        carbon += facility * carbon_intensity
        residual = arrived - completed - expired - shed - backlog
        trace.append(
            {
                "policy": policy_name,
                "hour": hour,
                "completion_tail": hour >= arrival_hours,
                "arrivals_it_mwh": arrivals,
                "opening_backlog_it_mwh": opening,
                "new_deferred_it_mwh": requested_deferral,
                "immediate_completed_it_mwh": immediate_completed,
                "deadline_completed_it_mwh": due_completed,
                "opportunistic_catchup_it_mwh": catchup,
                "completed_it_mwh": done,
                "expired_it_mwh": missed,
                "shed_it_mwh": shed_now,
                "ending_backlog_it_mwh": backlog,
                "facility_mw": facility,
                "price_usd_mwh": price,
                "grid_target_facility_mw": target,
                "target_excess_mw": max(facility - target, 0.0),
                "electricity_cost_usd": facility * price,
                "work_conservation_residual_mwh": residual,
            }
        )
    terminal = sum(q["remaining"] for q in queue)
    uncompleted = expired + shed + terminal
    comparable = uncompleted <= 1e-8
    work_cost = uncompleted * cfg["uncompleted_work_value_usd_per_it_mwh"]
    delay_cost = delay_work_hours * cfg["delay_cost_usd_per_it_mwh_hour"]
    net_saving = baseline_cost - cost - cfg["control_cost_usd"] - work_cost - delay_cost
    summary = {
        "policy": policy_name,
        "arrival_hours": arrival_hours,
        "completion_tail_hours": tail,
        "arrivals_it_mwh": arrived,
        "completed_it_mwh": completed,
        "new_deferred_it_mwh": deferred,
        "caught_up_it_mwh": caught_up,
        "expired_it_mwh": expired,
        "shed_it_mwh": shed,
        "terminal_backlog_it_mwh": terminal,
        "uncompleted_work_pct": uncompleted / arrived * 100 if arrived else 0.0,
        "same_completed_work_as_baseline": comparable,
        "work_conservation_residual_mwh": arrived - completed - expired - shed - terminal,
        "baseline_bill_usd": baseline_cost,
        "bill_including_catchup_usd": cost,
        "electricity_bill_difference_usd": baseline_cost - cost,
        "delay_it_mwh_hours": delay_work_hours,
        "control_cost_usd": cfg["control_cost_usd"],
        "uncompleted_work_cost_usd": work_cost,
        "delay_cost_usd": delay_cost,
        "assumed_net_benefit_usd": net_saving,
        "peak_facility_mw": max(t["facility_mw"] for t in trace),
        "target_violation_hours": sum(t["target_excess_mw"] > 1e-8 for t in trace),
        "max_target_excess_mw": max(t["target_excess_mw"] for t in trace),
        "carbon_tonnes_including_catchup": carbon / 1000,
        "baseline_carbon_tonnes": baseline_carbon / 1000,
    }
    return trace, summary
