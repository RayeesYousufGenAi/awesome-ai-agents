import sys
import math

def analyze(tickets, now):
    if not math.isfinite(now):
        raise ValueError("Invalid current timestamp")
    overdue, pending, resolved_late = [], [], []
    seen = set()
    for t in tickets:
        ident, opened, due = t["id"], t["opened"], t["due"]
        closed = t.get("closed")
        if ident in seen or not all(math.isfinite(x) for x in (opened,due)) or not opened <= due or opened > now:
            raise ValueError("Invalid or duplicate ticket")
        seen.add(ident)
        if closed is not None:
            if not math.isfinite(closed) or not opened <= closed <= now:
                raise ValueError("Invalid closure")
            if closed > due:
                resolved_late.append(ident)
        elif now > due:
            overdue.append(ident)
        else:
            pending.append(ident)
    return {"overdue": overdue, "pending": pending, "resolved_late": resolved_late}

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] in ("-h", "--help"):
        print("Usage: python app.py < input.json")
        sys.exit(0)
    import json
    import sys
    print(json.dumps(analyze(**json.load(sys.stdin)), allow_nan=False))
