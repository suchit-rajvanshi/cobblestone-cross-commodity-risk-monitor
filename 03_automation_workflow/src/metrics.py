import pandas as pd
from datetime import datetime
from .config import CCGT_EFFICIENCY, GAS_EMISSIONS_TCO2_PER_MWH_TH, EU_STORAGE_TARGET_PCT, STORAGE_TARGET_DATE


def clean_gas_cost(ttf_eur_mwh: float, eua_eur_t: float) -> float:
    fuel = ttf_eur_mwh / CCGT_EFFICIENCY
    carbon = eua_eur_t * GAS_EMISSIONS_TCO2_PER_MWH_TH / CCGT_EFFICIENCY
    return fuel + carbon


def calculate_metrics(df: pd.DataFrame) -> pd.DataFrame:
    latest = df.iloc[-1]
    target_date = datetime.fromisoformat(STORAGE_TARGET_DATE)
    today = pd.to_datetime(latest['date']).to_pydatetime()
    days_to_target = max((target_date - today).days, 1)
    required_injection = (EU_STORAGE_TARGET_PCT - latest['eu_gas_storage_fill_pct']) / days_to_target

    metrics = [
        {
            'metric': 'EU storage fill',
            'latest_value': f"{latest['eu_gas_storage_fill_pct']:.1f}%",
            'raw_value': latest['eu_gas_storage_fill_pct'],
            'signal': 'Tight' if latest['storage_gap_to_norm_pp'] < -5 else 'Balanced',
            'market_link': 'Gas',
            'why_it_matters': 'Physical cushion for winter; lower storage raises sensitivity to supply shocks.'
        },
        {
            'metric': 'Storage gap vs norm',
            'latest_value': f"{latest['storage_gap_to_norm_pp']:.1f} pp",
            'raw_value': latest['storage_gap_to_norm_pp'],
            'signal': 'Tight' if latest['storage_gap_to_norm_pp'] < 0 else 'Comfortable',
            'market_link': 'Gas',
            'why_it_matters': 'Seasonal context: fill level is only meaningful against the time of year.'
        },
        {
            'metric': 'Required injection pace to 90%',
            'latest_value': f"{required_injection:.3f} pp/day",
            'raw_value': required_injection,
            'signal': 'Watch',
            'market_link': 'Gas',
            'why_it_matters': 'Daily hurdle needed to hit the winter storage target.'
        },
        {
            'metric': 'TTF front-month',
            'latest_value': f"EUR {latest['ttf_front_month_eur_mwh']:.2f}/MWh",
            'raw_value': latest['ttf_front_month_eur_mwh'],
            'signal': 'Bullish fuel input',
            'market_link': 'Gas/Power',
            'why_it_matters': 'Main fuel input for gas-fired marginal generation.'
        },
        {
            'metric': 'EUA price',
            'latest_value': f"EUR {latest['eua_eur_t']:.2f}/t",
            'raw_value': latest['eua_eur_t'],
            'signal': 'Supportive cost input',
            'market_link': 'Carbon/Power',
            'why_it_matters': 'Carbon cost adds to the marginal cost of fossil generation.'
        },
        {
            'metric': 'Clean gas cost proxy',
            'latest_value': f"EUR {latest['clean_gas_cost_eur_mwh']:.1f}/MWh",
            'raw_value': latest['clean_gas_cost_eur_mwh'],
            'signal': 'Power curve support',
            'market_link': 'Power',
            'why_it_matters': 'Direct bridge from gas + carbon to power stack economics.'
        },
        {
            'metric': 'LNG disruption risk score',
            'latest_value': f"{latest['lng_disruption_risk_score_0_1']:.2f}",
            'raw_value': latest['lng_disruption_risk_score_0_1'],
            'signal': 'Watch',
            'market_link': 'Gas',
            'why_it_matters': 'Proxy for flexible supply risk; production version should use LNG sendout and flow deltas.'
        },
        {
            'metric': 'Pipeline flow risk score',
            'latest_value': f"{latest['pipeline_flow_risk_score_0_1']:.2f}",
            'raw_value': latest['pipeline_flow_risk_score_0_1'],
            'signal': 'Watch',
            'market_link': 'Gas',
            'why_it_matters': 'Captures physical route risk that can transmit quickly into TTF.'
        },
    ]
    return pd.DataFrame(metrics)
