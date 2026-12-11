# Email Deliverability Review

Review supplied bounce codes and authentication results; prioritize legitimate deliverability fixes.

Run from repository root:

```sh
pip install -r agents/email-deliverability-review/requirements.txt
streamlit run agents/email-deliverability-review/app.py
```

Select Ollama (pull smollm2:135m locally) or OpenAI (set OPENAI_API_KEY). This is a model-assisted review workflow, not an autonomous integration. Supply evidence and review output manually. CI verification pending.

Awesome AI Agents • Curated by [Rayees Yousuf](https://github.com/RayeesYousufGenAi).
