from __future__ import annotations

import os

from common import DATA_DIR, FIGURE_DIR, OUTPUT_DIR, as_float, ensure_output_dirs, read_csv_rows, write_csv_rows

os.environ.setdefault("MPLCONFIGDIR", str(FIGURE_DIR / ".matplotlib-cache"))

try:
    import gridstatus  # type: ignore
except Exception:  # pragma: no cover - optional dependency
    gridstatus = None

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


def gridstatus_availability() -> str:
    if gridstatus is None:
        return "not_installed_cached_scenario_used"
    return "installed_live_fetch_not_implemented_cached_scenario_used"


def score_grid_regions() -> list[dict[str, object]]:
    rows = read_csv_rows(DATA_DIR / "regional_grid_scenarios.csv")
    scored: list[dict[str, object]] = []

    for row in rows:
        base_peak = as_float(row, "base_peak_load_gw")
        dc_increment = as_float(row, "ai_dc_increment_gw_2030")
        reserve_margin = as_float(row, "reserve_margin_pct")
        price = as_float(row, "avg_wholesale_price_usd_mwh")
        volatility = as_float(row, "price_volatility_index")
        interconnection_years = as_float(row, "interconnection_years")

        load_growth_pct = dc_increment / base_peak * 100
        load_pressure = min(load_growth_pct / 18, 1.0)
        reserve_pressure = min(max((18 - reserve_margin) / 18, 0.0), 1.0)
        price_pressure = 0.45 * min(price / 80, 1.0) + 0.55 * min(volatility / 0.55, 1.0)
        interconnection_pressure = min(interconnection_years / 5, 1.0)

        stress_score = 100 * (
            0.35 * load_pressure
            + 0.25 * reserve_pressure
            + 0.20 * price_pressure
            + 0.20 * interconnection_pressure
        )

        scored.append(
            {
                "region": row["region"],
                "market": row["market"],
                "base_peak_load_gw": round(base_peak, 1),
                "ai_dc_increment_gw_2030": round(dc_increment, 1),
                "load_growth_pct": round(load_growth_pct, 1),
                "reserve_margin_pct": round(reserve_margin, 1),
                "avg_wholesale_price_usd_mwh": round(price, 1),
                "interconnection_years": round(interconnection_years, 1),
                "grid_stress_score_0_100": round(stress_score, 1),
                "source_note": row["scenario_basis"],
            }
        )

    scored.sort(key=lambda item: item["grid_stress_score_0_100"], reverse=True)
    return scored


def score_company_readthroughs() -> list[dict[str, object]]:
    rows = read_csv_rows(DATA_DIR / "company_readthrough.csv")
    scored: list[dict[str, object]] = []

    for row in rows:
        exposure = as_float(row, "ai_data_center_exposure_score")
        backlog = as_float(row, "backlog_or_order_signal_score")
        margin = as_float(row, "margin_resilience_score")
        policy = as_float(row, "policy_sustainability_fit_score")
        composite = 20 * (0.35 * exposure + 0.25 * backlog + 0.20 * margin + 0.20 * policy)

        scored.append(
            {
                "company": row["company"],
                "region": row["region"],
                "primary_readthrough": row["primary_readthrough"],
                "ai_data_center_exposure_score": int(exposure),
                "backlog_or_order_signal_score": int(backlog),
                "margin_resilience_score": int(margin),
                "policy_sustainability_fit_score": int(policy),
                "investment_readthrough_score_0_100": round(composite, 1),
                "watch_item": row["watch_item"],
                "evidence_note": row.get("evidence_note", ""),
                "evidence_source": row.get("evidence_source", ""),
            }
        )

    scored.sort(key=lambda item: item["investment_readthrough_score_0_100"], reverse=True)
    return scored


def plot_grid_stress(rows: list[dict[str, object]]) -> None:
    labels = [str(row["market"]) for row in rows]
    scores = [float(row["grid_stress_score_0_100"]) for row in rows]
    growth = [float(row["load_growth_pct"]) for row in rows]

    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.bar(labels, scores, color="#2f6f73")
    ax.set_title("AI Data-Centre Grid Stress Scenario Screen")
    ax.set_ylabel("Score, 0-100")
    ax.set_ylim(0, 100)
    ax.grid(axis="y", alpha=0.25)

    for bar, score, load_growth in zip(bars, scores, growth, strict=True):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            score + 1.5,
            f"{score:.0f}\n+{load_growth:.1f}% load",
            ha="center",
            va="bottom",
            fontsize=8,
        )

    fig.tight_layout()
    fig.savefig(FIGURE_DIR / "grid_stress_by_region.png", dpi=200)
    plt.close(fig)


def plot_company_scores(rows: list[dict[str, object]]) -> None:
    labels = [str(row["company"]) for row in rows]
    scores = [float(row["investment_readthrough_score_0_100"]) for row in rows]

    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.barh(labels, scores, color="#44546a")
    ax.set_title("Industrial Technology Read-Through Score")
    ax.set_xlabel("Score, 0-100")
    ax.set_xlim(0, 100)
    ax.grid(axis="x", alpha=0.25)
    ax.invert_yaxis()

    for bar, score in zip(bars, scores, strict=True):
        ax.text(score + 1.0, bar.get_y() + bar.get_height() / 2, f"{score:.0f}", va="center", fontsize=9)

    fig.tight_layout()
    fig.savefig(FIGURE_DIR / "company_readthrough_scores.png", dpi=200)
    plt.close(fig)


def run() -> dict[str, object]:
    ensure_output_dirs()
    grid_rows = score_grid_regions()
    company_rows = score_company_readthroughs()

    write_csv_rows(
        OUTPUT_DIR / "grid_stress_summary.csv",
        grid_rows,
        [
            "region",
            "market",
            "base_peak_load_gw",
            "ai_dc_increment_gw_2030",
            "load_growth_pct",
            "reserve_margin_pct",
            "avg_wholesale_price_usd_mwh",
            "interconnection_years",
            "grid_stress_score_0_100",
            "source_note",
        ],
    )
    write_csv_rows(
        OUTPUT_DIR / "company_readthrough_scores.csv",
        company_rows,
        [
            "company",
            "region",
            "primary_readthrough",
            "ai_data_center_exposure_score",
            "backlog_or_order_signal_score",
            "margin_resilience_score",
            "policy_sustainability_fit_score",
            "investment_readthrough_score_0_100",
            "watch_item",
            "evidence_note",
            "evidence_source",
        ],
    )

    plot_grid_stress(grid_rows)
    plot_company_scores(company_rows)

    return {
        "gridstatus_adapter": gridstatus_availability(),
        "top_grid_region": grid_rows[0],
        "top_company": company_rows[0],
        "grid_rows": grid_rows,
        "company_rows": company_rows,
    }


if __name__ == "__main__":
    result = run()
    print("Grid adapter:", result["gridstatus_adapter"])
    print("Top grid-stress region:", result["top_grid_region"])
    print("Top company read-through:", result["top_company"])
