# Workforce Coverage Review

Compare aggregate shift staffing with required coverage; flag understaffed intervals without individual selection.

Run from repository root:

```sh
pip install -r agents/workforce-coverage-review/requirements.txt
streamlit run agents/workforce-coverage-review/app.py
```

Select Ollama (pull smollm2:135m locally) or OpenAI (set OPENAI_API_KEY). This is a model-assisted review workflow, not an autonomous integration. Supply evidence and review output manually. CI verification pending.

Awesome AI Agents • Curated by [Rayees Yousuf](https://github.com/RayeesYousufGenAi).
