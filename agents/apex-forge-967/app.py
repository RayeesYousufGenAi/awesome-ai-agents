def analyze(tasks):
    if any(type(t["duration"]) is not int or type(t["deadline"]) is not int or min(t["duration"],t["deadline"])<0 for t in tasks):
        raise ValueError("Use nonnegative integer durations and deadlines")
    elapsed = 0
    schedule = []
    for task in sorted(tasks,key=lambda t:t["deadline"]):
        elapsed += task["duration"]
        schedule.append({"id":task["id"],"finish":elapsed,"late":elapsed>task["deadline"]})
    return {"schedule":schedule,"feasible":not any(t["late"] for t in schedule)}

if __name__ == "__main__":
    import json
    import sys
    print(json.dumps(analyze(**json.load(sys.stdin)), allow_nan=False))
