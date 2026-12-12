# Purchase Contract Json Identifier Format

Analyze purchase-contract JSON records with declared fields contract_id, supplier_id, expiry_date. Report missing or non-string identifiers. Interpret only computed evidence.

Input: JSON array of objects. Declared fields: contract_id, supplier_id, expiry_date. Reported indices are zero-based. Run from repository root: `pip install -r agents/purchase-contract-json-identifier-format/requirements.txt` and `streamlit run agents/purchase-contract-json-identifier-format/app.py`. Local analysis needs no credentials; optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
