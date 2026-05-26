# European Cross-Commodity Risk Pack: Gas + Carbon -> Power Curve Implications

**Candidate:** Suchit Rajvanshi  
**Email:** s.rajvanshi1@lse.ac.uk  
**Case:** Junior Market Analyst, Cobblestone Energy  
**Snapshot date:** 2026-05-26

## My one-line read

I would describe the current set-up as **not a crisis base case, but a market with poor shock absorption**. EU gas storage is rebuilding from a low base, TTF has moved higher, and carbon is still expensive enough to keep the clean gas generation cost elevated. For a power trader, the main risk is that a gas shock or slower storage injection pace gets priced into winter power before the physical shortage is obvious.

## The dashboard I would put in front of the desk

| Indicator | Latest | My signal | Why it matters for power |
|---|---:|---|---|
| EU gas storage | 38.2% full | Tight | Buffer is lower than normal, so supply disruptions matter more. |
| Storage vs norm | -13.8 pp | Tight | The market needs a faster rebuild to avoid winter anxiety. |
| TTF front-month | EUR 47.08/MWh | Bullish fuel input | Directly raises gas-fired marginal generation cost. |
| EUA price | EUR 78.23/t | Supportive cost input | Carbon keeps thermal generation expensive. |
| Clean gas cost proxy | EUR 125.8/MWh | Power curve support | Converts gas + carbon into a power-stack number. |
| Winter power premium | >20% vs 2027 benchmark | Winter risk | Backwardation suggests near-winter adequacy concern. |

## Chart 1 - Gas storage rebuild path

![EU gas storage rebuild path](../outputs/charts/chart_1_eu_gas_storage_rebuild_path.png)

The useful question is not only "what is storage today?" but **how hard the remaining rebuild is**. At 38.2% full versus a seasonal norm near 52%, Europe needs roughly 0.326 percentage points per day to reach 90% by 1 November. That is why TTF can carry risk premium even before a physical shortage is visible.

## Chart 2 - Clean gas cost stack

![Clean gas cost stack](../outputs/charts/chart_2_clean_gas_cost_stack.png)

With a 50% efficient CCGT and a gas emissions factor of 0.202 tCO2/MWh(th), the current clean gas cost proxy is about EUR 125.8/MWh. I use this as a bridge from gas and carbon into power: if TTF rises or EUA rallies, the power curve has to decide whether to absorb that higher marginal cost through price, spreads, or volatility.

## Gas tightness view

My gas read is **moderately tight and asymmetric to the upside**. Storage is not empty, but it is below comfort. The risk is path dependency: if LNG availability, pipeline flows or weather disappoint during the injection season, the market may need higher prices to ration gas demand and pull in cargoes. That matters most for countries where gas can still set the marginal power price in tight hours.

## Carbon signal

Carbon is not the main shock today, but it is an important **second cost layer**. EUA prices around EUR 78.23/t add roughly EUR 31.6/MWh to a 50% efficient gas plant. Policy also matters: revised 2026 auction calendars include Social Climate Fund volumes and can still be adjusted for the Market Stability Reserve, so the allowance supply signal should stay on the monitor.

## Power curve implication

I would not present this as a simple "buy power" recommendation. My view is more specific: **winter and front-curve power should retain upside risk premium while gas storage is below norm and clean gas cost remains elevated**. Day-ahead power can still soften on high-wind or high-solar days, but the curve is more sensitive to the fuel/carbon stack and security-of-supply narrative.

## What would change my mind

1. Storage injections catch up for 2-3 weeks and the gap to norm narrows materially.  
2. LNG disruption risk falls and TTF loses momentum.  
3. EUA weakens enough to cut the carbon component of clean gas cost.  
4. Weather improves hydro and renewable availability, reducing gas burn.  
5. Winter power stops widening versus later-dated contracts.

## Monitor metrics

The repeatable monitor has eight daily metrics: storage fill, storage gap to norm, required injection pace to target, TTF front-month, EUA price, clean gas cost, winter power premium, and LNG/flow risk score. These are deliberately simple because a daily desk tool should be fast, explainable and auditable.

## Automation and AI design

The Python workflow ingests public data or fallback CSVs, calculates the metrics, generates charts, and writes a short daily brief. The LLM is used only after the metrics are calculated. It is a reporting layer, not the source of truth. Prompts and outputs are logged in JSONL so the analyst can review what was said, what numbers were used and whether the model introduced anything unsupported.

## Sources used for the snapshot

- Reuters, 26 May 2026, European winter power premium and gas storage tightness.
- Trading Economics, 26 May 2026, TTF and EUA price snapshot.
- European Commission / EEX, 2026 EU ETS auction calendar update.
- GIE AGSI+ API documentation, ENTSOG Transparency API documentation, ENTSO-E / entsoe-py documentation.

## Assumptions

- CCGT efficiency: 50%.
- Gas emissions factor: 0.202 tCO2/MWh thermal.
- Clean gas cost is a proxy, not a full power price forecast.
- The fallback dataset is included so the workflow runs without private API keys; production use should replace fallback values with API pulls.
