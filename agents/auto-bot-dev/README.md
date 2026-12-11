# Build artifact checksum manifest comparison

Offline deterministic utility, not an LLM agent. Administrative and analytical use only.

```bash
python app.py '{"expected":{"a":"1","b":"2"},"actual":{"a":"3","c":"4"}}'
```
Expected: `{"missing":["b"],"added":["c"],"changed":["a"]}`.

<!-- awesome-ai-agents-brand -->
**Awesome AI Agents • Curated by Rayees Yousuf** | [GitHub profile](https://github.com/RayeesYousufGenAi) | [Original collection](https://github.com/RayeesYousufGenAi/awesome-ai-agents)

Original authors and contributors retain their respective credits.
