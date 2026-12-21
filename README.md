<p align="center">
  <img src="assets/banner.png" alt="Awesome AI Agents — 10,000 Python Projects, Curated by Rayees Yousuf" width="100%">
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo_dark.png">
    <source media="(prefers-color-scheme: light)" srcset="assets/logo_light.png">
    <img src="assets/logo_v2.png" alt="Awesome AI Agents logo" width="96">
  </picture>
</p>

<h1 align="center">Awesome AI Agents</h1>
<p align="center"><strong>Open-source collection of 10,000 Python AI agent variants, LLM applications, and automation utilities.</strong></p>
<p align="center">Explore, learn, build, and run AI locally with Ollama · Curated and maintained by <a href="https://github.com/RayeesYousufGenAi">Rayees Yousuf</a></p>

<p align="center">
  <a href="https://github.com/RayeesYousufGenAi/awesome-ai-agents/stargazers"><img src="https://img.shields.io/github/stars/RayeesYousufGenAi/awesome-ai-agents?style=flat-square" alt="Stars"></a>
  <a href="https://github.com/RayeesYousufGenAi/awesome-ai-agents/forks"><img src="https://img.shields.io/github/forks/RayeesYousufGenAi/awesome-ai-agents?style=flat-square" alt="Forks"></a>
  <a href="https://github.com/RayeesYousufGenAi/awesome-ai-agents/graphs/contributors"><img src="https://img.shields.io/github/contributors/RayeesYousufGenAi/awesome-ai-agents?style=flat-square" alt="Contributors"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/RayeesYousufGenAi/awesome-ai-agents?style=flat-square" alt="MIT License"></a>
  <a href="CATALOG.md"><img src="https://img.shields.io/badge/Python-10%2C000%20source%20entries-blue?style=flat-square" alt="10,000 source entries"></a>
  <a href="https://github.com/RayeesYousufGenAi/awesome-ai-agents/actions"><img src="https://img.shields.io/github/actions/workflow/status/RayeesYousufGenAi/awesome-ai-agents/validate.yml?branch=main&style=flat-square&label=CI" alt="CI Status"></a>
  <a href="https://github.com/RayeesYousufGenAi/awesome-ai-agents/releases/tag/v1.0.0"><img src="https://img.shields.io/badge/release-v1.0.0-success?style=flat-square" alt="Release v1.0.0"></a>
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-welcome-brightgreen?style=flat-square" alt="PRs welcome"></a>
</p>

<p align="center">
  <a href="https://rayeesyousufgenai.github.io/awesome-ai-agents/">Searchable Directory</a> ·
  <a href="CATALOG.md">Full Catalog</a> ·
  <a href="#quick-start">Quick Start</a> ·
  <a href="#run-ai-locally-with-ollama">Local AI (Ollama)</a> ·
  <a href="#screenshots--live-demos">Screenshots & Demos</a> ·
  <a href="CONTRIBUTING.md">Contribute</a>
</p>

> **[Official v1.0.0 Release](https://github.com/RayeesYousufGenAi/awesome-ai-agents/releases/tag/v1.0.0):** All **10,000** directory entries on `main` include Python source (`0` scaffolds remaining), with a live searchable directory at [rayeesyousufgenai.github.io/awesome-ai-agents](https://rayeesyousufgenai.github.io/awesome-ai-agents/). This collection is for learning, prototyping, and experimentation—not a claim of 10,000 independently production-hardened agents.

---

## Why Awesome AI Agents?

- **Explore:** Search 10,000 Python projects spanning AI assistants, RAG, code review, data analytics, DevOps, finance, healthcare ops, and automation.
- **Learn:** Inspect clean Streamlit interfaces, OpenAI/LangChain integrations, and zero-dependency Python CLI algorithms.
- **Run locally:** Try the **Local AI Playground** with **Ollama** without cloud API keys or recurring costs.
- **Build & contribute:** Adapt focused utilities or improve tests, documentation, and domain capabilities.
- **Revenue workflow integration:** Export reviewed agent candidates for a separate AI Revenue OS installation and run local invoice checks using the [integration guide](docs/REVENUE_OS_INTEGRATION.md).

---

## Transparent 10,000-Entry Inventory

| Category | Count | Details |
|---|---:|---|
| **Total project directories** | **10,000** | 100.00% Python source coverage (`0` documentation-only scaffolds) |
| Shared-runtime variants | 9,261 | Parameterized `agent_runtime` apps with unique `SPEC["task"]` definitions |
| Deterministic Python CLI utilities | 679 | Offline standard-library JSON CLI utilities with automated regression tests |
| Standalone AI / LLM applications | 60 | Interactive Streamlit apps using OpenAI, LangChain, and domain APIs |

See [docs/ARCHITECTURE_AUDIT.md](docs/ARCHITECTURE_AUDIT.md) for the normalized AST duplication audit and security scan results.

---

## Screenshots & Live Demos

### Searchable 10,000-Entry Directory & Local Ollama Playground

| Searchable Directory (`docs/index.html`) | Local Ollama Playground (`demos/local_ai.py`) |
|---|---|
| ![Directory Search Demo](assets/demos/directory-search.gif) | ![Ollama Playground Demo](assets/demos/ollama-playground.gif) |
| Desktop & mobile responsive search with category/status filters and dark/light mode | Credential-free local inference for Chat, Email Draft, and Summarize |

### Featured Applications (Real Captured Screenshots)

| AI Chatbot (`agents/chatbot/`) | AI Code Reviewer (`agents/code-reviewer/`) |
|---|---|
| ![AI Chatbot Screenshot](assets/screenshots/chatbot.png) | ![AI Code Reviewer Screenshot](assets/screenshots/code-reviewer.png) |

| RAG Assistant (`agents/rag-assistant/`) | Data Analyst (`agents/data-analyst/`) | Web Researcher (`agents/web-researcher/`) |
|---|---|---|
| ![RAG Assistant Screenshot](assets/screenshots/rag-assistant.png) | ![Data Analyst Screenshot](assets/screenshots/data-analyst.png) | ![Web Researcher Screenshot](assets/screenshots/web-researcher.png) |

| Directory Desktop (1440px) | Directory Mobile (390px) |
|---|---|
| ![Directory Desktop](assets/screenshots/directory-desktop.png) | ![Directory Mobile](assets/screenshots/directory-mobile.png) |

---

## Featured Projects

| Project | Type | Use Case |
|---|---|---|
| [Chatbot](agents/chatbot/) | Standalone LLM App | Multi-provider conversational assistant (`app.py`) |
| [RAG Assistant](agents/rag-assistant/) | Standalone LLM App | PDF & document question answering |
| [Code Reviewer](agents/code-reviewer/) | Standalone LLM App | Automated bug, optimization, and style review |
| [Data Analyst](agents/data-analyst/) | Standalone LLM App | Tabular data exploration and insights |
| [Web Researcher](agents/web-researcher/) | Standalone LLM App | URL scraping and AI-assisted research summaries |
| [Event Capacity Evaluator](agents/core-architect-414/) | Deterministic CLI | Offline JSON capacity and overflow analysis |
| [Local AI Playground](demos/README.md) | Local Ollama App | Privacy-first local inference with Ollama |

### Search the Catalog

- **Web directory:** [docs/index.html](docs/index.html) (instant search, status & category filters, dark/light mode)
- **Markdown index:** [CATALOG.md](CATALOG.md)
- **JSON catalog:** [docs/catalog.json](docs/catalog.json)
- **[ReMynd](https://remyndai.com)** - Desktop app that gives your computer local photographic memory for you and your AI agents. Works with Claude Code, Codex, or any MCP agent on the free plan; local transcription and zero-retention cloud AI endpoints.

```bash
python -c "import json; q='research'; print('\n'.join(x['slug'] for x in json.load(open('docs/catalog.json')) if q in (x['name']+' '+x['slug']).lower()))"
```

---

## Quick Start

### 1. Clone and Create a Virtual Environment

```bash
git clone https://github.com/RayeesYousufGenAi/awesome-ai-agents.git
cd awesome-ai-agents
python -m venv .venv
```

- **macOS / Linux:** `source .venv/bin/activate`
- **Windows (PowerShell):** `.venv\Scripts\Activate.ps1`
- **Windows (CMD):** `.venv\Scripts\activate.bat`

### 2. Option A — Run an Offline Python Utility (No API Key Required)

```bash
cd agents/core-architect-414
python app.py '{"records":[{"id":"event-1","capacity":100,"used":85}]}'
```

### 3. Option B — Run a Standalone LLM Application (BYOK)

```bash
cd agents/chatbot
python -m pip install -r requirements.txt
# Set OPENAI_API_KEY in your environment (never commit secrets)
python -m streamlit run app.py
```

---

## Run AI Locally with Ollama

Install [Ollama](https://ollama.com), start the local Ollama service, and run from the repository root:

```bash
ollama pull smollm2:135m
python -m pip install -r demos/requirements.txt
python -m streamlit run demos/local_ai.py --server.address 127.0.0.1
```

See [demos/README.md](demos/README.md) for details.

---

## Architecture

```mermaid
flowchart TD
    A[10,000-Entry Catalog] --> B[Shared-Runtime Variants: 9,261]
    A --> C[Deterministic CLI Utilities: 679]
    A --> D[Standalone AI/LLM Apps: 60]
    B --> E[agent_runtime + Unique SPEC Tasks]
    C --> F[Stdlib Python + JSON I/O]
    D --> G[OpenAI / LangChain / Streamlit UI]
    H[Local AI Playground] --> I[Ollama Local Inference]
```

## Technology Stack

- **Language & Runtime:** Python 3.12+ (standard library, `argparse`, `json`, `unittest`)
- **UI & Demos:** Streamlit, static HTML/CSS/JS searchable directory (`docs/`)
- **AI Integrations:** OpenAI-compatible APIs, LangChain, Ollama (`smollm2:135m`+)
- **Quality & Security:** `unittest`, Playwright + Chromium, Ruff, Bandit, `pip-audit`, GitHub Actions (64-shard runtime smoke)

---

## Testing, Quality & Security

```bash
python scripts/build_catalog.py
python scripts/audit_expansion.py
python -m unittest discover -s tests -p "test_*.py"
```

Static analysis and dependency checks:

```bash
ruff check scripts tests demos
bandit -r agents scripts tests demos -ll -q
pip-audit -r demos/requirements.txt
```

Review [SECURITY.md](SECURITY.md) before reporting vulnerabilities. Never commit credentials or run unreviewed code against sensitive data.

---

## Frequently Asked Questions

**Do all 10,000 entries require an OpenAI API key?**  
No. 679 deterministic CLI utilities run completely offline with the Python standard library, and `demos/local_ai.py` runs locally with Ollama.

**Are all 10,000 entries independent LLM agents?**  
No. As documented in [docs/ARCHITECTURE_AUDIT.md](docs/ARCHITECTURE_AUDIT.md), 9,261 entries are parameterized `agent_runtime` variants with distinct task specs, 679 are deterministic CLI utilities, and 60 are standalone LLM/Streamlit applications.

---

## Documentation & Governance

| Resource | Purpose |
|---|---|
| [CATALOG.md](CATALOG.md) | Full 10,000-entry classified directory |
| [docs/catalog.json](docs/catalog.json) | Machine-readable JSON inventory |
| [docs/ARCHITECTURE_AUDIT.md](docs/ARCHITECTURE_AUDIT.md) | AST duplication, Bandit & Ruff audit |
| [docs/RELEASE_NOTES_v1.0.0.md](docs/RELEASE_NOTES_v1.0.0.md) | v1.0.0 expansion release notes |
| [docs/SOCIAL_LAUNCH_CAMPAIGN.md](docs/SOCIAL_LAUNCH_CAMPAIGN.md) | Launch campaign & promo assets |
| [CONTRIBUTING.md](CONTRIBUTING.md) | Contribution guidelines |
| [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) | Community standards |
| [SECURITY.md](SECURITY.md) | Vulnerability disclosure policy |
| [LEGACY_DIRECTORY.md](LEGACY_DIRECTORY.md) | Historical projects & contributor credits |

---

## Roadmap

### Completed (`v1.0.0`)
- [x] Reach 10,000 Python source-enabled catalog entries (`0` scaffolds)
- [x] Capture real screenshots, demo GIFs, and generate branding assets
- [x] Synchronize `README.md`, `CATALOG.md`, `docs/catalog.json`, and live GitHub Pages directory
- [x] Merge expansion PRs (#18, #19) and publish official [v1.0.0 release](https://github.com/RayeesYousufGenAi/awesome-ai-agents/releases/tag/v1.0.0)

### Next Milestones
- [ ] Expand behavioral unit tests for standalone LLM applications
- [ ] Curate community-contributed Ollama and local-AI workflows

---

## Maintainer, Contributors & License

**Awesome AI Agents • Curated by [Rayees Yousuf](https://github.com/RayeesYousufGenAi)**

Original authors and contributors retain their respective credits across individual project directories, [GitHub contributors](https://github.com/RayeesYousufGenAi/awesome-ai-agents/graphs/contributors), and [LEGACY_DIRECTORY.md](LEGACY_DIRECTORY.md).

If you find this repository helpful, please **star** the repo, **fork** it, or open a pull request via [CONTRIBUTING.md](CONTRIBUTING.md).

Licensed under the [MIT License](LICENSE).
