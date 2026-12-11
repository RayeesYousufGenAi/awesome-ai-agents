# Local AI playground

Install Ollama from https://ollama.com, start its local service, and run:

```sh
ollama pull smollm2:135m
python -m pip install -r demos/requirements.txt
python -m streamlit run demos/local_ai.py --server.address 127.0.0.1
```

Choose email, summarization or chat. The small model is intended for smoke testing; choose a larger installed model for quality. No cloud key required. Do not expose this local demo publicly.

**Awesome AI Agents · Curated by [Rayees Yousuf](https://github.com/RayeesYousufGenAi).** Original contributor credits remain intact.
