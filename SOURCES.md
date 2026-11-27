# Sources and input classification

Information cutoff: **10 June 2026**. Method revision: **27 November 2026**.

| Input | Source | Use |
| --- | --- | --- |
| Hourly load, price, carbon intensity and grid target | [Synthetic profile](data/demand_response_inputs.csv) | Scenario inputs, not observations of a customer or power market |
| Capacity, PUE, deadlines and flexibility policies | [Simulation code](src/demand_response_scenario.py), [saved config](outputs/model_config.json) | Explicit modelling assumptions |
| Regional and company scores | [Regions](data/regional_grid_scenarios.csv), [companies](data/company_readthrough.csv) | Illustrative inputs; not a calibrated empirical ranking |
| PJM/ERCOT background anchors | [Retained source records](data/grid_validation_checks.csv) | Directional context, not calibration of regional scores |
| Microsoft FY2025 spending geography | [3 January 2025 company post](https://blogs.microsoft.com/on-the-issues/2025/01/03/the-golden-opportunity-for-american-ai/), [input record](data/scenario_assumptions.csv) | Approximately $80bn worldwide, more than half in the US; background only |

[Source admissibility](evidence/source_admissibility.csv) records which items are verified facts and which are synthetic or uncalibrated inputs. The public package excludes proprietary research extracts and unverified consensus snapshots; neither is needed to run the revised model.

[Original source notes](archive/2026-06-10/SOURCES.md) remain with the original public version. Use the current classifications and report when interpreting the revised outputs.
