import argparse
import json
import re

def check_sla_nexus_oracle_sec_703(data):
    limit = float(data["sla_hours"])
    breached = []
    for task in data["tasks"]:
        if float(task["elapsed_hours"]) > limit:
            breached.append(str(task["id"]))
    total = len(data["tasks"])
    return {"domain": "Cybersecurity & DefSec", "total": total, "breached": breached, "compliance_rate": round((total - len(breached)) / max(1, total), 4)}

def main():
    parser = argparse.ArgumentParser(description="Cybersecurity & DefSec \u2014 SLA deadline compliance checker")
    parser.add_argument("input", help="JSON payload")
    print(json.dumps(check_sla_nexus_oracle_sec_703(json.loads(parser.parse_args().input))))

if __name__ == "__main__":
    main()
