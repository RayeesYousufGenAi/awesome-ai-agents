# Donor Record Json Identifier Format

Analyze donor-record JSON records with declared fields donor_id, region, consent. Report missing or non-string identifiers. Interpret only computed evidence.

Input: JSON array of objects. Declared fields: donor_id, region, consent. Reported indices are zero-based. Run from repository root: `pip install -r agents/donor-record-json-identifier-format/requirements.txt` and `streamlit run agents/donor-record-json-identifier-format/app.py`. Local analysis needs no credentials; optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
