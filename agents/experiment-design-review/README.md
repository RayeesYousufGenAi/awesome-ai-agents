# Experiment Design Review

Identify confounders, propose measurement plan and stopping rules; distinguish assumptions from evidence.

## Run from repository root

```sh
python -m pip install -r agents/experiment-design-review/requirements.txt
streamlit run agents/experiment-design-review/app.py
```

Choose Ollama (install and pull smollm2:135m locally) or OpenAI (set OPENAI_API_KEY). Paste hypothesis, metrics, sample and constraints. Outputs require human review. No external actions are executed. Runtime verification pending CI.

Awesome AI Agents • Curated by [Rayees Yousuf](https://github.com/RayeesYousufGenAi).
