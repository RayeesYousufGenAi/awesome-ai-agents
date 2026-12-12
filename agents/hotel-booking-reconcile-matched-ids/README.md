# Hotel Booking Reconcile Matched Ids

Reconcile two hotel-booking datasets using booking_id and rooms. List identifiers shared by both datasets. Interpret computed evidence only.

Paste two CSV datasets separated by a line containing `---`. Required headers: `booking_id,rooms`. IDs must be unique per dataset. Numeric modes skip nonnumeric values and report omissions. Run from repository root: `pip install -r agents/hotel-booking-reconcile-matched-ids/requirements.txt` and `streamlit run agents/hotel-booking-reconcile-matched-ids/app.py`. Local processing needs no credentials. Optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
