# Data-centre power constraints and flexibility economics

Industry mechanism and scenario research by **Yuyang Jiao**.

**Question:** when does shifting data-centre workloads reduce cost after completing the same work, and what limits the economic benefit?

In the synthetic case, moderate and high flexibility lower the full-period electricity bill by **1.9% / 4.6%**, while every policy completes **2,362 IT MWh**. Delay and control costs can erase the advantage. The project makes the trade-off inspectable rather than treating deferred work as avoided energy use.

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

The comparison includes **24 hours of arrivals plus a six-hour completion tail**. Savings are electricity-only, before assumed delay/control costs; they are not measured customer savings or daily benefits. The model separately records expired, shed and unfinished work. Default cases have none.

Supporting six-region/five-company screens remain illustrative research inputs. Tie-aware company results retain Vertiv/Eaton as an unambiguous top two in four of six weight cases, with boundary ties in two. The screens are not empirical investment rankings. Company earnings and valuation are examined separately in the [Vertiv project](https://github.com/YuyangJiaoCaelis/vertiv-industrial-technology-research).

## Reproduce the analysis

Python 3.10+; the simulation and tests use only the standard library.

```bash
python3 -B src/run_all.py
python3 -B src/build_report.py
python3 -B -m unittest discover -s tests -v
```

To regenerate the PDF:

```bash
python3 -m pip install -r requirements.txt
python3 src/render_report.py outputs/Public_Research_Note.md outputs/Data_Centre_Flexibility_Research_Note.pdf
```

Policy parameters are in `src/demand_response_scenario.py`; the published values are also recorded in `outputs/model_config.json`. Tests cover work conservation, price response, catch-up cost, deadlines, capacity, cost assumptions and ranking ties.

## Version

The [original public version](archive/2026-06-10/README.md) is preserved. Its old demand-response cost, peak and service-risk figures are superseded by the equal-work model. The current publication contains public-source context and explicit synthetic inputs; it requires no proprietary research extracts, licensed consensus or local-machine files.
