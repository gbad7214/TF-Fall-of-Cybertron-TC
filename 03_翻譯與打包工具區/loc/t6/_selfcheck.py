import collections
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
src = {}
for b in ("b032", "b033", "b034"):
    for line in open(os.path.join(HERE, "%s_todo.jsonl" % b), encoding="utf-8"):
        r = json.loads(line)
        src[r["id"]] = r["source"]
pairs = []
for b in ("b032", "b033", "b034"):
    for line in open(os.path.join(HERE, "%s_zh.jsonl" % b), encoding="utf-8"):
        r = json.loads(line)
        pairs.append((b, r["id"], src[r["id"]], r["zh"]))
issues = []
rev = collections.defaultdict(set)
for b, i, s, z in pairs:
    if '"' in z or "'" in z:
        issues.append((i, "quote", z))
    if z != z.strip():
        issues.append((i, "space pad", z))
    if "\n" in z or "\r" in z:
        issues.append((i, "newline", z))
    if "  " in z:
        issues.append((i, "double space", z))
    rev[s].add(z)
for s, zs in rev.items():
    if len(zs) > 1:
        issues.append(("TM", s, zs))
print("issues", len(issues))
for x in issues:
    print(json.dumps(x, ensure_ascii=False))
