# Measurement Definition Review

Review metric definitions for inconsistent denominators, units and measurement windows.

Run from repository root:

```sh
pip install -r agents/measurement-definition-review/requirements.txt
streamlit run agents/measurement-definition-review/app.py
```

Select Ollama (pull smollm2:135m locally) or OpenAI (set OPENAI_API_KEY). This is a model-assisted review workflow, not an autonomous integration. Supply evidence and review output manually. CI verification pending.

Awesome AI Agents • Curated by [Rayees Yousuf](https://github.com/RayeesYousufGenAi).
