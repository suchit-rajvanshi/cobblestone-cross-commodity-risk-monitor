from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / 'data'
OUTPUT_DIR = BASE_DIR.parent / 'outputs'
CHART_DIR = OUTPUT_DIR / 'charts'

CCGT_EFFICIENCY = 0.50
GAS_EMISSIONS_TCO2_PER_MWH_TH = 0.202
EU_STORAGE_TARGET_PCT = 90.0
STORAGE_TARGET_DATE = '2026-11-01'
