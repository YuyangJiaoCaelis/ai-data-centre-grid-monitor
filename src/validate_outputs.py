from __future__ import annotations

from common import OUTPUT_DIR, read_csv_rows


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def main() -> None:
    required_files = [
        OUTPUT_DIR / "grid_stress_summary.csv",
        OUTPUT_DIR / "company_readthrough_scores.csv",
        OUTPUT_DIR / "demand_response_summary.csv",
        OUTPUT_DIR / "demand_response_trace.csv",
        OUTPUT_DIR / "robustness_checks.csv",
        OUTPUT_DIR / "Public_Research_Note.md",
    ]
    for path in required_files:
        require(path.exists(), f"Missing required file: {path}")

    grid_rows = read_csv_rows(OUTPUT_DIR / "grid_stress_summary.csv")
    company_rows = read_csv_rows(OUTPUT_DIR / "company_readthrough_scores.csv")
    demand_rows = read_csv_rows(OUTPUT_DIR / "demand_response_summary.csv")
    robustness_rows = read_csv_rows(OUTPUT_DIR / "robustness_checks.csv")

    require(len(grid_rows) == 6, "Expected six regional grid-screen rows.")
    require({row["region"] for row in grid_rows[:2]} == {"Texas / ERCOT", "Northern Virginia / PJM"}, "Expected ERCOT/PJM top regional set.")
    require(len(company_rows) == 5, "Expected five company read-through rows.")
    require([row["company"] for row in company_rows[:2]] == ["Vertiv", "Eaton"], "Expected Vertiv/Eaton top company read-throughs.")

    summaries = {row["policy"]: row for row in demand_rows}
    moderate_peak = float(summaries["Moderate flexibility"]["peak_reduction_vs_no_dr_mw"])
    high_peak = float(summaries["High flexibility"]["peak_reduction_vs_no_dr_mw"])
    moderate_risk = float(summaries["Moderate flexibility"]["qos_penalty_proxy_pct"])
    high_risk = float(summaries["High flexibility"]["qos_penalty_proxy_pct"])
    require(high_peak > moderate_peak > 0, "Expected high flexibility to reduce more peak load than moderate flexibility.")
    require(high_risk > moderate_risk > 0, "Expected high flexibility to carry higher service-risk proxy than moderate flexibility.")

    require(len(robustness_rows) == 12, "Expected twelve robustness rows.")
    print("Validation passed: outputs, rankings, demand-response ordering and robustness checks are internally consistent.")


if __name__ == "__main__":
    main()
