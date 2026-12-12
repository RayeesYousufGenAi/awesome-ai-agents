# Donation receipt reconciliation

Offline deterministic Python CLI utility. No AI model or API required. Illustrative output, not a production safety or financial decision system.

Run from this directory:

```bash
python app.py '{"donations":[{"id":"a","cents":100},{"id":"b","cents":200}],"receipts":[{"id":"a","cents":100}]}'
```

Expected JSON: `{"unreceipted":[["b",200]],"unmatched":[]}`.

<!-- awesome-ai-agents-brand -->
**Awesome AI Agents • Curated by Rayees Yousuf** | [GitHub profile](https://github.com/RayeesYousufGenAi) | [Original collection](https://github.com/RayeesYousufGenAi/awesome-ai-agents)

Original authors and contributors retain their respective credits.
