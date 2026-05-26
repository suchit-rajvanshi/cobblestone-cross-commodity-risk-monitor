from pathlib import Path
import pandas as pd
from dotenv import load_dotenv
from src.data_sources import build_dataset
from src.metrics import calculate_metrics
from src.charts import make_storage_chart, make_clean_gas_cost_chart
from src.llm_brief import generate_brief
from src.config import OUTPUT_DIR


def main():
    load_dotenv()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    dataset = build_dataset()
    dataset.to_csv(OUTPUT_DIR / 'cleaned_dataset.csv', index=False)

    metrics = calculate_metrics(dataset)
    metrics.to_csv(OUTPUT_DIR / 'metrics_latest.csv', index=False)

    storage_chart = make_storage_chart(dataset)
    clean_gas_chart = make_clean_gas_cost_chart(dataset)

    brief = generate_brief(metrics)

    print('Monitor run complete')
    print(f'- Cleaned dataset: {OUTPUT_DIR / "cleaned_dataset.csv"}')
    print(f'- Metrics: {OUTPUT_DIR / "metrics_latest.csv"}')
    print(f'- Storage chart: {storage_chart}')
    print(f'- Clean gas chart: {clean_gas_chart}')
    print(f'- Daily brief: {OUTPUT_DIR / "daily_brief.md"}')


if __name__ == '__main__':
    main()
