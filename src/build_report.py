"""Build the public mechanism note from the equal-work simulation outputs."""
import csv
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def read(name):return list(csv.DictReader((ROOT/'outputs'/name).open()))
def table(headers,rows):
    return '\n'.join(['| '+' | '.join(headers)+' |','| '+' | '.join(['---']*len(headers))+' |']+['| '+' | '.join(map(str,r))+' |' for r in rows])
def main():
    rows=read('demand_response_summary.csv');base,mod,high=rows
    metrics=[('Completed IT work, MWh','completed_it_mwh',0),('Full-period electricity bill, USD','bill_including_catchup_usd',2),('Electricity bill reduction, USD','electricity_bill_difference_usd',2),('Peak facility demand, MW','peak_facility_mw',3),('Deferred work, IT MWh','new_deferred_it_mwh',2),('Queue delay, IT MWh-hours','delay_it_mwh_hours',2)]
    results=table(['Measure','Baseline','Moderate','High'],[[label]+[f'{float(r[k]):,.{digits}f}' for r in rows] for label,k,digits in metrics])
    economics=read('customer_cost_sensitivity.csv')
    costs=[]
    for delay,control in [(0,0),(5,0),(5,5000),(10,0)]:
        found=[next(r for r in economics if r['policy']==p and float(r['assumed_delay_value_usd_per_it_mwh_hour'])==delay and float(r['assumed_control_cost_usd'])==control) for p in ['Moderate','High']]
        costs.append([str(delay),f'{control:,}']+[f"{float(r['assumed_net_benefit_usd']):,.2f}" for r in found])
    ct=table(['Delay value, USD / IT MWh-hour','Control cost, USD','Moderate net benefit, USD','High net benefit, USD'],costs)
    text=f'''# Data-centre flexibility: electricity savings and delay costs

Yuyang Jiao | Industry research

Information cutoff: **10 June 2026**. Method revised: **27 November 2026**.

## Research conclusion

**The value of shifting workloads depends on whether cheaper electricity outweighs the cost of waiting and control.** In this synthetic case, moderate and high flexibility reduce the full-period electricity bill by **$4,407 / $10,602 (1.9% / 4.6%)**, with all policies completing **2,362 IT MWh**. At an assumed delay cost of $5 per IT MWh-hour, the moderate policy already loses its economic advantage. The high policy retains about $1,947 before control cost.

I use the model to identify the operating conditions under which workload flexibility has value. Applying the result to an investment case requires customer workload data, contract terms and evidence of how the benefit reaches a supplier's earnings. The companion [Vertiv research](https://github.com/YuyangJiaoCaelis/vertiv-industrial-technology-research) examines earnings, cash flow and valuation at company level.

## 1. An equal-work comparison

The simulation uses a synthetic 24-hour stream of incoming IT work and a six-hour completion tail. Every policy faces the same assumed 160 MW IT capacity, fixed PUE of 1.22 and six-hour deadline. Electricity prices, carbon intensities and grid targets during the tail repeat the first six hours of the synthetic profile.

Moderate and high policies can defer flexible work in response to price thresholds or pressure against a soft facility-grid target. Due work receives priority and may exceed the soft target; the hard IT-capacity limit still applies. The model records deferred, completed, expired, shed and terminal unfinished work separately. Costs include the energy used when work is eventually completed.

{results}

All default policies finish the same 2,362 IT MWh with no expired, shed or terminal unfinished work. At fixed PUE, they consume the same total facility energy. The bill falls because consumption moves to cheaper hours. Moderate/high peak-demand reductions are **2.562 / 6.344 MW**, including catch-up demand. All results cover the full 30-hour simulation.

The [hourly trace](demand_response_trace.csv) records the queue, completed work and electricity bill. A shorter completion horizon or a capacity shortage leaves unfinished work, which is reported separately and can be assigned a cost. Price thresholds also change the schedule, so the value of greater flexibility depends on the load and price profile.

## 2. From electricity savings to economic value

The electricity-only comparison starts with zero delay and control costs. I then vary both to test the net benefit. Queue delay measures delayed IT energy multiplied by waiting time, in IT MWh-hours. The sensitivity assigns a constant value to each IT MWh-hour and adds a fixed control cost. These values are assumptions that a customer study would need to calibrate.

Net benefit = electricity-bill reduction - delay cost - control cost - cost of unfinished work.

The default cases have no unfinished work, so their sensitivity is driven by the first three terms:

{ct}

At $5 per IT MWh-hour of assumed delay cost, the moderate policy produces a small net loss before any control fee. The high policy retains about $1,947, which is fully absorbed by a $5,000 control cost. The economic decision therefore depends on the value of the delayed work as well as the electricity-price spread.

A customer-level assessment would replace the synthetic prices with the applicable retail tariff or PPA and add demand charges, demand-response payments, equipment wear and the value of service delays. Workload and deadline data would establish how much flexibility is actually available. These are the main evidence gaps between this simulation and a customer investment decision.

## 3. Regional and company screens

Illustrative screens of six regions and five companies help organise further research. Their inputs combine subjective assessments and observations from different geographic areas and periods, which limits comparisons. All companies receive a margin-resilience score of four, leaving that dimension with no effect on their relative ranking.

Vertiv and Eaton occupy the top two places in **four of six** company-weighting cases. **Two cases have a tie at the second-place boundary.** Equal weights tie Eaton, Delta and Schneider for second; policy-heavy weights tie Delta and Schneider for second. The calculation retains all companies tied at the boundary. Changes to regional inputs can also change the order of priorities.

To develop a company view, I would trace the effect of power constraints through equipment delivery, revenue recognition, pricing, capacity and payment milestones. The relevant contract terms determine whether a grid-connection delay changes a supplier's revenue or cash flow. Earnings forecasts and valuation then establish the investment implications.

## 4. Sources, method changes and interpretation

The [synthetic load and price profile](../data/demand_response_inputs.csv) and [policy parameters](model_config.json) contain the simulation inputs. The [source register](../evidence/source_admissibility.csv) classifies background facts and modelling assumptions. PJM/ERCOT records provide context for power constraints; the regional scores remain illustrative.

Microsoft's planned FY2025 data-centre spending was approximately **$80bn globally**, with more than half expected in the United States. This provides context for the scale and geography of demand. The scheduling results use the synthetic inputs above. [Microsoft, 3 January 2025](https://blogs.microsoft.com/on-the-issues/2025/01/03/the-golden-opportunity-for-american-ai/).

The November revision adds completion of deferred work, tail billing, price triggers and deadline/capacity accounting. It records queue statistics and includes ties in the company screens. The current report uses these revised results. Earlier cost, peak and service-risk estimates remain with the original model in [the archive](../archive/2026-06-10/README.md).

The [tests](../tests/test_models.py) cover work conservation, tail costs, capacity shortfalls, deadlines, price response, economic costs, ties, row-order invariance and source labels. The repository includes the inputs and [run instructions](../README.md) needed to reproduce the tables with the standard Python library.
'''
    (ROOT/'outputs/Public_Research_Note.md').write_text(text)
    print('Updated public Grid note.')

if __name__=='__main__':main()
