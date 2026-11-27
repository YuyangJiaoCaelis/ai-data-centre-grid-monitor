# Model notes

## Workload and electricity accounting

A synthetic 24-hour arrival profile is followed by a six-hour completion tail. Every policy uses a 160 MW IT-capacity limit, PUE of 1.22 and six-hour deadline. Tail prices and grid targets repeat the first six hours. Price or soft grid-target pressure can trigger deferral; due work takes priority within hard capacity. The hourly trace records incoming, completed, deferred, expired, shed and unfinished work.

Electricity cost includes catch-up processing. At fixed PUE, equal completed work consumes equal total facility energy; shifting consumption changes the bill through hourly prices. Due work may exceed the soft grid target within the capacity limit. Queue delay combines delayed IT energy and waiting time, in IT MWh-hours.

Net benefit deducts assumed delay costs, control costs and the value of unfinished work from electricity savings. A customer application would require workload data and applicable tariffs or PPA terms, including demand charges, flexibility payments and equipment wear. The [research report](outputs/Public_Research_Note.md) discusses the resulting commercial questions.

## Run the calculations

Python 3.10+; the simulation uses the standard library. From the repository root:

```bash
python3 -B src/run_all.py
```

This reproduces the policy summaries, hourly trace, cost sensitivities and saved configuration in `outputs/`. Policy assumptions are defined in `src/demand_response_scenario.py`. To check workload conservation, catch-up costs, capacity, deadlines and price response:

```bash
python3 -B -m unittest discover -s tests -v
```

## Update the report

The report is an authored Markdown document. Review its numbers and conclusions after changing model inputs. To produce the PDF:

```bash
python3 -m pip install -r requirements.txt
python3 src/render_report.py outputs/Public_Research_Note.md outputs/Data_Centre_Flexibility_Research_Note.pdf
```

[Sources and related research](SOURCES.md) document the input basis. Earlier regional and company screens remain in the [original archive](archive/2026-06-10/README.md) and repository history.
