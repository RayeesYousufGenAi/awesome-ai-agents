# Game Development & NPCs — inventory reorder point evaluator

Offline deterministic utility, not an LLM agent. Review inputs and outputs; not professional advice.

```bash
python app.py '{"items":[{"sku":"SKU-1","on_hand":4,"reorder_point":10},{"sku":"SKU-2","on_hand":20,"reorder_point":10}]}'
```
Expected: `{"domain":"Game Development & NPCs","reorder":[{"sku":"SKU-1","deficit":6}],"count":1}`.

<!-- awesome-ai-agents-brand -->
**Awesome AI Agents • Curated by Rayees Yousuf** | [GitHub profile](https://github.com/RayeesYousufGenAi) | [Original collection](https://github.com/RayeesYousufGenAi/awesome-ai-agents)

Original authors and contributors retain their respective credits.
