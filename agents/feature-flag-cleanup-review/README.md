# Feature Flag Cleanup Review

Review flag inventory, rollout state and dependencies; identify candidates for manual cleanup.

Run from repository root:

```sh
pip install -r agents/feature-flag-cleanup-review/requirements.txt
streamlit run agents/feature-flag-cleanup-review/app.py
```

Select Ollama (pull smollm2:135m locally) or OpenAI (set OPENAI_API_KEY). This is a model-assisted review workflow, not an autonomous integration. Supply evidence and review output manually. CI verification pending.

Awesome AI Agents • Curated by [Rayees Yousuf](https://github.com/RayeesYousufGenAi).
