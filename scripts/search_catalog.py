"""Search the 10,000-entry Awesome AI Agents catalog from the terminal."""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG_PATH = ROOT / "docs" / "catalog.json"


def classify_category(slug):
    if re.search(r"(chat|rag|llm|copilot|prompt|agent|assistant|bot|summar|writer)", slug):
        return "llm"
    if re.search(r"(data|financ|invoice|price|stock|csv|sql|metric|budget|crypto)", slug):
        return "data"
    if re.search(r"(sec|cyber|docker|git|devops|audit|test|schedule|sync|ops)", slug):
        return "ops"
    return "core"


def search_entries(entries, query="", category="all", source_only=False, limit=25):
    q = query.strip().lower()
    matches = []
    for entry in entries:
        if source_only and not entry.get("source"):
            continue
        if category != "all" and classify_category(entry["slug"]) != category:
            continue
        if q and q not in entry["name"].lower() and q not in entry["slug"].lower():
            continue
        matches.append({
            "slug": entry["slug"],
            "name": entry["name"],
            "category": classify_category(entry["slug"]),
            "source": bool(entry.get("source")),
        })
        if len(matches) >= limit:
            break
    return matches


def main():
    parser = argparse.ArgumentParser(description="Search the Awesome AI Agents catalog offline")
    parser.add_argument("query", nargs="?", default="", help="Keyword to match name or slug")
    parser.add_argument("--category", choices=["all", "llm", "data", "ops", "core"], default="all")
    parser.add_argument("--source-only", action="store_true", help="Only return entries with app.py")
    parser.add_argument("--limit", type=int, default=20, help="Maximum results to print (1-500)")
    parser.add_argument("--json", action="store_true", help="Output JSON instead of table")
    args = parser.parse_args()
    if args.limit < 1 or args.limit > 500:
        raise SystemExit("--limit must be between 1 and 500")
    entries = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    results = search_entries(entries, args.query, args.category, args.source_only, args.limit)
    if args.json:
        print(json.dumps(results, indent=2))
    else:
        for row in results:
            print(f"{row['slug']} ({row['category']}) — {row['name']}")
        print(f"\nShowing {len(results)} match(es) from {len(entries)} total entries.")


if __name__ == "__main__":
    main()
