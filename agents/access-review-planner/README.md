# Access Review Planner

Flag excess privileges and orphaned access; propose least privilege review actions without executing changes.

## Run from repository root

```sh
python -m pip install -r agents/access-review-planner/requirements.txt
streamlit run agents/access-review-planner/app.py
```

Choose Ollama (install and pull smollm2:135m locally) or OpenAI (set OPENAI_API_KEY). Paste roles, permissions and business requirements. Outputs require human review. No external actions are executed. Runtime verification pending CI.

Awesome AI Agents • Curated by [Rayees Yousuf](https://github.com/RayeesYousufGenAi).
