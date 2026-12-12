# Release Rollback Readiness

Identify irreversible steps, data compatibility risks and missing rollback validation gates.

Run from repository root:

```sh
pip install -r agents/release-rollback-readiness/requirements.txt
streamlit run agents/release-rollback-readiness/app.py
```

Paste release plan and rollback procedure. Select local Ollama (pull smollm2:135m first) or OpenAI (set OPENAI_API_KEY). Review outputs manually; no external actions are performed. Runtime verification pending.

Awesome AI Agents • Curated by [Rayees Yousuf](https://github.com/RayeesYousufGenAi).
