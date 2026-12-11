# Healthcare dataset completeness audit

Offline Python 3.10+ utility; no model inference. Uses supplied data only. Healthcare audit checks completeness, not clinical accuracy. Irrigation target is supplied by the operator, not inferred. Scheduling assumes all tasks available at time zero, one worker and no interruptions. Delivery timestamps must use consistent units.

```bash
echo '{"rows":[{"code":"","age":0},{}],"required":["code","age"]}' | python agents/apex-engine-med/app.py
```

<!-- awesome-ai-agents-brand -->
**Awesome AI Agents • Curated by Rayees Yousuf** | [GitHub profile](https://github.com/RayeesYousufGenAi)

Original authors and contributors retain their respective credits.
