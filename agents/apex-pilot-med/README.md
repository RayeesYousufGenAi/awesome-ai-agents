# Appointment capacity reporting

Deterministic offline Python CLI utility; no model or API required. Illustrative results require human review; not a safety, clinical or security certification.

Run from this directory:

```bash
python app.py '{"capacity":{"Mon":10,"Tue":4},"booked":{"Mon":8,"Tue":6}}'
```

Expected JSON: `{"Mon":{"free":2,"overflow":0},"Tue":{"free":0,"overflow":2}}`.

<!-- awesome-ai-agents-brand -->
**Awesome AI Agents • Curated by Rayees Yousuf** | [GitHub profile](https://github.com/RayeesYousufGenAi) | [Original collection](https://github.com/RayeesYousufGenAi/awesome-ai-agents)

Original authors and contributors retain their respective credits.
