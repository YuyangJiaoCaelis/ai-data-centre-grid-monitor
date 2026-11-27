"""Inherited illustrative scoring, with tie-aware ranking and input stresses."""

import math
from common import DATA, read_rows

GRID_WEIGHTS = {
    "baseline": (0.35, 0.25, 0.20, 0.20),
    "equal_weight": (0.25, 0.25, 0.25, 0.25),
    "load_heavy": (0.50, 0.20, 0.15, 0.15),
    "reserve_heavy": (0.25, 0.40, 0.15, 0.20),
    "price_heavy": (0.25, 0.20, 0.40, 0.15),
    "interconnection_heavy": (0.25, 0.20, 0.15, 0.40),
}
COMPANY_WEIGHTS = {
    "baseline": (0.35, 0.25, 0.20, 0.20),
    "equal_weight": (0.25, 0.25, 0.25, 0.25),
    "exposure_heavy": (0.50, 0.20, 0.15, 0.15),
    "backlog_heavy": (0.25, 0.40, 0.20, 0.15),
    "margin_heavy": (0.25, 0.20, 0.40, 0.15),
    "policy_heavy": (0.25, 0.20, 0.15, 0.40),
}


def components_grid(r):
    peak = float(r["base_peak_load_gw"])
    if peak <= 0:
        raise ValueError("Peak load must be positive")
    return (
        min(float(r["ai_dc_increment_gw_2030"]) / peak * 100 / 18, 1),
        min(max((18 - float(r["reserve_margin_pct"])) / 18, 0), 1),
        0.45 * min(float(r["avg_wholesale_price_usd_mwh"]) / 80, 1)
        + 0.55 * min(float(r["price_volatility_index"]) / 0.55, 1),
        min(float(r["interconnection_years"]) / 5, 1),
    )


def score(r, weights, screen):
    if len(weights) != 4 or any(w < 0 for w in weights) or not math.isclose(sum(weights), 1):
        raise ValueError("Weights must be nonnegative and sum to one")
    if screen == "grid":
        return 100 * sum(x * w for x, w in zip(components_grid(r), weights))
    values = [
        float(r[k])
        for k in [
            "ai_data_center_exposure_score",
            "backlog_or_order_signal_score",
            "margin_resilience_score",
            "policy_sustainability_fit_score",
        ]
    ]
    if any(v < 1 or v > 5 for v in values):
        raise ValueError("Company scores must be 1-5")
    return 20 * sum(x * w for x, w in zip(values, weights))


def ranked(rows, weights, screen):
    key = "market" if screen == "grid" else "company"
    scores = [
        {
            "name": r[key],
            "score": score(r, weights, screen),
            "evidence_class": "illustrative_inherited_input",
            "empirically_calibrated": False,
        }
        for r in rows
    ]
    scores.sort(key=lambda r: (-r["score"], r["name"]))
    for r in scores:
        r["rank"] = 1 + sum(
            x["score"] > r["score"] and not math.isclose(x["score"], r["score"], abs_tol=1e-9)
            for x in scores
        )
    return scores


def top_group(scored, n=2):
    boundary = scored[min(n, len(scored)) - 1]["score"]
    return sorted(
        r["name"]
        for r in scored
        if r["score"] > boundary or math.isclose(r["score"], boundary, abs_tol=1e-9)
    )


def all_results():
    grid = read_rows(DATA / "regional_grid_scenarios.csv")
    company = read_rows(DATA / "company_readthrough.csv")
    tables = {}
    robust = []
    for screen, rows, schemes in [
        ("grid", grid, GRID_WEIGHTS),
        ("company", company, COMPANY_WEIGHTS),
    ]:
        base = top_group(ranked(rows, schemes["baseline"], screen))
        tables[screen] = ranked(rows, schemes["baseline"], screen)
        for name, w in schemes.items():
            ranks = ranked(rows, w, screen)
            top = top_group(ranks)
            robust.append(
                {
                    "screen": screen,
                    "weight_scheme": name,
                    "top_two_including_boundary_ties": " | ".join(top),
                    "boundary_tie": len(top) > 2,
                    "unique_two_equal_baseline": len(top) == 2 and top == base,
                    "all_scores": " | ".join(f"{r['name']}={r['score']:.6f}" for r in ranks),
                }
            )
    stresses = []
    for m in [0.75, 1, 1.25]:
        for region in ["PJM", "ERCOT", "CAISO"]:
            altered = [dict(r) for r in grid]
            for r in altered:
                if r["market"] == region:
                    r["ai_dc_increment_gw_2030"] = float(r["ai_dc_increment_gw_2030"]) * m
            ranks = ranked(altered, GRID_WEIGHTS["baseline"], "grid")
            stresses.append(
                {
                    "diagnostic_not_forecast": True,
                    "changed_market": region,
                    "ai_increment_multiplier": m,
                    "top_two_including_boundary_ties": " | ".join(top_group(ranks)),
                    "all_scores": " | ".join(f"{r['name']}={r['score']:.6f}" for r in ranks),
                }
            )
    return tables, robust, stresses
