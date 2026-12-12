# Apex Agent 474 — Inventory replenishment calculator

Offline supply-chain decision support. Calculates inventory position, reorder point, stock coverage and shortfall using user-provided demand and lead time. No AI inference or external service is required. The shortfall is not an economic order quantity or a purchase recommendation.

Requires Python 3.10+ (standard library only).

```bash
python agents/apex-agent-474/app.py 10 5 4 3 --on-order 2
python -m unittest discover -s tests -p test_legacy_inventory.py
```

Inputs are nonnegative finite quantities; demand is units/day and lead time is days. Zero demand returns null stock coverage. Validate assumptions before operational use.

<!-- awesome-ai-agents-brand -->
**Awesome AI Agents • Curated by Rayees Yousuf** | [GitHub profile](https://github.com/RayeesYousufGenAi) | [Original collection](https://github.com/RayeesYousufGenAi/awesome-ai-agents)

Original authors and contributors retain their respective credits.
