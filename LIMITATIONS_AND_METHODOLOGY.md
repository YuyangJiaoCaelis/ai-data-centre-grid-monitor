# Limitations And Methodology

This project supports research reasoning around AI data-centre power constraints. Its current scope is a reproducible scenario screen with illustrative outputs.

## What The Analysis Can Support

- Framing AI data-centre growth through demand, physical constraint and monetisation.
- Translating technical infrastructure constraints into research questions about regions and companies.
- Comparing scenario assumptions transparently.
- Identifying where deeper live-data and company-model work would have the highest value.

## Scope Boundaries

- Real-time grid stress requires live ISO feeds, market prices and regional load data.
- Stock recommendations require valuation, estimates, price context and compliance review.
- Company outperformance claims require earnings forecasts, valuation work and market-expectation analysis.
- Demand-response savings require operational validation, service-quality testing and revenue-impact analysis.

## Regional Grid Screen

The grid constraint module reads `data/regional_grid_scenarios.csv` and calculates an illustrative score using four inputs:

- AI data-centre load growth as a share of base peak load;
- reserve margin;
- average wholesale power price and volatility proxy;
- grid interconnection timeline.

Weights:

- 35% load pressure;
- 25% reserve-pressure proxy;
- 20% price-pressure proxy;
- 20% interconnection-pressure proxy.

The score is an ordinal screening tool. ERCOT and PJM should be described as the highest-priority validation set under these assumptions.

## Company Read-Through Screen

The company module reads `data/company_readthrough.csv` and calculates a heuristic score using four 1-5 inputs:

- AI data-centre exposure;
- backlog or order signal;
- margin resilience;
- policy and sustainability fit.

Weights:

- 35% AI data-centre exposure;
- 25% backlog or order signal;
- 20% margin resilience;
- 20% policy and sustainability fit.

The score makes assumptions explicit. It is a prioritisation aid, not a stock ranking.

## Demand-Response Scenario

The demand-response module reads `data/demand_response_inputs.csv` and compares three policies over one synthetic 24-hour profile:

- baseline operation;
- moderate flexibility;
- high flexibility.

The model uses fixed PUE, hourly base IT load, hourly grid price, hourly grid target, hourly carbon-intensity proxy and policy-specific reduction caps.

Deferred compute rescheduling is outside the current model. Cost and carbon outputs should therefore be described as within-scenario proxies.
