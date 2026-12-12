# Asset Register Json Unknown Keys

Analyze asset-register JSON records with declared fields asset_id, serial_number, custodian. Report keys outside the declared field set. Interpret only computed evidence.

Input: JSON array of objects. Declared fields: asset_id, serial_number, custodian. Reported indices are zero-based. Run from repository root: `pip install -r agents/asset-register-json-unknown-keys/requirements.txt` and `streamlit run agents/asset-register-json-unknown-keys/app.py`. Local analysis needs no credentials; optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
