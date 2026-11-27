# Data-centre power constraints and flexibility economics

Industry research by **Yuyang Jiao**.

Shifting data-centre workloads to cheaper hours can reduce the electricity bill. This study tests how much of that benefit remains after the deferred work is completed and delay and control costs are included.

In the synthetic case, moderate and high flexibility lower the full-period electricity bill by **1.9% / 4.6%**, while every policy completes **2,362 IT MWh**. The economic benefit depends on how much it costs to make the work wait.

Information cutoff: **10 June 2026**. Method revised **27 November 2026**.

## Read the research

- **[Research report](outputs/Public_Research_Note.md)** - equal-work comparison, energy economics and implications for industry research.
- **[Download the PDF](outputs/Data_Centre_Flexibility_Research_Note.pdf)**.
- [Simulation results](outputs/demand_response_summary.csv), [hourly accounting](outputs/demand_response_trace.csv) and [delay/control-cost sensitivity](outputs/customer_cost_sensitivity.csv).
- [Sources](SOURCES.md) and [method](LIMITATIONS_AND_METHODOLOGY.md).

## Findings

| Result | Moderate flexibility | High flexibility |
| --- | --- | --- |
| Electricity-bill reduction, full simulation | $4,407.05 (1.9%) | $10,601.75 (4.6%) |
| Peak facility-demand reduction | 2.562 MW | 6.344 MW |
| Completed IT work | 2,362 MWh | 2,362 MWh |
| Queue delay | 920.58 IT MWh-hours | 1,730.89 IT MWh-hours |

The comparison covers **24 hours of arrivals plus a six-hour completion tail**. The figures above measure electricity-bill reductions over the full 30-hour simulation, before delay and control costs. All default cases finish the work within the deadline. The model also records expired, shed and unfinished work when constraints bind.

These electricity savings leave a limited allowance for delay: with zero control cost, the break-even values are **$4.79 / $6.13 per IT MWh-hour**. The report follows that economic constraint through to the customer and contract evidence an investor would need. Illustrative regional and company screens remain as supporting research. The companion [Vertiv project](https://github.com/YuyangJiaoCaelis/vertiv-industrial-technology-research) examines earnings, cash flow and valuation.

## Reproduce the analysis

Python 3.10+; the simulation and tests use only the standard library.

```bash
python3 -B src/run_all.py
```

The command also runs the model tests. The report is maintained as a research document; after changing inputs, review its figures and interpretation against the new results. To render it as a PDF:

```bash
python3 -m pip install -r requirements.txt
python3 src/render_report.py outputs/Public_Research_Note.md outputs/Data_Centre_Flexibility_Research_Note.pdf
```

Policy parameters are in `src/demand_response_scenario.py`; the published values are also recorded in `outputs/model_config.json`. Tests cover work conservation, price response, catch-up cost, deadlines, capacity, cost assumptions and ranking ties.

## Version

The November revision accounts for the cost of completing deferred work, deadlines and capacity, and replaces the earlier cost, peak and service-risk estimates. The [original public version](archive/2026-06-10/README.md) remains in the archive. All inputs needed to run the current model are included in this repository.
