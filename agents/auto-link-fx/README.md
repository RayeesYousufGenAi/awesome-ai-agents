# Invoice aging buckets

Offline deterministic utility, not an LLM agent. Review inputs and outputs; not professional advice.

```bash
python app.py '{"as_of":"2027-02-01","invoices":[{"due":"2027-01-20","balance":"12.50"}]}'
```
Expected: `{"current":"0","1-30":"12.50","31-60":"0","61+":"0"}`.

<!-- awesome-ai-agents-brand -->
**Awesome AI Agents • Curated by Rayees Yousuf** | [GitHub profile](https://github.com/RayeesYousufGenAi) | [Original collection](https://github.com/RayeesYousufGenAi/awesome-ai-agents)

Original authors and contributors retain their respective credits.
