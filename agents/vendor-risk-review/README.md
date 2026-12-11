# Vendor Risk Review

Identify evidence gaps, risk severity, mitigating controls and approval conditions.

## Run from repository root

```sh
python -m pip install -r agents/vendor-risk-review/requirements.txt
streamlit run agents/vendor-risk-review/app.py
```

Choose Ollama (install and pull smollm2:135m locally) or OpenAI (set OPENAI_API_KEY). Paste vendor questionnaire and contract constraints. Outputs require human review. No external actions are executed. Runtime verification pending CI.

Awesome AI Agents • Curated by [Rayees Yousuf](https://github.com/RayeesYousufGenAi).
