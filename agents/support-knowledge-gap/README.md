# Support Knowledge Gap

Map recurring issues to existing articles and prioritize missing troubleshooting documentation.

Run from repository root:

```sh
pip install -r agents/support-knowledge-gap/requirements.txt
streamlit run agents/support-knowledge-gap/app.py
```

Paste anonymized ticket themes and knowledge base index. Select local Ollama (pull smollm2:135m first) or OpenAI (set OPENAI_API_KEY). Review outputs manually; no external actions are performed. Runtime verification pending.

Awesome AI Agents • Curated by [Rayees Yousuf](https://github.com/RayeesYousufGenAi).
