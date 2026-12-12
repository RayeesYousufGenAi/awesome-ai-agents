# Academic Research & ArXiv — schema field completeness validator

Offline deterministic utility, not an LLM agent. Review inputs and outputs; not professional advice.

```bash
python app.py '{"required_fields":["id","status"],"rows":[{"id":"1","status":"ok"},{"id":"2","status":""}]}'
```
Expected: `{"domain":"Academic Research & ArXiv","valid_count":1,"invalid":[{"row":1,"missing":["status"]}]}`.

<!-- awesome-ai-agents-brand -->
**Awesome AI Agents • Curated by Rayees Yousuf** | [GitHub profile](https://github.com/RayeesYousufGenAi) | [Original collection](https://github.com/RayeesYousufGenAi/awesome-ai-agents)

Original authors and contributors retain their respective credits.
