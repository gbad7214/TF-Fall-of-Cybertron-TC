import glob
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
mine_src = {}
for b in ("b032", "b033", "b034"):
    for line in open(os.path.join(HERE, "%s_todo.jsonl" % b), encoding="utf-8"):
        r = json.loads(line)
        mine_src[r["id"]] = r["source"]
mine = {}
for b in ("b032", "b033", "b034"):
    for line in open(os.path.join(HERE, "%s_zh.jsonl" % b), encoding="utf-8"):
        r = json.loads(line)
        mine[r["id"]] = r["zh"]

other = {}
for todo_p in sorted(glob.glob(os.path.join(HERE, "b0*_todo.jsonl"))):
    b = os.path.basename(todo_p)[:4]
    if b in ("b032", "b033", "b034"):
        continue
    zh_p = todo_p.replace("_todo.jsonl", "_zh.jsonl")
    if not os.path.exists(zh_p):
        continue
    t = {}
    for line in open(todo_p, encoding="utf-8"):
        r = json.loads(line)
        t[r["id"]] = r["source"]
    for line in open(zh_p, encoding="utf-8"):
        r = json.loads(line)
        s = t.get(r["id"])
        if s is not None:
            other.setdefault(s, []).append((r["zh"], b, r["id"]))

out = []
for i, s in mine_src.items():
    for zh, b, oid in other.get(s, []):
        if zh != mine[i]:
            out.append("%s\t%s\t%s\t%s\t%s\t%s" % (b, oid, zh, i, mine[i], s))
with open(os.path.join(HERE, "_conf.txt"), "w", encoding="utf-8") as f:
    f.write("\n".join(out) + "\n")
print(len(out))
