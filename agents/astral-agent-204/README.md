# NPC event state machine

Offline deterministic Python CLI utility. No AI model or API required. Illustrative output, not a production safety or financial decision system.

Run from this directory:

```bash
python app.py '{"initial":"idle","events":["see","lose"],"transitions":{"idle":{"see":"alert"},"alert":{"lose":"idle"}}}'
```

Expected JSON: `["idle","alert","idle"]`.

<!-- awesome-ai-agents-brand -->
**Awesome AI Agents • Curated by Rayees Yousuf** | [GitHub profile](https://github.com/RayeesYousufGenAi) | [Original collection](https://github.com/RayeesYousufGenAi/awesome-ai-agents)

Original authors and contributors retain their respective credits.
