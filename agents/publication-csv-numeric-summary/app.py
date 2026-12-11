import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.record_checks_ui import launch
SPEC = {"name":"Publication Csv Numeric Summary","category":"Record analytics","mode":"numeric-summary","fields":["article_id","word_count","publication_date"],"task":"Analyze publication CSV records with identifier article_id, numeric field word_count, and date field publication_date. Calculate count, sum, minimum, maximum and mean of numeric values. Interpret only calculated evidence.","example":"article_id,word_count,publication_date\nexample-1,10,2026-01-01\nexample-2,20,2026-02-01"}
if __name__ == "__main__":
    launch(SPEC)
