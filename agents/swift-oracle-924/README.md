# Academic Research & ArXiv — threshold anomaly and outlier scanner

Offline deterministic utility, not an LLM agent. Review inputs and outputs; not professional advice.

```bash
python app.py '{"tolerance":0.2,"series":[{"id":"p1","value":100},{"id":"p2","value":102},{"id":"p3","value":198}]}'
```
Expected: `{"domain":"Academic Research & ArXiv","mean":133.3333,"flagged":["p1","p2","p3"]}`.

<!-- awesome-ai-agents-brand -->
**Awesome AI Agents • Curated by Rayees Yousuf** | [GitHub profile](https://github.com/RayeesYousufGenAi) | [Original collection](https://github.com/RayeesYousufGenAi/awesome-ai-agents)

Original authors and contributors retain their respective credits.
