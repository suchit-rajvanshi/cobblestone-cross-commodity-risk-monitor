# Deliverable 2 - Daily Monitor Metrics

**Purpose:** create a small daily signal set that maps gas and carbon fundamentals into European power curve risk. I deliberately keep this to eight metrics so it can be checked every morning without becoming a dashboard that nobody reads.

| # | Metric | Calculation | Trading relevance | Signal logic |
|---:|---|---|---|---|
| 1 | EU gas storage fill % | Latest GIE AGSI+ EU aggregate | First check on physical cushion. Low storage means less tolerance for LNG/pipe disruption. | Below seasonal norm = power upside risk. |
| 2 | Storage gap vs seasonal norm | Current fill % minus five-year/seasonal norm | More useful than fill alone because seasonality matters. | Negative and widening = tighter gas balance. |
| 3 | Required injection pace to 90% | (90 - current fill) / days to Nov 1 | Converts policy/storage target into a daily hurdle. | Required pace above recent pace = higher restocking stress. |
| 4 | TTF front-month price and momentum | Latest TTF plus 1d/5d/20d changes | Direct fuel input into gas-fired marginal power generation. | Rising TTF = higher clean gas cost. |
| 5 | EUA price and momentum | Latest EUA plus 1d/5d/20d changes | Carbon is the second cost layer for thermal power. | Rising EUA = higher fossil generation cost. |
| 6 | Clean gas generation cost | TTF / efficiency + EUA x emissions factor / efficiency | The cleanest bridge from gas + carbon to power curve risk. | Above power forwards = margin pressure / repricing risk. |
| 7 | Winter power premium | Winter baseload vs next-year benchmark | Shows whether the curve is pricing near-term adequacy stress. | Rising winter premium = market is paying for scarcity. |
| 8 | LNG / pipeline flow risk score | Composite of LNG sendout, flow outages, flow deltas | Captures the physical supply route risk behind TTF moves. | Higher score = supply shock transmission risk. |

## My daily read template

1. Start with storage: is Europe rebuilding fast enough?
2. Check whether TTF confirms or contradicts that physical signal.
3. Add EUA: is carbon reinforcing or softening thermal generation cost?
4. Translate into clean gas cost and compare with power forwards/day-ahead.
5. State one trading implication and one thing that would change the view.

## Latest snapshot from included run

| Metric | Latest value | Signal |
|---|---:|---|
| EU storage fill | 38.2% | Tight |
| Storage gap vs seasonal norm | -13.8 pp | Tight |
| Required injection pace to 90% | 0.326 pp/day | Watch |
| TTF front-month | €47.08/MWh | Bullish |
| EUA price | €78.23/t | Supportive |
| Clean gas cost proxy | €125.8/MWh | Bullish |
| Winter power premium | >20% vs 2027 benchmark | Bullish winter risk |
| LNG / flow risk score | 0.76 / 0.65 | Watch |

