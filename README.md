# Data-centre flexibility: electricity savings and delay costs

**Yuyang Jiao | Industry research**  
Information cutoff: **10 June 2026**. Revised **27 November 2026**.

How much value remains when a data centre shifts work to cheaper electricity hours? I modelled workload scheduling under capacity and deadline constraints, including the electricity needed to complete deferred work and the economic cost of waiting.

In a synthetic case, moderate and high flexibility reduce the full-period electricity bill by **1.9% and 4.6%**, while all policies complete the same **2,362 IT MWh**. Those savings support delay costs of up to **$4.79 and $6.13 per IT MWh-hour**, respectively, before control costs. At an assumed delay cost of $5, moderate flexibility becomes uneconomic and high flexibility retains a small surplus.

The research identifies the workload, pricing and contract conditions that determine whether flexibility creates value for customers. It then considers the evidence needed to connect customer adoption to equipment suppliers' earnings.

## Research and calculations

**[Read the report](outputs/Public_Research_Note.md)** · **[PDF](outputs/Data_Centre_Flexibility_Research_Note.pdf)** · **[Results](outputs/demand_response_summary.csv)**

[Cost sensitivities](outputs/customer_cost_sensitivity.csv) show how delay and control costs affect the result. The repository includes the hourly inputs, simulation code and [workload trace](outputs/demand_response_trace.csv). [Model notes](METHOD.md) explain the assumptions and run commands; [sources](SOURCES.md) distinguish background research from simulation inputs.

Companion research: [Vertiv earnings, cash flow and valuation](https://github.com/YuyangJiaoCaelis/vertiv-industrial-technology-research).

The revision uses the June information set. The [original research](https://github.com/YuyangJiaoCaelis/ai-data-centre-grid-monitor/blob/c613a9deb4b963d7e02c0a086dd83a38efd2164f/archive/2026-06-10/README.md) is preserved in repository history.
