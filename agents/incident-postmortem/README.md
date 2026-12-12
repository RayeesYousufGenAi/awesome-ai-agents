# Incident Postmortem

Separate facts from hypotheses; produce timeline, contributing factors, corrective actions and verification criteria.

## Run from repository root

```sh
python -m pip install -r agents/incident-postmortem/requirements.txt
streamlit run agents/incident-postmortem/app.py
```

Choose Ollama (install and pull smollm2:135m locally) or OpenAI (set OPENAI_API_KEY). Paste incident timeline and observed impact. Outputs require human review. No external actions are executed. Runtime verification pending CI.

Awesome AI Agents • Curated by [Rayees Yousuf](https://github.com/RayeesYousufGenAi).
