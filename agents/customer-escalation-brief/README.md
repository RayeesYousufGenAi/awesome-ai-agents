# Customer Escalation Brief

Summarize impact, commitments, open questions, owners and next update draft.

## Run from repository root

```sh
python -m pip install -r agents/customer-escalation-brief/requirements.txt
streamlit run agents/customer-escalation-brief/app.py
```

Choose Ollama (install and pull smollm2:135m locally) or OpenAI (set OPENAI_API_KEY). Paste customer issue history and commitments. Outputs require human review. No external actions are executed. Runtime verification pending CI.

Awesome AI Agents • Curated by [Rayees Yousuf](https://github.com/RayeesYousufGenAi).
