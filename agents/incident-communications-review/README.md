# Incident Communications Review

Review incident notification drafts for verified facts, uncertainty and appropriate audience.

Run from repository root:

```sh
pip install -r agents/incident-communications-review/requirements.txt
streamlit run agents/incident-communications-review/app.py
```

Select Ollama (pull smollm2:135m locally) or OpenAI (set OPENAI_API_KEY). This is a model-assisted review workflow, not an autonomous integration. Supply evidence and review output manually. CI verification pending.

Awesome AI Agents • Curated by [Rayees Yousuf](https://github.com/RayeesYousufGenAi).
