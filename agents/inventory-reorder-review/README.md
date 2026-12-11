# Inventory Reorder Review

Calculate suggested reorder quantities from supplied data, identify stockout risk and explain assumptions.

## Run from repository root

```sh
python -m pip install -r agents/inventory-reorder-review/requirements.txt
streamlit run agents/inventory-reorder-review/app.py
```

Choose Ollama (install and pull smollm2:135m locally) or OpenAI (set OPENAI_API_KEY). Paste stock, demand, lead times and reorder rules. Outputs require human review. No external actions are executed. Runtime verification pending CI.

Awesome AI Agents • Curated by [Rayees Yousuf](https://github.com/RayeesYousufGenAi).
