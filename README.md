<p align="center"><img src="assets/logo_v2.png" alt="Awesome AI Agents logo" width="220"></p>

<h1 align="center">Awesome AI Agents</h1>
<p align="center"><strong>10,000 Python projects to explore, learn from, customize and build with.</strong></p>
<p align="center">AI agents · LLM applications · Local AI · Automation · Python utilities</p>
<p align="center">Curated and maintained by <a href="https://github.com/RayeesYousufGenAi">Rayees Yousuf</a> and the open-source community.</p>

[![Stars](https://img.shields.io/github/stars/RayeesYousufGenAi/awesome-ai-agents?style=flat-square)](https://github.com/RayeesYousufGenAi/awesome-ai-agents/stargazers)
[![Forks](https://img.shields.io/github/forks/RayeesYousufGenAi/awesome-ai-agents?style=flat-square)](https://github.com/RayeesYousufGenAi/awesome-ai-agents/forks)
[![Contributors](https://img.shields.io/github/contributors/RayeesYousufGenAi/awesome-ai-agents?style=flat-square)](https://github.com/RayeesYousufGenAi/awesome-ai-agents/graphs/contributors)
[![License](https://img.shields.io/github/license/RayeesYousufGenAi/awesome-ai-agents?style=flat-square)](LICENSE)
[![Python](https://img.shields.io/badge/Python-10%2C000%20source%20entries-blue?style=flat-square)](CATALOG.md)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen?style=flat-square)](CONTRIBUTING.md)

**[Explore the catalog](CATALOG.md) · [Quick start](#quick-start) · [Local AI](#run-ai-locally-with-ollama) · [Contribute](CONTRIBUTING.md) · [CI status](https://github.com/RayeesYousufGenAi/awesome-ai-agents/actions)**

> **v1.0.0 expansion preview:** 10,000 source-enabled entries on the expansion branch. Release publication is pending review. This is a learning and experimentation collection, not a guarantee of production readiness.

## Why Awesome AI Agents?

Finding a useful AI project should not require starting from a blank file. Explore practical Python examples, learn how model-powered applications work, experiment with local inference, and adapt focused utilities to your own workflows.

- **Explore:** browse a large catalog of project ideas with Python implementations.
- **Learn:** study Streamlit interfaces, LLM integrations and deterministic algorithms.
- **Build:** adapt examples into portfolio projects, prototypes and internal tools.
- **Run locally:** experiment with the Ollama playground without a cloud API key.
- **Contribute:** improve real functionality, documentation, tests and reproducibility.

## What's inside?

| Inventory | Count |
|---|---:|
| Agent directories | 10,000 |
| Python source entries (catalog snapshot) | 10,000 |
| Documentation scaffolds (catalog snapshot) | 0 |
| Shared-runtime variants | 9,261 |
| Deterministic Python CLI utilities | 679 |
| Standalone AI/LLM applications | 60 |

Python source coverage: **100.00%**.

The shared-runtime variants use distinct task specifications with reusable implementation code. Deterministic utilities do not require an LLM. These are inventory counts, not a claim of 10,000 independently engineered or behaviorally validated AI agents. See the [architecture audit](docs/ARCHITECTURE_AUDIT.md) for details.

## Find your next project

| Project | What to explore |
|---|---|
| [Chatbot](agents/chatbot/) | Conversational interfaces and model integration |
| [RAG assistant](agents/rag-assistant/) | Document question answering |
| [Code reviewer](agents/code-reviewer/) | Developer productivity and code feedback |
| [Data analyst](agents/data-analyst/) | Data exploration and analysis |
| [Web researcher](agents/web-researcher/) | Research workflows |
| [Event capacity evaluator](agents/core-architect-414/) | Offline JSON-based capacity calculations |
| [Local AI playground](demos/README.md) | Email, summarization and chat using Ollama |

Explore domains including software engineering, business operations, research, education, finance, content creation and automation. Review each project's own README before use; dependencies and capabilities vary.

### Search the catalog

Browse [CATALOG.md](CATALOG.md) or use the machine-readable [JSON catalog](docs/catalog.json). From the repository root, search names and slugs without installing dependencies:

```bash
python -c "import json; q='research'; print('\n'.join(x['slug'] for x in json.load(open('docs/catalog.json')) if q in (x['name']+' '+x['slug']).lower()))"
```

Replace `research` with your topic of interest.

## Quick start

Clone the expansion preview explicitly until it is merged:

```bash
git clone --branch expansion/10000-agents https://github.com/RayeesYousufGenAi/awesome-ai-agents.git
cd awesome-ai-agents
python -m venv .venv
source .venv/bin/activate
```

Windows PowerShell activation: `.venv\Scripts\Activate.ps1`.

### Option A — Run a Python utility without an API key

```bash
cd agents/core-architect-414
python app.py '{"records":[{"id":"event-1","capacity":100,"used":85}]}'
```

The example calculates utilization of 0.85 and reports no overflow. See the individual README for the complete input and output schema.

### Option B — Run an OpenAI-powered chatbot

From the repository root:

```bash
cd agents/chatbot
python -m pip install -r requirements.txt
# Set OPENAI_API_KEY securely in your environment.
python -m streamlit run app.py
```

Use your own API credentials. Model availability and provider charges may vary.

## Run AI locally with Ollama

Install [Ollama](https://ollama.com), start its local service, then run from the repository root:

```bash
ollama pull smollm2:135m
python -m pip install -r demos/requirements.txt
python -m streamlit run demos/local_ai.py --server.address 127.0.0.1
```

Choose email, summarization or chat. The small model is intended for smoke testing; larger installed models may provide better results. Keep the playground local. See the [demo guide](demos/README.md).

## Architecture

```mermaid
flowchart TD
    A[10,000-entry catalog] --> B[Shared-runtime variants]
    A --> C[Deterministic CLI utilities]
    A --> D[Standalone LLM applications]
    B --> E[Task specifications and reusable runtime]
    C --> F[Python algorithms and JSON output]
    D --> G[Model APIs and application interfaces]
    H[Local AI playground] --> I[Ollama]
```

## Quality, testing and security

The expansion includes catalog validation, regression tests, dependency checks, credential-free runtime smoke tests and representative local-model inference in CI. Check [GitHub Actions](https://github.com/RayeesYousufGenAi/awesome-ai-agents/actions) for the current commit's results rather than relying on a static passing badge.

```bash
python scripts/build_catalog.py
python scripts/audit_expansion.py
python -m unittest discover -s tests -p "test_*.py"
```

Optional developer checks, after installing the relevant tools:

```bash
ruff check scripts tests demos
bandit -r agents scripts tests demos -ll -q
pip-audit -r demos/requirements.txt
```

Startup checks and unique task specifications do not prove every application's functional correctness. Review source and dependencies, isolate experiments, never commit secrets, and require human approval for consequential actions. Do not use unreviewed examples with sensitive data or as professional advice.

## Documentation

| Resource | Purpose |
|---|---|
| [Catalog](CATALOG.md) | Browse the inventory |
| [JSON catalog](docs/catalog.json) | Programmatic discovery |
| [Tutorial](TUTORIAL.md) | Learning resources |
| [Ideas bank](IDEAS_BANK.md) | Project inspiration |
| [Architecture audit](docs/ARCHITECTURE_AUDIT.md) | Classification and audit scope |
| [Release notes](docs/RELEASE_NOTES_v1.0.0.md) | Expansion milestone and limitations |
| [Contributing](CONTRIBUTING.md) | Contribution guidelines |
| [Legacy directory](LEGACY_DIRECTORY.md) | Historical projects and attribution |

## Contribute and build with us

Useful contributions include bug fixes, meaningful new capabilities, reproducible examples, accessibility improvements, tests and documentation. Prefer improving existing projects over adding superficial variants.

Fork the repository, create a focused branch, test your changes and open a pull request explaining the problem, solution and validation. [Report a bug or suggest an idea](https://github.com/RayeesYousufGenAi/awesome-ai-agents/issues/new/choose).

## Roadmap

- [x] Reach 10,000 Python source-enabled catalog entries.
- [x] Convert remaining documentation-only scaffolds.
- [x] Document shared-runtime architecture and inventory classification.
- [ ] Complete final release review and publish v1.0.0.
- [ ] Expand behavioral tests and reproducible model benchmarks.
- [ ] Improve discovery, tutorials and community-maintained examples.

See [ROADMAP.md](ROADMAP.md) for historical planning.

## Support the project

If you find a useful example, [star the repository](https://github.com/RayeesYousufGenAi/awesome-ai-agents), share it with another developer, or contribute an improvement. Tell us what you built through an issue or pull request.

## Maintainer and credits

**Rayees Yousuf** — [GitHub profile](https://github.com/RayeesYousufGenAi).

Original authors and contributors retain their respective credits. See [contributors](https://github.com/RayeesYousufGenAi/awesome-ai-agents/graphs/contributors), individual project documentation and the [legacy directory](LEGACY_DIRECTORY.md).

## License

[MIT License](LICENSE). Third-party dependencies and model services may have separate terms.
