# Catalog Attribute Audit

Compare product attributes against category requirements and flag missing values.

Run from repository root:

```sh
pip install -r agents/catalog-attribute-audit/requirements.txt
streamlit run agents/catalog-attribute-audit/app.py
```

Select Ollama (pull smollm2:135m locally) or OpenAI (set OPENAI_API_KEY). This is a model-assisted review workflow, not an autonomous integration. Supply evidence and review output manually. CI verification pending.

Awesome AI Agents • Curated by [Rayees Yousuf](https://github.com/RayeesYousufGenAi).
