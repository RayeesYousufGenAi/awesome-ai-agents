# Queue Backlog Review

Classify backlog by age, dependencies and priority; identify bottlenecks.

Run from repository root:

```sh
pip install -r agents/queue-backlog-review/requirements.txt
streamlit run agents/queue-backlog-review/app.py
```

Select Ollama (pull smollm2:135m locally) or OpenAI (set OPENAI_API_KEY). This is a model-assisted review workflow, not an autonomous integration. Supply evidence and review output manually. CI verification pending.

Awesome AI Agents • Curated by [Rayees Yousuf](https://github.com/RayeesYousufGenAi).
