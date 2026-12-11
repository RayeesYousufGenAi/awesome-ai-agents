# Localization QA Review

Check placeholders, units, truncation risks and meaning consistency; flag uncertain translations.

Run from repository root:

```sh
pip install -r agents/localization-qa-review/requirements.txt
streamlit run agents/localization-qa-review/app.py
```

Paste source and translated strings with locale constraints. Select local Ollama (pull smollm2:135m first) or OpenAI (set OPENAI_API_KEY). Review outputs manually; no external actions are performed. Runtime verification pending.

Awesome AI Agents • Curated by [Rayees Yousuf](https://github.com/RayeesYousufGenAi).
