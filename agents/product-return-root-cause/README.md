# Product Return Root Cause

Compare return rates using supplied denominators, flag missing evidence and propose quality improvements.

Run from repository root:

```sh
pip install -r agents/product-return-root-cause/requirements.txt
streamlit run agents/product-return-root-cause/app.py
```

Paste return reasons and SKU-level sales counts. Select local Ollama (pull smollm2:135m first) or OpenAI (set OPENAI_API_KEY). Review outputs manually; no external actions are performed. Runtime verification pending.

Awesome AI Agents • Curated by [Rayees Yousuf](https://github.com/RayeesYousufGenAi).
