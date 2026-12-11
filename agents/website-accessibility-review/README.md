# Website Accessibility Review

Identify likely accessibility defects, propose code changes and manual verification steps; do not claim conformance.

## Run from repository root

```sh
python -m pip install -r agents/website-accessibility-review/requirements.txt
streamlit run agents/website-accessibility-review/app.py
```

Choose Ollama (install and pull smollm2:135m locally) or OpenAI (set OPENAI_API_KEY). Paste HTML snippets and observed accessibility issues. Outputs require human review. No external actions are executed. Runtime verification pending CI.

Awesome AI Agents • Curated by [Rayees Yousuf](https://github.com/RayeesYousufGenAi).
