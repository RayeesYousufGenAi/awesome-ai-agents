# Hotel Booking Csv Monthly Totals

Analyze hotel-booking CSV records with identifier booking_id, numeric field room_count, and date field arrival_date. Aggregate numeric values by ISO calendar month. Interpret only calculated evidence.

Required CSV headers: `booking_id,room_count,arrival_date`. Dates use YYYY-MM-DD. Numeric values are bounded; no automatic correction or deletion. Run from repository root: `pip install -r agents/hotel-booking-csv-monthly-totals/requirements.txt` and `streamlit run agents/hotel-booking-csv-monthly-totals/app.py`. Local analysis requires no API key. Optional AI interpretation shares calculated results. Domain-configured variant of a shared deterministic engine; not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
