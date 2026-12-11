"""Grid shortest path planner."""
import argparse
import json

def analyze(data):
    from collections import deque
    start,goal=tuple(data["start"]),tuple(data["goal"])
    grid=data["grid"]
    def valid(p):
        x,y=p
        return 0<=y<len(grid) and 0<=x<len(grid[y]) and grid[y][x]==0
    if not valid(start) or not valid(goal):
        raise ValueError("Blocked or invalid endpoint")
    queue=deque([(start,[start])])
    seen={start}
    while queue:
        p,path=queue.popleft()
        if p==goal:
            return [list(x) for x in path]
        for dx,dy in [(1,0),(0,1),(-1,0),(0,-1)]:
            q=(p[0]+dx,p[1]+dy)
            if valid(q) and q not in seen:
                seen.add(q)
                queue.append((q,path+[q]))
    return None

def main():
    parser=argparse.ArgumentParser(description="Grid shortest path planner")
    parser.add_argument("input",help="JSON input")
    args=parser.parse_args()
    print(json.dumps(analyze(json.loads(args.input))))

if __name__=="__main__":
    main()
