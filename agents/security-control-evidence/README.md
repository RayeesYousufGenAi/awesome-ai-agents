# Security Control Evidence

Map supplied control requirements to evidence and identify unverified controls.

Run from repository root:

```sh
pip install -r agents/security-control-evidence/requirements.txt
streamlit run agents/security-control-evidence/app.py
```

Select Ollama (pull smollm2:135m locally) or OpenAI (set OPENAI_API_KEY). This is a model-assisted review workflow, not an autonomous integration. Supply evidence and review output manually. CI verification pending.

Awesome AI Agents • Curated by [Rayees Yousuf](https://github.com/RayeesYousufGenAi).
