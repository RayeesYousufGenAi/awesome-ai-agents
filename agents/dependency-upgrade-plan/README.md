# Dependency Upgrade Plan

Compare supplied dependency versions and release notes; propose staged compatibility tests.

Run from repository root:

```sh
pip install -r agents/dependency-upgrade-plan/requirements.txt
streamlit run agents/dependency-upgrade-plan/app.py
```

Select Ollama (pull smollm2:135m locally) or OpenAI (set OPENAI_API_KEY). This is a model-assisted review workflow, not an autonomous integration. Supply evidence and review output manually. CI verification pending.

Awesome AI Agents • Curated by [Rayees Yousuf](https://github.com/RayeesYousufGenAi).
