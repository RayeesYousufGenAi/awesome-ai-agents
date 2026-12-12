# Candidate Onboarding Audit

Identify missing steps and follow-up actions; do not infer protected characteristics or make hiring decisions.

## Run from repository root

```sh
python -m pip install -r agents/candidate-onboarding-audit/requirements.txt
streamlit run agents/candidate-onboarding-audit/app.py
```

Choose Ollama (install and pull smollm2:135m locally) or OpenAI (set OPENAI_API_KEY). Paste anonymized onboarding statuses and requirements. Outputs require human review. No external actions are executed. Runtime verification pending CI.

Awesome AI Agents • Curated by [Rayees Yousuf](https://github.com/RayeesYousufGenAi).
