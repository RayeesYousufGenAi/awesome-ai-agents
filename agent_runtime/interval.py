import math
import statistics
from collections import Counter
from itertools import combinations

def analyze(spec,text):
    if not isinstance(text,str) or len(text)>20000: raise ValueError("Input limit")
    lines=text.splitlines()
    if not 1<=len(lines)<=500: raise ValueError("Interval limit")
    rows=[]
    for line in lines:
        a,b=map(float,line.split(","))
        if not all(math.isfinite(v) and abs(v)<=1e12 for v in (a,b)) or a>b: raise ValueError("Invalid interval")
        rows.append((a,b))
    durations=[b-a for a,b in rows]
    active=sorted((a,b) for a,b in rows if a<b)
    merged=[]
    for a,b in active:
        if merged and a<=merged[-1][1]: merged[-1][1]=max(merged[-1][1],b)
        else: merged.append([a,b])
    gaps=[[l[1],r[0]] for l,r in zip(merged,merged[1:])]
    covered=sum(b-a for a,b in merged)
    start=min(a for a,b in rows); end=max(b for a,b in rows); span=end-start
    events=Counter()
    for a,b in active: events[a]+=1; events[b]-=1
    current=peak=0
    for t in sorted(events):
        current+=events[t]; peak=max(peak,current)
    mode=spec["mode"]
    results={"count":lambda:len(rows),"total-duration":lambda:sum(durations),"mean-duration":lambda:statistics.mean(durations),"median-duration":lambda:statistics.median(durations),"max-duration":lambda:max(durations),"min-duration":lambda:min(durations),"overlap-pairs":lambda:sum(max(a,c)<min(b,d) for (a,b),(c,d) in combinations(active,2)),"merged-intervals":lambda:merged,"covered-duration":lambda:covered,"gap-intervals":lambda:gaps,"gap-duration":lambda:sum(b-a for a,b in gaps),"peak-concurrency":lambda:peak,"first-start":lambda:start,"last-end":lambda:end,"span":lambda:span,"utilization":lambda:covered/span if span else None,"zero-duration":lambda:sum(v==0 for v in durations),"duplicate-intervals":lambda:sum(n-1 for n in Counter(rows).values()),"contained-intervals":lambda:sum(any((a,b)!=(c,d) and c<=a and b<=d for c,d in rows) for a,b in rows),"touching-pairs":lambda:sum(b==c or d==a for (a,b),(c,d) in combinations(active,2))}
    if mode not in results: raise ValueError("Unknown mode")
    return {"mode":mode,"intervals":len(rows),"result":results[mode]()}
