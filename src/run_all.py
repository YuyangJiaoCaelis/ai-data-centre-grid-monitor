from __future__ import annotations

from demand_response_scenario import run as run_demand_response
from grid_constraint_monitor import run as run_grid_monitor


def main() -> None:
    grid_result = run_grid_monitor()
    dr_result = run_demand_response()
    top_region = grid_result["top_grid_region"]
    top_company = grid_result["top_company"]
    print(f"Top regional screen: {top_region['region']} ({top_region['grid_stress_score_0_100']}/100)")
    print(f"Top company read-through: {top_company['company']} ({top_company['investment_readthrough_score_0_100']}/100)")
    print(f"Demand-response policies generated: {len(dr_result['summaries'])}")


if __name__ == "__main__":
    main()
