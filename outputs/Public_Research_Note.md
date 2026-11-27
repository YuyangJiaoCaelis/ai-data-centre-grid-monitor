# Data-centre flexibility: value after completing the work

Yuyang Jiao | Industry mechanism and scenario research

Information cutoff: **10 June 2026**. Method revised: **27 November 2026**.

## Research conclusion

**Load deferral can lower electricity cost, but the value is conditional on completing the same work and on the cost of delay.** In the synthetic case, moderate and high flexibility reduce the full-period bill by **$4,407 / $10,602 (1.9% / 4.6%)**, with all policies completing **2,362 IT MWh**. Assumed delay and control costs can erase that advantage. This is a mechanism result rather than observed customer savings.

The useful investment question is when power constraints create a valuable operating response, and what additional evidence is needed before that response changes a company forecast. A regional constraint score or a large hypothetical energy benefit is insufficient by itself. The companion [Vertiv research](https://github.com/YuyangJiaoCaelis/vertiv-industrial-technology-research) separately connects company evidence to earnings, cash flow and valuation.

## 1. An equal-work comparison

The simulation uses a synthetic 24-hour stream of incoming IT work and a six-hour completion tail. Every policy faces the same 160 MW IT capacity, fixed PUE of 1.22 and six-hour deadline. Tail electricity prices, carbon intensities and grid targets repeat the first six hours of the synthetic profile. These are explicit scenario choices, not measured operating conditions.

Moderate and high policies can defer flexible work in response to price thresholds or pressure against a soft facility-grid target. Due work receives priority and may exceed the soft target; the hard IT-capacity limit still applies. The model records deferred, completed, expired, shed and terminal unfinished work separately. Costs include the energy used when work is eventually completed.

| Measure | Baseline | Moderate | High |
| --- | --- | --- | --- |
| Completed IT work, MWh | 2,362 | 2,362 | 2,362 |
| Full-period electricity bill, USD | 231,681.66 | 227,274.61 | 221,079.91 |
| Electricity bill reduction, USD | 0.00 | 4,407.05 | 10,601.75 |
| Peak facility demand, MW | 153.720 | 151.158 | 147.376 |
| Deferred work, IT MWh | 0.00 | 174.33 | 328.90 |
| Queue delay, IT MWh-hours | 0.00 | 920.58 | 1,730.89 |

All default policies finish the same 2,362 IT MWh with no expired, shed or terminal unfinished work. At fixed PUE, total facility energy is unchanged: the electricity benefit comes from changing when energy is consumed, not from deleting work. Moderate/high peak-demand reductions are **2.562 / 6.344 MW**, after accounting for catch-up demand. The results cover the entire 30-hour horizon and are not daily savings.

The [hourly trace](demand_response_trace.csv) makes the work queue and electricity bill inspectable. A shorter completion horizon or a capacity shortage exposes unfinished work rather than reporting it as a saving. Lower price triggers change the scheduling decisions, and larger flexibility does not guarantee better economics in every input profile.

## 2. From electricity savings to economic value

The default electricity-only comparison assigns zero monetary cost to queue delay and control. Real economics require those costs to be considered. The model's queue-delay statistic measures delayed IT energy multiplied by waiting time; it is not an SLA-failure probability. The cost sensitivity applies an assumed constant value per IT MWh-hour and a separate fixed control cost.

Net benefit = electricity-bill reduction - delay cost - control cost - cost of unfinished work.

The default cases have no unfinished work, so their sensitivity is driven by the first three terms:

| Delay value, USD / IT MWh-hour | Control cost, USD | Moderate net benefit, USD | High net benefit, USD |
| --- | --- | --- | --- |
| 0 | 0 | 4,407.05 | 10,601.75 |
| 5 | 0 | -195.85 | 1,947.32 |
| 5 | 5,000 | -5,195.85 | -3,052.68 |
| 10 | 0 | -4,798.75 | -6,707.10 |

At $5 per IT MWh-hour of assumed delay cost and no control fee, the moderate policy's energy advantage is already eliminated. The high policy retains about $1,947 before control cost; a $5,000 control cost turns that negative. These examples show why an energy-saving percentage is not sufficient evidence of customer ROI. The assumed costs are not calibrated to actual workloads or customer contracts.

The simulation does not include a customer's retail tariff or PPA, demand charges, demand-response payments, equipment wear or measured service-value loss. Wholesale-style synthetic prices cannot be read directly as a customer's bill. The next evidence that would change the economic conclusion is workload/deadline data, the applicable tariff and payment terms, and a defensible value for waiting or unfinished work.

## 3. What the regional and company screens can establish

The repository also retains six-region and five-company illustrative screens as supporting research tools. Their inputs are subjective or geographically/time-incompletely aligned; they do not establish measured local grid stress or stock rankings. All company margin-resilience inputs equal four, so that dimension cannot discriminate between companies.

Tie-aware sensitivity gives Vertiv/Eaton an unambiguous top two in **four of six** company-weighting cases. **Two cases have a boundary tie.** Equal weights tie Eaton, Delta and Schneider for second; policy-heavy weights tie Delta and Schneider for second. Input-order changes no longer decide the winner. Regional-input perturbations can change priorities rather than forcing the original top pair to remain fixed.

These screens organise questions for further diligence. Company earnings depend on equipment delivery, revenue recognition, pricing, capacity and payment milestones. Grid energisation delays are not automatically equipment-revenue delays, nor does a high synthetic score establish that a supplier is attractively valued.

## 4. Sources, method changes and interpretation

The load/price profile is explicitly [synthetic](../data/demand_response_inputs.csv); policy parameters are recorded in [model_config.json](model_config.json). [Source admissibility](../evidence/source_admissibility.csv) distinguishes verified background facts from illustrative inputs. The separately retained PJM/ERCOT background checks do not calibrate the regional scores.

One source correction concerns Microsoft's planned FY2025 spending: the approximately $80bn amount was **global**, with more than half expected in the United States. It was not an $80bn US-only figure. [Microsoft, 3 January 2025](https://blogs.microsoft.com/on-the-issues/2025/01/03/the-golden-opportunity-for-american-ai/). This is background context, not a parameter used to produce the scheduling savings.

The November revision adds completion of deferred work, tail billing, effective price triggers and explicit deadline/capacity accounting. It replaces the former uncalibrated service-risk proxy with observable queue statistics, and treats ranking ties explicitly. Historical outputs are retained in [the archive](../archive/2026-06-10/README.md), but their cost, peak and risk figures are superseded.

The [tests](../tests/test_models.py) exercise work conservation, tail costs, capacity shortfalls, deadlines, price response, economic costs, ties, row-order invariance and source labels. [Run instructions](../README.md) reproduce the published numeric tables with the standard Python library. No proprietary research extracts, licensed consensus or local-machine files are required.
