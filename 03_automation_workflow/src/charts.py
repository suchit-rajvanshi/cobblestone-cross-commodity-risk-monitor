from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from .config import CHART_DIR, CCGT_EFFICIENCY, GAS_EMISSIONS_TCO2_PER_MWH_TH


def make_storage_chart(df: pd.DataFrame) -> Path:
    CHART_DIR.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(7.2, 4.1))
    ax.plot(df['date'], df['eu_gas_storage_fill_pct'], label='Storage fill %', linewidth=2.2)
    ax.plot(df['date'], df['eu_gas_storage_seasonal_norm_pct'], label='Seasonal norm proxy', linewidth=1.7, linestyle='--')
    ax.set_title('EU gas storage: current fill vs seasonal comfort')
    ax.set_ylabel('% full')
    ax.grid(True, alpha=.22)
    ax.legend(frameon=False, fontsize=8)
    fig.autofmt_xdate()
    fig.tight_layout()
    path = CHART_DIR / 'storage_vs_norm.png'
    fig.savefig(path, bbox_inches='tight')
    plt.close(fig)
    return path


def make_clean_gas_cost_chart(df: pd.DataFrame) -> Path:
    CHART_DIR.mkdir(parents=True, exist_ok=True)
    latest = df.iloc[-1]
    scenarios = pd.DataFrame({
        'scenario': ['Relief', 'Current', 'Gas stress', 'Carbon rally', 'Combined stress'],
        'ttf': [38, latest['ttf_front_month_eur_mwh'], 60, latest['ttf_front_month_eur_mwh'], 60],
        'eua': [70, latest['eua_eur_t'], 82, 90, 90],
    })
    scenarios['fuel_cost'] = scenarios['ttf'] / CCGT_EFFICIENCY
    scenarios['carbon_cost'] = scenarios['eua'] * GAS_EMISSIONS_TCO2_PER_MWH_TH / CCGT_EFFICIENCY
    scenarios['total'] = scenarios['fuel_cost'] + scenarios['carbon_cost']

    fig, ax = plt.subplots(figsize=(7.2, 4.1))
    x = np.arange(len(scenarios))
    ax.bar(x, scenarios['fuel_cost'], label='Gas fuel cost')
    ax.bar(x, scenarios['carbon_cost'], bottom=scenarios['fuel_cost'], label='Carbon cost')
    ax.set_xticks(x)
    ax.set_xticklabels(scenarios['scenario'], rotation=20, ha='right')
    ax.set_ylabel('EUR/MWh power')
    ax.set_title('Clean gas generation cost proxy')
    ax.legend(frameon=False, fontsize=8)
    ax.grid(axis='y', alpha=.22)
    fig.tight_layout()
    path = CHART_DIR / 'clean_gas_cost_stack.png'
    fig.savefig(path, bbox_inches='tight')
    plt.close(fig)
    return path
