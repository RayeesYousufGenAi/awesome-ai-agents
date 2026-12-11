import json
import math
import heapq

def analyze(spec,text):
    if not isinstance(text,str) or len(text)>20000:
        raise ValueError("Input limit")
    rows=json.loads(text)
    if not isinstance(rows,list) or not 1<=len(rows)<=500:
        raise ValueError("Expected 1 to 500 tasks")
    tasks={}
    for row in rows:
        if not isinstance(row,dict): raise ValueError("Invalid task")
        k=row.get("id")
        deps=row.get("depends")
        dur=row.get("duration")
        done=row.get("done",False)
        if not isinstance(k,str) or not k.strip() or k in tasks or not isinstance(deps,list) or any(not isinstance(d,str) for d in deps) or len(set(deps))!=len(deps):
            raise ValueError("Invalid ID or dependencies")
        if type(dur) not in (int,float) or not 0<=dur<=1e9 or not math.isfinite(dur) or type(done) is not bool:
            raise ValueError("Invalid duration or completion flag")
        tasks[k]=(deps,dur,done)
    children={k:[] for k in tasks}
    indegree={}
    for k,(deps,_,_) in tasks.items():
        indegree[k]=len(deps)
        for d in deps:
            if d not in tasks: raise ValueError("Unknown dependency")
            children[d].append(k)
    heap=[k for k,v in indegree.items() if not v]
    heapq.heapify(heap)
    order=[]
    while heap:
        k=heapq.heappop(heap)
        order.append(k)
        for child in children[k]:
            indegree[child]-=1
            if not indegree[child]: heapq.heappush(heap,child)
    unresolved=sorted(set(tasks)-set(order))
    mode=spec["mode"]
    if mode=="cycle-detection": return {"has_cycle":bool(unresolved),"cycle_or_downstream":unresolved}
    if unresolved: raise ValueError("Cyclic dependency graph")
    if mode=="topological-order": return {"order":order}
    if mode=="root-tasks": return {"ids":[k for k in order if not tasks[k][0]]}
    if mode=="leaf-tasks": return {"ids":[k for k in order if not children[k]]}
    if mode in ("blocked-tasks","ready-tasks"):
        return {"ids":[k for k in order if not tasks[k][2] and (any(not tasks[d][2] for d in tasks[k][0]) == (mode=="blocked-tasks"))]}
    if mode=="total-effort": return {"duration":sum(v[1] for v in tasks.values())}
    depth={}; finish={}; predecessor={}
    for k in order:
        deps,dur,_=tasks[k]
        depth[k]=1+max((depth[d] for d in deps),default=0)
        p=max(deps,key=lambda d:(finish[d],d)) if deps else None
        predecessor[k]=p
        finish[k]=dur+(finish[p] if p is not None else 0)
    if mode=="dependency-depth": return {"depth":depth}
    if mode=="parallel-levels": return {"levels":[[k for k in order if depth[k]==i] for i in range(1,max(depth.values())+1)]}
    if mode=="critical-path":
        k=max(order,key=lambda k:(finish[k],k))
        duration=finish[k]; path=[]
        while k is not None:
            path.append(k); k=predecessor[k]
        return {"duration":duration,"path":path[::-1]}
    raise ValueError("Unknown mode")
