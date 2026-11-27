# Method and interpretation

The central comparison holds completed work constant. A synthetic 24-hour arrival profile is followed by a six-hour completion tail, with a 160 MW IT-capacity limit, PUE 1.22 and six-hour deadline. Tail inputs repeat the first six hours. Price or soft grid-target pressure can trigger deferral; due work is prioritised within hard capacity. The trace records incoming, deferred, completed, expired, shed and unfinished work.

Electricity cost includes catch-up processing. At fixed PUE, completing the same IT work consumes the same total facility energy, while time-varying prices can change the bill. Due work may exceed the soft grid target within the hard IT-capacity limit. Queue delay measures waiting time multiplied by delayed IT energy, in IT MWh-hours.

Net economics deduct assumed delay costs, control costs and the value of unfinished work from the electricity benefit. These costs are varied in the sensitivity analysis. Applying the model to a customer would require calibration to workload data and retail/PPA terms, plus demand charges, flexibility payments and equipment wear.

The regional and company screens use weighted ordinal inputs. Ties at the second-place boundary are included, results are invariant to input order, and input changes may alter priorities. Subjective assessments and differing geographic/time coverage limit comparisons. The screens help organise research questions; earnings and valuation require company-specific analysis.

The original public model and outputs are preserved in `archive/2026-06-10/`. Current interpretation follows [the research note](outputs/Public_Research_Note.md), [source classifications](evidence/source_admissibility.csv) and [tests](tests/test_models.py).
