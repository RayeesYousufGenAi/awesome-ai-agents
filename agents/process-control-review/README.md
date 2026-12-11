# Process Control Review

Map process steps to stated controls and identify missing evidence or segregation of duties.

Run from repository root:

```sh
pip install -r agents/process-control-review/requirements.txt
streamlit run agents/process-control-review/app.py
```

Select Ollama (pull smollm2:135m locally) or OpenAI (set OPENAI_API_KEY). This is a model-assisted review workflow, not an autonomous integration. Supply evidence and review output manually. CI verification pending.

Awesome AI Agents • Curated by [Rayees Yousuf](https://github.com/RayeesYousufGenAi).
