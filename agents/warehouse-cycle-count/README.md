# Warehouse Cycle Count

Reconcile physical and recorded counts, flag unexplained adjustments and propose recount priorities.

Run from repository root:

```sh
pip install -r agents/warehouse-cycle-count/requirements.txt
streamlit run agents/warehouse-cycle-count/app.py
```

Paste count discrepancies and stock records. Select local Ollama (pull smollm2:135m first) or OpenAI (set OPENAI_API_KEY). Review outputs manually; no external actions are performed. Runtime verification pending.

Awesome AI Agents • Curated by [Rayees Yousuf](https://github.com/RayeesYousufGenAi).
