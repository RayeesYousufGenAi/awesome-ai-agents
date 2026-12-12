# NPC state machine validator

Input is a JSON object with graph (state names mapped to outgoing state names) and start. Reports unreachable states, undeclared destinations and reachable terminal states. Terminal states may be intentional.

Python 3.10+, no external dependencies.

```bash
echo '{"graph":{"idle":["walk"],"walk":["idle"],"unused":[]},"start":"idle"}' | python agents/apex-architect-623/app.py
```

**Awesome AI Agents • Curated by Rayees Yousuf** | [GitHub profile](https://github.com/RayeesYousufGenAi)

Original authors and contributors retain their respective credits.
