# Test Fixture Privacy Review

Flag potential personal data and secrets, recommend synthetic replacements and validation checks.

Run from repository root:

```sh
pip install -r agents/test-fixture-privacy-review/requirements.txt
streamlit run agents/test-fixture-privacy-review/app.py
```

Paste synthetic fixture examples and data classification rules. Select local Ollama (pull smollm2:135m first) or OpenAI (set OPENAI_API_KEY). Review outputs manually; no external actions are performed. Runtime verification pending.

Awesome AI Agents • Curated by [Rayees Yousuf](https://github.com/RayeesYousufGenAi).
