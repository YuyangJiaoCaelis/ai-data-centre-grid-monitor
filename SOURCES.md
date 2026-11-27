# Sources and input classification

Information cutoff: **10 June 2026**. Method revision: **27 November 2026**.

| Input | Source | Use |
| --- | --- | --- |
| Hourly load, price, carbon intensity and grid target | [Synthetic profile](data/demand_response_inputs.csv) | Synthetic scenario inputs |
| Capacity, PUE, deadlines and flexibility policies | [Simulation code](src/demand_response_scenario.py), [saved config](outputs/model_config.json) | Explicit modelling assumptions |
| Regional and company scores | [Regions](data/regional_grid_scenarios.csv), [companies](data/company_readthrough.csv) | Illustrative inputs for organising further research |
| PJM/ERCOT background anchors | [Retained source records](data/grid_validation_checks.csv) | Background context on power constraints |
| Microsoft FY2025 spending geography | [3 January 2025 company post](https://blogs.microsoft.com/on-the-issues/2025/01/03/the-golden-opportunity-for-american-ai/), [input record](data/scenario_assumptions.csv) | Approximately $80bn worldwide, more than half in the US; background only |

[The source register](evidence/source_admissibility.csv) distinguishes background facts from synthetic inputs and uncalibrated assessments. All inputs used by the simulation are included in the repository.

[Original source notes](archive/2026-06-10/SOURCES.md) remain with the original public version. Use the current classifications and report when interpreting the revised outputs.
