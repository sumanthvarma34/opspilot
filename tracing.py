import json, time
from agent import investigate

def run_traced(email, complaint):
    stats, start = {}, time.perf_counter()
    proposal = investigate(email, complaint, stats)
    stats["seconds"] = round(time.perf_counter() - start, 2)
    stats["action"] = proposal["action"]
    with open("traces.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(stats) + "\n")
    return proposal, stats