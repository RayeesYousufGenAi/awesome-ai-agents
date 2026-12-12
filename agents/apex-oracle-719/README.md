# Workout calendar conflict checker

Deterministic Python CLI utility; no model or API required. Results depend on supplied inputs; review before operational use.

Run from this directory:

```bash
python app.py '{"sessions":[{"id":"A","day":1,"start":60,"end":100},{"id":"B","day":1,"start":90,"end":120}]}'
```

Expected JSON: `[["A","B"]]`.

<!-- awesome-ai-agents-brand -->
**Awesome AI Agents • Curated by Rayees Yousuf** | [GitHub profile](https://github.com/RayeesYousufGenAi) | [Original collection](https://github.com/RayeesYousufGenAi/awesome-ai-agents)

Original authors and contributors retain their respective credits.
