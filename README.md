# AI Data-Centre Grid Constraint & Industrial Technology Monitor

This repository contains a reproducible Python scenario screen for analysing how AI data-centre power demand can translate into regional grid constraints, demand-response trade-offs and Industrial Technology company read-throughs.

The project is designed as a public-source research exercise. It uses official energy/grid evidence, public company disclosures and transparent scenario inputs. It does not use proprietary research extracts, licensed consensus, live ISO feeds or non-public company information.

## Research Question

When AI data-centre power demand becomes a physical deployment constraint, which regions and Industrial Technology suppliers deserve deeper follow-up research?

## What The Toolkit Builds

1. **Regional grid screen**  
   Scores six illustrative power-market regions using data-centre load pressure, reserve pressure, power-price pressure and interconnection timelines.

2. **Company read-through screen**  
   Scores selected Industrial Technology companies using AI data-centre exposure, backlog/order evidence, margin resilience and policy/sustainability fit.

3. **Demand-response scenario**  
   Simulates a synthetic 24-hour AI data-centre profile across baseline, moderate flexibility and high-flexibility cases.

## Current Outputs

- `outputs/grid_stress_summary.csv`
- `outputs/company_readthrough_scores.csv`
- `outputs/demand_response_summary.csv`
- `outputs/demand_response_trace.csv`
- `outputs/robustness_checks.csv`
- `outputs/Public_Research_Note.md`
- `figures/grid_stress_by_region.png`
- `figures/company_readthrough_scores.png`
- `figures/demand_response_power_trace.png`
- `figures/demand_response_tradeoff.png`

## Headline Results

- Texas/ERCOT and Northern Virginia/PJM screen as the highest-priority regional validation set under the current assumptions.
- Vertiv and Eaton screen as the highest public-company read-throughs under the current scoring framework.
- The 24-hour demand-response scenario shows a 15.4 MW peak-load reduction under moderate flexibility and 30.7 MW under high flexibility, with higher service-risk indicators as flexibility increases.

## How To Run

Install dependencies:

```bash
python3 -m pip install -r requirements.txt
```

Generate outputs:

```bash
python3 src/run_all.py
```

Validate outputs:

```bash
python3 src/validate_outputs.py
```

## Scope Boundary

This project is a scenario screen and research-prioritisation tool. It is not a live grid forecast, stock recommendation, valuation model or investment advice. Formal investment work would require live ISO data, historical backtesting, licensed consensus, segment-level company modelling and compliance review.
