# Ticket status reconciliation

Offline deterministic Python CLI utility. No AI model or API required. Illustrative output, not a production safety or financial decision system.

Run from this directory:

```bash
python app.py '{"source":{"a":"open","b":"closed"},"target":{"a":"closed","c":"open"}}'
```

Expected JSON: `{"missing":["b"],"extra":["c"],"changed":["a"]}`.

<!-- awesome-ai-agents-brand -->
**Awesome AI Agents • Curated by Rayees Yousuf** | [GitHub profile](https://github.com/RayeesYousufGenAi) | [Original collection](https://github.com/RayeesYousufGenAi/awesome-ai-agents)

Original authors and contributors retain their respective credits.
