# Support queue shortest-job scheduling

Deterministic Python CLI utility; no model or API required. Results depend on supplied inputs; review before operational use.

Run from this directory:

```bash
python app.py '{"jobs":[{"id":"A","minutes":8},{"id":"B","minutes":3}]}'
```

Expected JSON: `[{"id":"B","wait":0},{"id":"A","wait":3}]`.

<!-- awesome-ai-agents-brand -->
**Awesome AI Agents • Curated by Rayees Yousuf** | [GitHub profile](https://github.com/RayeesYousufGenAi) | [Original collection](https://github.com/RayeesYousufGenAi/awesome-ai-agents)

Original authors and contributors retain their respective credits.
