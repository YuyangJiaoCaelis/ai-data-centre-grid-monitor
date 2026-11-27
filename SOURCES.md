# Sources and assumptions

Information cutoff: **10 June 2026**. Revised **27 November 2026**.

| Input | Evidence | Use |
| --- | --- | --- |
| Hourly load, price, carbon intensity and grid target | [Included profile](data/demand_response_inputs.csv) | Synthetic scenario inputs |
| Capacity, PUE, deadlines and flexibility policies | [Simulation](src/demand_response_scenario.py), [saved configuration](outputs/model_config.json) | Modelling assumptions |
| Customer delay and control costs | [Cost sensitivity](outputs/customer_cost_sensitivity.csv) | Assumed costs varied to establish break-even conditions |
| Data-centre investment context | [Microsoft, 3 January 2025](https://blogs.microsoft.com/on-the-issues/2025/01/03/the-golden-opportunity-for-american-ai/) | Approximately $80bn of planned FY2025 spending globally, with more than half in the US; background context |

All simulation inputs are included. Workload, prices and customer costs have not been calibrated to a measured customer operation. [Model notes](METHOD.md) explain the scheduling and cost accounting.

## Related research and credits

[gridstatus/gridstatus](https://github.com/gridstatus/gridstatus), licensed under BSD-3-Clause, provides access to electricity-market data and informed consideration of possible empirical extensions. The published model uses the included synthetic profile.

[PeacLab/FlexDC-Sim](https://github.com/peaclab/flexdc-sim), licensed under BSD-3-Clause, informed the research topic of data-centre demand response. The simulation here is a separate implementation using Python's standard library.
