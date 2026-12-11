# Supplier Capacity Review

Compare available capacity against demand, identify bottlenecks and propose contingency scenarios.

Run from repository root:

```sh
pip install -r agents/supplier-capacity-review/requirements.txt
streamlit run agents/supplier-capacity-review/app.py
```

Paste supplier capacity, commitments and forecast demand. Select local Ollama (pull smollm2:135m first) or OpenAI (set OPENAI_API_KEY). Review outputs manually; no external actions are performed. Runtime verification pending.

Awesome AI Agents • Curated by [Rayees Yousuf](https://github.com/RayeesYousufGenAi).
