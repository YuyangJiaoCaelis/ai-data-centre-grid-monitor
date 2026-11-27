# Data-centre flexibility: electricity savings and delay costs

Yuyang Jiao | Industry research

Information available by **10 June 2026**. Revised **27 November 2026**.

In this model, shifting data-centre workloads to cheaper hours creates value when the electricity saving covers the cost of waiting and operating the controls. In the synthetic case, moderate and high flexibility reduce the full-period electricity bill by **1.9% and 4.6%** while completing the same **2,362 IT MWh** of work. Once delay is assigned a value of $5 per IT MWh-hour, the moderate policy produces a small net loss and the high policy retains about $1,947 before control costs. The commercial opportunity therefore depends as much on the workload as on the electricity-price spread.

This matters to investment research because power constraints can encourage spending on flexibility without ensuring an attractive customer return. A useful analysis needs to establish what work can move, what it costs to move it, and who captures the resulting benefit. The simulation addresses the first two questions under explicit assumptions. It then identifies the customer and contract evidence needed to connect those economics to an equipment supplier's earnings.

## Completing deferred work changes the comparison

Deferring work reduces consumption during the initial operating period. The cost comparison also needs to include the electricity consumed when that work is completed. Otherwise, a policy can appear economical simply because part of its workload remains outstanding. I therefore follow a synthetic 24-hour stream of arrivals through a further six-hour completion period, with the same 160 MW IT capacity, PUE of 1.22 and six-hour deadline under every policy. Prices and grid targets in the completion period repeat the first six hours of the profile. [Simulation inputs](../data/demand_response_inputs.csv); [policy assumptions](model_config.json).

The moderate and high policies defer a flexible portion of arriving work when prices or demand relative to the grid target are high. The queue is then processed when prices fall or deadlines approach. Due work receives priority within the IT-capacity limit, even if this takes facility demand above the soft grid target. That trade-off is central to the exercise: a policy must eventually accommodate the work it has delayed.

| Full 30-hour simulation | Baseline | Moderate | High |
| --- | --- | --- | --- |
| Completed IT work, MWh | 2,362 | 2,362 | 2,362 |
| Electricity bill, USD | 231,681.66 | 227,274.61 | 221,079.91 |
| Bill reduction, USD | 0.00 | 4,407.05 | 10,601.75 |
| Peak facility demand, MW | 153.720 | 151.158 | 147.376 |
| Queue delay, IT MWh-hours | 0.00 | 920.58 | 1,730.89 |

Source: [simulation results](demand_response_summary.csv). All three default policies complete the workload within the deadline.

Because the completed work and PUE are equal, total facility energy is also equal. The saving comes from moving consumption to cheaper hours. Including catch-up demand leaves peak reductions of **2.562 MW and 6.344 MW**. The [hourly trace](demand_response_trace.csv) shows where the work moves and how the eventual consumption affects the bill.

This also explains why more flexibility can become less useful when operating conditions change. Capacity shortages leave less room to catch up; shorter deadlines may force the queue to be processed at an expensive hour. The model records expired, shed and unfinished work so those outcomes remain visible. The default results consequently describe one feasible schedule under the supplied load and price profile. Their value to a customer depends on whether a similar schedule is available in practice.

## Delay costs determine how much of the saving survives

The high-flexibility policy delivers a larger reduction in the electricity bill and also creates more waiting. Queue delay rises from 920.58 to 1,730.89 IT MWh-hours between the moderate and high cases. This measure combines the quantity of delayed work with the time it waits, allowing the economic sensitivity to distinguish a brief postponement from a longer queue. I apply an assumed cost per IT MWh-hour and a separate control cost to the electricity saving.

With zero control cost, the break-even delay value is approximately **$4.79 per IT MWh-hour for moderate flexibility and $6.13 for high flexibility**. These are calculated by dividing each policy's electricity saving by its queue delay. They express the customer question in a useful form: how much value can the workload lose while waiting before the energy benefit is exhausted? A fixed control fee reduces that allowance further.

| Assumed delay value, USD / IT MWh-hour | Control cost, USD | Moderate net benefit, USD | High net benefit, USD |
| --- | --- | --- | --- |
| 0 | 0 | 4,407.05 | 10,601.75 |
| 5 | 0 | -195.85 | 1,947.32 |
| 5 | 5,000 | -5,195.85 | -3,052.68 |
| 10 | 0 | -4,798.75 | -6,707.10 |

Source: [cost sensitivity](customer_cost_sensitivity.csv). Costs apply to the full simulation. The default cases have no unfinished work.

At $5 per IT MWh-hour, the moderate policy has already crossed its break-even point. The high policy retains a modest surplus, which a $5,000 control cost absorbs in full. This progression explains why a larger electricity saving can still be commercially unattractive. The workload's tolerance for waiting and the cost of implementing the schedule determine how much of the headline benefit reaches the customer.

A customer assessment would therefore start with workload and deadline data. It would also replace the synthetic prices with the applicable tariff or power purchase agreement and include demand charges, flexibility payments, equipment wear and service-delay costs. Those terms can change both the size of the saving and the preferred schedule. The current model helps identify the relevant sensitivities and break-even values while leaving their customer-specific calibration open.

## The implication for equipment suppliers

For an investor, the next step is to establish how these customer economics affect purchasing decisions. Workload flexibility may support demand for controls or other enabling equipment where the customer retains a worthwhile net benefit. The relevant evidence would be adoption under actual operating constraints, the price of the solution and the supplier's share of the benefit. Translating that demand into earnings then requires order timing, delivery capacity, margins and payment terms.

The same discipline applies to grid-connection delays. Equipment can be ordered and delivered at different stages of a project, and revenue recognition depends on the contract. A delayed connection can therefore affect backlog, shipment timing or cash collection through different channels. I would establish those milestones before using regional power constraints to change a supplier forecast. The companion [Vertiv analysis](https://github.com/YuyangJiaoCaelis/vertiv-industrial-technology-research) follows this question through quarterly earnings, customer funding and valuation.

Under the default profile, the available electricity saving is $4.4k-$10.6k over the complete simulation. The break-even delay values show how easily that benefit can be consumed by the work's own economics. I would prioritise customer use cases with enough scheduling freedom to retain a meaningful surplus after delay and control costs. Evidence that customers adopt those solutions on profitable terms would then support a stronger supplier earnings case.

## Supporting research and scope

The repository also retains illustrative screens of six regions and five companies. Subjective inputs and differing geographic and time coverage limit their use. Vertiv and Eaton occupy the top two places in four of six company-weighting cases, with ties at the second-place boundary in the other two. I use these screens to organise diligence questions; the investment argument in this note rests on the workload and cost analysis. [Screen assumptions and interpretation](../LIMITATIONS_AND_METHODOLOGY.md).

Public sources provide the industry context. Microsoft's January 2025 announcement, for example, described approximately $80bn of planned FY2025 data-centre investment globally, with more than half in the United States. The simulation uses its own synthetic profile, documented alongside the [source register](../SOURCES.md). [Microsoft announcement](https://blogs.microsoft.com/on-the-issues/2025/01/03/the-golden-opportunity-for-american-ai/).

The November revision accounts for deferred-work completion, tail electricity cost, capacity and deadlines. The [tests](../tests/test_models.py) check the work accounting and scheduling behaviour, and the [run instructions](../README.md) reproduce the published tables. Earlier estimates remain with the [original public version](../archive/2026-06-10/README.md).
