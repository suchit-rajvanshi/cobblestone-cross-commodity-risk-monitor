# Cobblestone Cross-Commodity Risk Monitor

This is a small, reproducible monitor for the case study theme:

**European Cross-Commodity Risk Pack: Gas + Carbon -> Power Curve Implications**

The workflow pulls or loads public gas, carbon and power market inputs, calculates desk metrics, generates charts and writes a short daily brief.

## Why I built it this way

I wanted the case to be useful for a trading desk rather than a static essay. The monitor focuses on a few numbers that actually move the power view:

- gas storage and the rebuild path into winter;
- TTF as the fuel-cost input;
- EUA as the carbon-cost input;
- clean gas generation cost as the bridge into power;
- winter power premium as the market's expression of scarcity risk.

## Quick start

```bash
cd 03_automation_workflow
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python run_monitor.py
```

The script will run immediately using the included fallback dataset. This is intentional: it lets the reviewer reproduce the outputs without private API keys.

## Optional live data keys

Copy `.env.example` to `.env` and add keys if available:

```bash
cp .env.example .env
```

- `GIE_API_KEY` for AGSI+ gas storage data.
- `ENTSOE_API_KEY` for ENTSO-E day-ahead prices through entsoe-py.
- `OPENAI_API_KEY` and `USE_LLM=true` for live LLM generation.

## Outputs

The script writes outputs into the root `outputs/` folder:

- `cleaned_dataset.csv`
- `metrics_latest.csv`
- `charts/storage_vs_norm.png`
- `charts/clean_gas_cost_stack.png`
- `daily_brief.md`
- `prompt_log.jsonl`

## Source design

The production version should use:

- GIE AGSI+ for gas storage;
- ENTSOG Transparency Platform for gas flows;
- ENTSO-E Transparency Platform or Ember for day-ahead power prices;
- EEX / European Commission for EU ETS auction calendar context;
- market-price provider or manually controlled CSV for TTF and EUA if no licensed feed is available.

## AI control

The LLM is deliberately downstream of the metric calculation. It is not allowed to invent numbers. The prompt asks it to use only the metrics provided, and every prompt/output is logged in JSONL.
