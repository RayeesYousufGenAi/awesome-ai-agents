# Software Package Json Identifier Format

Analyze software-package JSON records with declared fields package_id, version, license. Report missing or non-string identifiers. Interpret only computed evidence.

Input: JSON array of objects. Declared fields: package_id, version, license. Reported indices are zero-based. Run from repository root: `pip install -r agents/software-package-json-identifier-format/requirements.txt` and `streamlit run agents/software-package-json-identifier-format/app.py`. Local analysis needs no credentials; optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
