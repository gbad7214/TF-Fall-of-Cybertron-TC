import glob
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))


def norm(s):
    s = s.replace("\ufffd", " ")
    s = s.replace("\u2014", "-").replace("\u2013", "-").replace("\u2015", "-")
    s = re.sub(r"-{2,}", "-", s)
    s = re.sub(r"[\s]+", " ", s)
    s = re.sub(r"[.!?]+$", "", s.strip())
    return s.lower()


pairs = {}
for zh_p in sorted(glob.glob(os.path.join(ROOT, "loc", "t*", "b*_zh.jsonl"))):
    todo_p = zh_p.replace("_zh.jsonl", "_todo.jsonl")
    if not os.path.exists(todo_p):
        continue
    todo = {}
    for line in open(todo_p, encoding="utf-8"):
        if line.strip():
            r = json.loads(line)
            todo[r["id"]] = r
    for line in open(zh_p, encoding="utf-8"):
        if not line.strip():
            continue
        r = json.loads(line)
        t = todo.get(r["id"])
        if not t:
            continue
        pairs.setdefault(norm(t["source"]), []).append(
            (r["zh"], os.path.basename(zh_p), r["id"], t["source"])
        )

for line in open(os.path.join(ROOT, "loc", "t3", "master.jsonl"), encoding="utf-8"):
    if not line.strip():
        continue
    r = json.loads(line)
    pairs.setdefault(norm(r["source"]), []).append((r["zh"], "master", "", r["source"]))

out = []
for b in ("b032", "b033", "b034"):
    out.append("=== %s ===" % b)
    for line in open(os.path.join(HERE, "%s_todo.jsonl" % b), encoding="utf-8"):
        if not line.strip():
            continue
        t = json.loads(line)
        hits = pairs.get(norm(t["source"]))
        if hits:
            uniq = []
            for h in hits:
                if h[0] not in [u[0] for u in uniq]:
                    uniq.append(h)
            out.append("%s\t%s" % (t["id"], t["source"]))
            for zh, src, i, s0 in uniq[:3]:
                flag = "" if s0 == t["source"] else "  <src:%s>" % s0
                out.append("    %s  [%s %s]%s" % (zh, src, i, flag))
with open(os.path.join(HERE, "_tm_hits.txt"), "w", encoding="utf-8") as f:
    f.write("\n".join(out) + "\n")
print("done", len(pairs))
