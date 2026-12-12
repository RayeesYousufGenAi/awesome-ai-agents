# Donor Record Json Empty Strings

Analyze donor-record JSON records with declared fields donor_id, region, consent. Report empty or whitespace-only required strings. Interpret only computed evidence.

Input: JSON array of objects. Declared fields: donor_id, region, consent. Reported indices are zero-based. Run from repository root: `pip install -r agents/donor-record-json-empty-strings/requirements.txt` and `streamlit run agents/donor-record-json-empty-strings/app.py`. Local analysis needs no credentials; optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
