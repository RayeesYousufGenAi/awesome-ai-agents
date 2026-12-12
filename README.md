<p align="center"><img src="assets/logo_v2.png" alt="Awesome AI Agents" width="240"></p>

# Awesome AI Agents

**Discover, learn and build open-source AI agents — from Python examples to ambitious project ideas.**

Maintained by [Rayees Yousuf](https://github.com/RayeesYousufGenAi), with community contributor credits preserved.

[![Stars](https://img.shields.io/github/stars/RayeesYousufGenAi/awesome-ai-agents?style=social)](https://github.com/RayeesYousufGenAi/awesome-ai-agents/stargazers)
[![Forks](https://img.shields.io/github/forks/RayeesYousufGenAi/awesome-ai-agents?style=social)](https://github.com/RayeesYousufGenAi/awesome-ai-agents/forks)
[![License](https://img.shields.io/github/license/RayeesYousufGenAi/awesome-ai-agents)](LICENSE)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen)](CONTRIBUTING.md)

[Explore the catalog](docs/catalog.json) · [Learn](TUTORIAL.md) · [Contribute](CONTRIBUTING.md) · [Ideas](IDEAS_BANK.md)

## Find your next AI project

| Inventory | Count |
|---|---:|
| Agent directories (expansion milestone) | 10,000 |
| Python source entries (catalog snapshot) | 10,000 |
| Documentation scaffolds (catalog snapshot) | 0 |

Python source coverage: **100.00%**. The collection includes deterministic Python utilities, shared-runtime examples and LLM-powered projects. These counts describe repository structure, not independently runtime-verified or production-ready applications. The expansion milestone includes shared-runtime variants, not 10,000 independently validated agents. Counts are a milestone snapshot; regenerate the inventory with `python scripts/build_catalog.py` from the repository root. Release readiness requires runtime, security and functional-overlap review.

## Start here

| Example | Use case |
|---|---|
| [Chatbot](agents/chatbot/) | Conversational assistant |
| [Rag Assistant](agents/rag-assistant/) | Document question answering |
| [Code Reviewer](agents/code-reviewer/) | Code review assistance |
| [Data Analyst](agents/data-analyst/) | Data analysis |
| [Web Researcher](agents/web-researcher/) | Web research |

See each project's README for dependencies, credentials and launch instructions. These examples have not yet been independently runtime-verified.

## Quick start

```bash
git clone https://github.com/RayeesYousufGenAi/awesome-ai-agents.git
cd awesome-ai-agents/agents/chatbot
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
# Configure OPENAI_API_KEY in your environment before launching.
streamlit run app.py
```

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1`. Review dependencies and source before running. API calls may incur charges. Never commit credentials or enter sensitive data into unreviewed examples.

## What makes a useful contribution?

- A focused use case and real implementation, not just a generated description.
- Reproducible setup, sample input/output and explicit limitations.
- Tests that can run without paid credentials wherever possible.
- Human approval before consequential external actions.

Browse [the catalog](CATALOG.md) for scaffolds to implement, or [open an issue](https://github.com/RayeesYousufGenAi/awesome-ai-agents/issues/new/choose) to propose a new idea. Existing contributor credits remain in the project files and [legacy directory](LEGACY_DIRECTORY.md).

## Roadmap

Priorities: convert remaining scaffolds, audit functional overlap, validate Python and Streamlit execution, verify real model inference, resolve dependency risks, and refresh the searchable catalog. See [ROADMAP.md](ROADMAP.md) for the historical roadmap.

If this project helps you, consider starring it so you can find it again.

## License

[MIT](LICENSE).
