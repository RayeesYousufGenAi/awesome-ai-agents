# Crypto transaction duplicate detector

Offline deterministic utility, not an LLM agent. Review outputs before operational use.

```bash
python app.py '{"transactions":[{"chain":"x","hash":"a"},{"chain":"x","hash":"a"},{"chain":"y","hash":"a"}]}'
```
Expected: `[["x","a"]]`.

<!-- awesome-ai-agents-brand -->
**Awesome AI Agents • Curated by Rayees Yousuf** | [GitHub profile](https://github.com/RayeesYousufGenAi) | [Original collection](https://github.com/RayeesYousufGenAi/awesome-ai-agents)

Original authors and contributors retain their respective credits.
