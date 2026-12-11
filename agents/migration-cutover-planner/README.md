# Migration Cutover Planner

Create ordered cutover checklist, rollback triggers, validation gates and owners.

## Run from repository root

```sh
python -m pip install -r agents/migration-cutover-planner/requirements.txt
streamlit run agents/migration-cutover-planner/app.py
```

Choose Ollama (install and pull smollm2:135m locally) or OpenAI (set OPENAI_API_KEY). Paste systems, dependencies and downtime limits. Outputs require human review. No external actions are executed. Runtime verification pending CI.

Awesome AI Agents • Curated by [Rayees Yousuf](https://github.com/RayeesYousufGenAi).
