# Architecture, Duplication & Security Audit

**Repository:** Awesome AI Agents (`expansion/10000-agents`)  
**Maintainer:** Rayees Yousuf ([GitHub](https://github.com/RayeesYousufGenAi))  
**License:** MIT

## 1. Inventory Classification (10,000 Entries)

| Classification | Count | Description |
|---|---:|---|
| Shared-Runtime Variant | 9,261 | Parameterized `agent_runtime` Streamlit applications with distinct `SPEC` task definitions |
| Deterministic CLI Utility (stdlib) | 679 | Offline standard-library Python CLI utilities with JSON input/output and regression tests |
| AI / LLM-Powered Application | 60 | Standalone Streamlit applications using OpenAI / LangChain / domain APIs |
| **Total** | **10,000** | **100.00% Python source coverage; 0 documentation-only scaffolds** |

## 2. Normalized AST Duplication Audit (`scripts/audit_expansion.py`)

- **Total files audited:** 10,000
- **Distinct normalized AST groups:** 754
- **Pre-existing identical implementation groups:** 15 groups (9,261 files) — these are legitimate `agent_runtime` shared-runtime wrappers that delegate behavior to distinct `SPEC` dictionaries (`scripts/audit_expansion.py` verifies `0` duplicate `SPEC["task"]` strings).
- **Newly implemented 592 conversions:** 0 files appear in any identical implementation group; each has a unique normalized AST and domain-specific calculation.

## 3. Security & Static Analysis Audit

- **Bandit (`bandit -r agents scripts tests demos -ll -q`):** 0 medium/high severity findings across all 10,000 `agents/*/app.py`, `scripts/`, `tests/`, and `demos/`.
- **Ruff (`ruff check scripts tests demos`):** 0 syntax/undefined-name errors (38 style/import-order hints: `I001`, `F401`, `SIM117`, `PLW1510`).
- **Credential-free runtime fixes (`0ce82c38`):**
  - Added `--help` handling to 10 `apex-*` stdin utilities so credential-free smoke shards exit `0`.
  - Guarded missing `OPENAI_API_KEY` cleanly in `resume-builder`, `web-researcher`, and `youtube-summarizer` so Streamlit `AppTest` starts without crashing.
- **Local tool limitation:** `ollama` is not installed locally, so live local Ollama inference could not be executed in this environment.
