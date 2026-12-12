# Subscription Churn Review

Group cancellation drivers, distinguish rates from counts and propose measurable retention experiments.

Run from repository root:

```sh
pip install -r agents/subscription-churn-review/requirements.txt
streamlit run agents/subscription-churn-review/app.py
```

Paste anonymized cancellation reasons and cohort totals. Select local Ollama (pull smollm2:135m first) or OpenAI (set OPENAI_API_KEY). Review outputs manually; no external actions are performed. Runtime verification pending.

Awesome AI Agents • Curated by [Rayees Yousuf](https://github.com/RayeesYousufGenAi).
