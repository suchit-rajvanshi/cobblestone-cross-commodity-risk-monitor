import json
import os
from datetime import datetime
from pathlib import Path
import pandas as pd
from .config import OUTPUT_DIR


def build_prompt(metrics: pd.DataFrame) -> str:
    return f"""You are supporting a European power trading desk.

Use only the metrics below. Do not invent data.

Write a concise daily brief with this structure:
1. One-line risk call
2. Gas tightness
3. Carbon signal
4. Power curve implication
5. What I would watch tomorrow

Metrics JSON:
{json.dumps(metrics.to_dict(orient='records'), indent=2)}

Rules:
- Maximum 230 words.
- Use numbers where available.
- If a signal is uncertain, say so.
- Sound like an analyst, not a press release.
"""


def template_brief(metrics: pd.DataFrame) -> str:
    lookup = {row['metric']: row['latest_value'] for _, row in metrics.iterrows()}
    return f"""# Daily Cross-Commodity Brief

**Risk call:** I would keep a bullish winter power risk bias, but treat it as a monitored risk rather than a blind directional call.

**Gas tightness:** EU storage is {lookup.get('EU storage fill')} and the gap to norm is {lookup.get('Storage gap vs norm')}. That is not immediate shortage, but it leaves less shock absorption if LNG, pipeline flows or weather disappoint.

**Carbon signal:** EUA is {lookup.get('EUA price')}. Carbon is reinforcing thermal generation cost rather than offsetting the gas move.

**Power curve implication:** The clean gas cost proxy is {lookup.get('Clean gas cost proxy')}. This keeps the winter/front-curve exposed to upside risk, especially in gas-dependent markets.

**Tomorrow's watch:** storage injections, TTF momentum, EUA auction tone, LNG/flow headlines and whether winter power keeps its premium versus later-dated contracts.
"""


def generate_brief(metrics: pd.DataFrame) -> str:
    prompt = build_prompt(metrics)
    use_llm = os.getenv('USE_LLM', 'false').lower() == 'true' and os.getenv('OPENAI_API_KEY')
    if use_llm:
        try:
            from openai import OpenAI
            client = OpenAI()
            response = client.chat.completions.create(
                model=os.getenv('LLM_MODEL', 'gpt-4o-mini'),
                messages=[{'role': 'user', 'content': prompt}],
                temperature=0.2,
            )
            output = response.choices[0].message.content
        except Exception as exc:
            output = template_brief(metrics) + f"\n\n<!-- LLM call failed, used template fallback: {exc} -->"
    else:
        output = template_brief(metrics)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUTPUT_DIR / 'daily_brief.md').write_text(output, encoding='utf-8')
    log = {
        'timestamp_utc': datetime.utcnow().isoformat(timespec='seconds') + 'Z',
        'mode': 'live_llm' if use_llm else 'template_fallback',
        'prompt': prompt,
        'output': output,
    }
    with open(OUTPUT_DIR / 'prompt_log.jsonl', 'a', encoding='utf-8') as f:
        f.write(json.dumps(log) + '\n')
    return output
