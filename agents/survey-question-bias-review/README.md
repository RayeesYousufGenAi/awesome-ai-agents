# Survey Question Bias Review

Identify leading, ambiguous and double-barreled questions in a supplied questionnaire.

Run from repository root:

```sh
pip install -r agents/survey-question-bias-review/requirements.txt
streamlit run agents/survey-question-bias-review/app.py
```

Select Ollama (pull smollm2:135m locally) or OpenAI (set OPENAI_API_KEY). This is a model-assisted review workflow, not an autonomous integration. Supply evidence and review output manually. CI verification pending.

Awesome AI Agents • Curated by [Rayees Yousuf](https://github.com/RayeesYousufGenAi).
