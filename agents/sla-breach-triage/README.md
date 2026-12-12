# SLA Breach Triage

Calculate urgency from supplied targets; prioritize breached tickets, explain assumptions and propose escalation owners.

## Run from repository root

```sh
python -m pip install -r agents/sla-breach-triage/requirements.txt
streamlit run agents/sla-breach-triage/app.py
```

Choose Ollama (install and pull smollm2:135m locally) or OpenAI (set OPENAI_API_KEY). Paste ticket ages, SLA targets and impact. Outputs require human review. No external actions are executed. Runtime verification pending CI.

Awesome AI Agents • Curated by [Rayees Yousuf](https://github.com/RayeesYousufGenAi).
