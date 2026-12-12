import argparse
import json
import re

def check_sla_swift_analyzer_723(data):
    limit = float(data["sla_hours"])
    breached = []
    for task in data["tasks"]:
        if float(task["elapsed_hours"]) > limit:
            breached.append(str(task["id"]))
    total = len(data["tasks"])
    return {"domain": "Salesforce & CRM", "total": total, "breached": breached, "compliance_rate": round((total - len(breached)) / max(1, total), 4)}

def main():
    parser = argparse.ArgumentParser(description="Salesforce & CRM \u2014 SLA deadline compliance checker")
    parser.add_argument("input", help="JSON payload")
    print(json.dumps(check_sla_swift_analyzer_723(json.loads(parser.parse_args().input))))

if __name__ == "__main__":
    main()
