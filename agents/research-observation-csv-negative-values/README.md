# Research Observation Csv Negative Values

Analyze research-observation CSV records with identifier observation_id, numeric field measurement, and date field observation_date. Identify rows containing negative numeric values. Interpret only calculated evidence.

Required CSV headers: `observation_id,measurement,observation_date`. Dates use YYYY-MM-DD. Numeric values are bounded; no automatic correction or deletion. Run from repository root: `pip install -r agents/research-observation-csv-negative-values/requirements.txt` and `streamlit run agents/research-observation-csv-negative-values/app.py`. Local analysis requires no API key. Optional AI interpretation shares calculated results. Domain-configured variant of a shared deterministic engine; not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
