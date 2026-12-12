# Employee Offboarding Checklist

Review anonymized offboarding requirements and completed actions for access and asset handover gaps.

Run from repository root:

```sh
pip install -r agents/employee-offboarding-checklist/requirements.txt
streamlit run agents/employee-offboarding-checklist/app.py
```

Select Ollama (pull smollm2:135m locally) or OpenAI (set OPENAI_API_KEY). This is a model-assisted review workflow, not an autonomous integration. Supply evidence and review output manually. CI verification pending.

Awesome AI Agents • Curated by [Rayees Yousuf](https://github.com/RayeesYousufGenAi).
