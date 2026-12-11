# Container Image Review

Review supplied image manifests for base image provenance, size and configuration risks.

From repository root, run `pip install -r agents/container-image-review/requirements.txt` and `streamlit run agents/container-image-review/app.py`.

Choose Ollama (pull smollm2:135m locally) or OpenAI (set OPENAI_API_KEY). Model-assisted review only; no autonomous actions. Verify outputs against source evidence. CI pending.

Awesome AI Agents • Curated by [Rayees Yousuf](https://github.com/RayeesYousufGenAi).
