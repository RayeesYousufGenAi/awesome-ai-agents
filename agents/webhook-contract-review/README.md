# Webhook Contract Review

Review webhook payloads and delivery contracts for signature, retry and idempotency requirements.

From repository root, run `pip install -r agents/webhook-contract-review/requirements.txt` and `streamlit run agents/webhook-contract-review/app.py`.

Choose Ollama (pull smollm2:135m locally) or OpenAI (set OPENAI_API_KEY). Model-assisted review only; no autonomous actions. Verify outputs against source evidence. CI pending.

Awesome AI Agents • Curated by [Rayees Yousuf](https://github.com/RayeesYousufGenAi).
