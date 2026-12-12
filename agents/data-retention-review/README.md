# Data Retention Review

Map records to retention requirements, flag gaps and recommend review actions without legal conclusions.

## Run from repository root

```sh
python -m pip install -r agents/data-retention-review/requirements.txt
streamlit run agents/data-retention-review/app.py
```

Choose Ollama (install and pull smollm2:135m locally) or OpenAI (set OPENAI_API_KEY). Paste data inventory and stated retention policy. Outputs require human review. No external actions are executed. Runtime verification pending CI.

Awesome AI Agents • Curated by [Rayees Yousuf](https://github.com/RayeesYousufGenAi).
