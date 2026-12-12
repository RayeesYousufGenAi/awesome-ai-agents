# Tabular completeness and cardinality profiler

Deterministic offline Python CLI utility; no model or API required. Illustrative results require human review; not a safety, clinical or security certification.

Run from this directory:

```bash
python app.py '{"rows":[{"x":1},{"x":1},{"x":null}]}'
```

Expected JSON: `{"x":{"missing":1,"distinct":1}}`.

<!-- awesome-ai-agents-brand -->
**Awesome AI Agents • Curated by Rayees Yousuf** | [GitHub profile](https://github.com/RayeesYousufGenAi) | [Original collection](https://github.com/RayeesYousufGenAi/awesome-ai-agents)

Original authors and contributors retain their respective credits.
