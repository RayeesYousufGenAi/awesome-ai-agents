# CSV Schema Drift

Compare column names, inferred types and missing fields; propose a backward-compatible migration.

Run from repository root:

```sh
pip install -r agents/csv-schema-drift/requirements.txt
streamlit run agents/csv-schema-drift/app.py
```

Paste two CSV headers and sample rows. Select local Ollama (pull smollm2:135m first) or OpenAI (set OPENAI_API_KEY). Review outputs manually; no external actions are performed. Runtime verification pending.

Awesome AI Agents • Curated by [Rayees Yousuf](https://github.com/RayeesYousufGenAi).
