# Log Redaction Review

Review sanitized log samples for potentially sensitive fields and propose redaction rules.

Run from repository root:

```sh
pip install -r agents/log-redaction-review/requirements.txt
streamlit run agents/log-redaction-review/app.py
```

Select Ollama (pull smollm2:135m locally) or OpenAI (set OPENAI_API_KEY). This is a model-assisted review workflow, not an autonomous integration. Supply evidence and review output manually. CI verification pending.

Awesome AI Agents • Curated by [Rayees Yousuf](https://github.com/RayeesYousufGenAi).
