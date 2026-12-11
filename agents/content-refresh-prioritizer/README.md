# Content Refresh Prioritizer

Prioritize existing pages using supplied traffic decay, accuracy and update effort.

Run from repository root:

```sh
pip install -r agents/content-refresh-prioritizer/requirements.txt
streamlit run agents/content-refresh-prioritizer/app.py
```

Select Ollama (pull smollm2:135m locally) or OpenAI (set OPENAI_API_KEY). This is a model-assisted review workflow, not an autonomous integration. Supply evidence and review output manually. CI verification pending.

Awesome AI Agents • Curated by [Rayees Yousuf](https://github.com/RayeesYousufGenAi).
