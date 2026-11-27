# Data-centre flexibility: electricity savings and delay costs

Yuyang Jiao | Industry research

Information available by **10 June 2026**. Revised **27 November 2026**.

Shifting data-centre workloads to cheaper hours creates value when electricity savings cover the cost of waiting and operating the controls. In a synthetic case, moderate and high flexibility reduce the full-period electricity bill by **1.9% and 4.6%**, while completing the same **2,362 IT MWh** of work. At an assumed delay cost of $5 per IT MWh-hour, moderate flexibility produces a small net loss and high flexibility retains about $1,947 before control costs. Workload economics therefore place a meaningful constraint on the commercial opportunity.

For equipment suppliers, attractive demand depends on customers retaining enough benefit to pay for a flexibility solution. Electricity-price spreads create the initial saving; deadlines, spare capacity and the value of timely completion determine the amount available.

## Completing deferred work changes the comparison

I compare equal completed work across 24 hours of arrivals and a six-hour completion period. Every policy uses 160 MW IT capacity, PUE of 1.22 and a six-hour deadline. Tail prices and grid targets repeat the first six hours. Including that period captures the electricity cost of catching up. [Inputs](../data/demand_response_inputs.csv); [policy assumptions](../METHOD.md#policy-inputs).

Moderate and high flexibility defer work when electricity prices or demand relative to the grid target are high. Processing resumes when prices fall or deadlines approach. Due work takes priority within IT capacity, including when it pushes facility demand above the soft grid target.

| Full 30-hour simulation | Baseline | Moderate | High |
| --- | --- | --- | --- |
| Completed IT work, MWh | 2,362 | 2,362 | 2,362 |
| Electricity bill, USD | 231,681.66 | 227,274.61 | 221,079.91 |
| Bill reduction, USD | 0.00 | 4,407.05 | 10,601.75 |
| Peak facility demand, MW | 153.720 | 151.158 | 147.376 |
| Queue delay, IT MWh-hours | 0.00 | 920.58 | 1,730.89 |

Source: [simulation results](demand_response_summary.csv). All three default policies complete the workload within the deadline.

Equal completed work and fixed PUE imply equal facility energy. Savings arise from shifting consumption to cheaper hours. After catch-up demand, peak reductions are **2.562 MW and 6.344 MW**. The [hourly trace](demand_response_trace.csv) records the processing schedule and bill.

Less spare capacity or shorter deadlines can force catch-up at expensive hours or leave work unfinished. Whether a customer can achieve the modelled saving therefore depends on the scheduling freedom of its workload.

## Delay costs determine how much of the saving survives

Higher flexibility saves more electricity cost while creating more waiting: queue delay rises from 920.58 to 1,730.89 IT MWh-hours. This measure combines delayed work and waiting time. Valuing each IT MWh-hour of delay allows the cost of postponed completion to be deducted from the electricity saving alongside control costs.

With zero control cost, electricity savings cover a delay value of approximately **$4.79 per IT MWh-hour for moderate flexibility and $6.13 for high flexibility**. Dividing each policy's saving by its queue delay gives these break-even values. Customers whose work loses more value while waiting would exhaust the energy benefit; a control fee reduces the allowance further.

| Assumed delay value, USD / IT MWh-hour | Control cost, USD | Moderate net benefit, USD | High net benefit, USD |
| --- | --- | --- | --- |
| 0 | 0 | 4,407.05 | 10,601.75 |
| 5 | 0 | -195.85 | 1,947.32 |
| 5 | 5,000 | -5,195.85 | -3,052.68 |
| 10 | 0 | -4,798.75 | -6,707.10 |

Source: [cost sensitivity](customer_cost_sensitivity.csv). Costs apply to the full simulation. The default cases have no unfinished work.

At $5 per IT MWh-hour, moderate flexibility has crossed its break-even point. High flexibility retains a modest surplus, which a $5,000 control cost absorbs in full. A larger reduction in the electricity bill can consequently coexist with an unattractive net return. Customers need sufficient scheduling freedom and low implementation costs to retain a worthwhile benefit.

Actual tariffs or power purchase agreements would also affect the preferred schedule. Demand charges and flexibility payments can increase the value of changing consumption, while equipment wear and service-delay costs reduce it. Customer workload and deadline data, together with those contract terms, are needed to establish whether the break-even conditions are achievable.

## Implications for equipment suppliers

Demand for controls and enabling equipment is most compelling where customers retain a meaningful surplus after paying for the solution. Evidence of adoption on those terms would support a supplier's revenue opportunity. Converting adoption into an earnings estimate then requires the solution price, order timing, delivery capacity, margins and payment terms.

Grid-connection delays raise a separate timing question. Equipment may be delivered before energisation, with revenue and cash recognised at different contractual milestones. Those terms determine whether a delay affects backlog, shipments or collections. The companion [Vertiv analysis](https://github.com/YuyangJiaoCaelis/vertiv-industrial-technology-research) examines the earnings, funding and valuation implications.

Electricity savings of $4.4k-$10.6k across the simulation leave a limited budget for waiting and controls. I would prioritise uses with enough scheduling freedom to preserve that surplus, then assess supplier margins on the resulting orders. Profitable customer adoption would support a stronger earnings case.

Model assumptions and calculation instructions are in the [model notes](../METHOD.md); [sources and related research](../SOURCES.md) document the input basis.
