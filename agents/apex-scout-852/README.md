# Activity duration aggregation

Deterministic offline Python CLI utility; no model or API required. Illustrative results require human review; not a safety, clinical or security certification.

Run from this directory:

```bash
python app.py '{"activities":[{"type":"walk","minutes":20},{"type":"walk","minutes":10},{"type":"cycle","minutes":15}]}'
```

Expected JSON: `{"by_type":{"walk":30,"cycle":15},"total":45}`.

<!-- awesome-ai-agents-brand -->
**Awesome AI Agents • Curated by Rayees Yousuf** | [GitHub profile](https://github.com/RayeesYousufGenAi) | [Original collection](https://github.com/RayeesYousufGenAi/awesome-ai-agents)

Original authors and contributors retain their respective credits.
