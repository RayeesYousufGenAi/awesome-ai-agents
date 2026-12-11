# Renewal Risk Review

Review contract renewal dates, usage and customer concerns; identify evidence-backed renewal risks.

Run from repository root:

```sh
pip install -r agents/renewal-risk-review/requirements.txt
streamlit run agents/renewal-risk-review/app.py
```

Select Ollama (pull smollm2:135m locally) or OpenAI (set OPENAI_API_KEY). This is a model-assisted review workflow, not an autonomous integration. Supply evidence and review output manually. CI verification pending.

Awesome AI Agents • Curated by [Rayees Yousuf](https://github.com/RayeesYousufGenAi).
