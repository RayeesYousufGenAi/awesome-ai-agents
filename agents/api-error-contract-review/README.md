# Api Error Contract Review

Compare documented error responses with supplied examples and identify inconsistent status or schema behavior.

Run from repository root:

```sh
pip install -r agents/api-error-contract-review/requirements.txt
streamlit run agents/api-error-contract-review/app.py
```

Select Ollama (pull smollm2:135m locally) or OpenAI (set OPENAI_API_KEY). This is a model-assisted review workflow, not an autonomous integration. Supply evidence and review output manually. CI verification pending.

Awesome AI Agents • Curated by [Rayees Yousuf](https://github.com/RayeesYousufGenAi).
