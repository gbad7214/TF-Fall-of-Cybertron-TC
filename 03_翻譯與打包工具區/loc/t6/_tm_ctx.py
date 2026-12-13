import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
KW = [
    "node", "kill streak", "kills remaining", "kill remaining", "team leader",
    "orbital", "beacon", "waypoint", "switching sides", "round start", "last round",
    "overtime", "sudden death", "multikill", "funkiller", "fly swatter", "grim reaper",
    "payback", "hattrick", "bomb", "code of power", "capture", "defend", "neutron",
    "intercooler", "nucleon", "electromagnetic", "jam", "verge of victory", "lead",
    "eliminate", "points remaining", "match over", "you win", "you lose", "escalation",
    "countdown", "domination", "quick", "acquired", "equipped", "activated", "recharger",
    "war cannon", "turbine", "armor", "sentry", "shield",
]
rows = []
for line in open(os.path.join(ROOT, "loc", "t3", "master.jsonl"), encoding="utf-8"):
    if not line.strip():
        continue
    r = json.loads(line)
    src = r["source"]
    low = src.lower()
    if len(src) < 80 and any(k in low for k in KW):
        rows.append((src, r["zh"]))
seen = set()
out = []
for s, z in rows:
    k = (s, z)
    if k in seen:
        continue
    seen.add(k)
    out.append("%s\t%s" % (s, z))
with open(os.path.join(ROOT, "loc", "t6", "_tm_ctx.txt"), "w", encoding="utf-8") as f:
    f.write("\n".join(out) + "\n")
print(len(out))
