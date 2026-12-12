# Transport emissions route comparison

Deterministic offline Python utility, not an LLM agent. Review results before operational use.

```bash
python app.py '{"routes":[{"id":"a","segments":[{"km":10,"factor":2}]},{"id":"b","segments":[{"km":5,"factor":1}]}]}'
```
Expected: `[{"id":"b","emissions":5},{"id":"a","emissions":20}]`.

<!-- awesome-ai-agents-brand -->
**Awesome AI Agents • Curated by Rayees Yousuf** | [GitHub profile](https://github.com/RayeesYousufGenAi) | [Original collection](https://github.com/RayeesYousufGenAi/awesome-ai-agents)

Original authors and contributors retain their respective credits.
