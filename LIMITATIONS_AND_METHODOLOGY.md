# Method and interpretation

The central comparison holds completed work constant. A synthetic 24-hour arrival profile is followed by a six-hour completion tail, with a 160 MW IT-capacity limit, PUE 1.22 and six-hour deadline. Tail inputs repeat the first six hours. Price or soft grid-target pressure can trigger deferral; due work is prioritised within hard capacity. The trace records incoming, deferred, completed, expired, shed and unfinished work.

Electricity cost includes catch-up processing. At fixed PUE, completing the same IT work consumes the same total facility energy, while time-varying prices can change the bill. A soft grid target is not a hard capacity limit. Queue delay measures IT MWh-hours and is not an SLA failure probability.

Net economics deduct assumed delay costs, control costs and the value of unfinished work from the electricity benefit. Those costs are sensitivities, not customer-calibrated estimates. Retail/PPA terms, demand charges, flexibility payments and equipment wear are outside this case.

The regional and company screens use weighted ordinal inputs. Ties at the second-place boundary are included, results are invariant to input order, and input changes may alter priorities. Inputs are not aligned measurements of comparable geographic/time units; company scores are not expected returns or earnings forecasts.

The original public model and outputs are preserved in `archive/2026-06-10/`. Current interpretation follows [the research note](outputs/Public_Research_Note.md), [source classifications](evidence/source_admissibility.csv) and [tests](tests/test_models.py).
