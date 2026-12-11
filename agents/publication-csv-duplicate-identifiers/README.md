# Publication Csv Duplicate Identifiers

Analyze publication CSV records with identifier article_id, numeric field word_count, and date field publication_date. Count duplicate record identifiers. Interpret only calculated evidence.

Required CSV headers: `article_id,word_count,publication_date`. Dates use YYYY-MM-DD. Numeric values are bounded; no automatic correction or deletion. Run from repository root: `pip install -r agents/publication-csv-duplicate-identifiers/requirements.txt` and `streamlit run agents/publication-csv-duplicate-identifiers/app.py`. Local analysis requires no API key. Optional AI interpretation shares calculated results. Domain-configured variant of a shared deterministic engine; not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
