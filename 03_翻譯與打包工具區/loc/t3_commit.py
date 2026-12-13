#!/usr/bin/env python3
"""Commit one T3 batch translation and emit loc/batches/<batch>.jsonl.

Usage: python loc/t3_commit.py b008
Reads:
  loc/t3/<batch>_input.jsonl
  loc/t3/<batch>_zh.jsonl       {"id": <work id>, "zh": <translation>}
Updates:
  loc/t3/master.jsonl
Writes:
  loc/batches/<batch>.jsonl     {"id": <unit id>, "zh": <translation>}
Refuses on missing coverage or placeholder/tag/backtick mismatch.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
T3 = os.path.join(HERE, "t3")
BATCHES = os.path.join(HERE, "batches")
MASTER = os.path.join(T3, "master.jsonl")

sys.path.insert(0, os.path.join(ROOT, "tools"))
import intloc  # noqa: E402


def load_master():
    m = {}
    if os.path.exists(MASTER):
        for line in open(MASTER, encoding="utf-8"):
            line = line.strip()
            if line:
                r = json.loads(line)
                m[r["source"]] = r["zh"]
    return m


def save_master(m):
    with open(MASTER, "w", encoding="utf-8", newline="\n") as f:
        for s, z in m.items():
            f.write(json.dumps({"source": s, "zh": z}, ensure_ascii=False) + "\n")


def check(src, zh):
    problems = []
    if not zh.strip():
        problems.append("empty")
    if intloc.signature(src) != intloc.signature(zh):
        problems.append("placeholder/tag mismatch %r vs %r" %
                        (sorted(intloc.signature(src)), sorted(intloc.signature(zh))))
    if intloc.tag_sequence(src) != intloc.tag_sequence(zh):
        problems.append("tag order mismatch")
    if src.count("\\n") != zh.count("\\n"):
        problems.append("\\n count mismatch")
    if src.count("`q") != zh.count("`q"):
        problems.append("`q count mismatch")
    return problems


def main():
    batch = sys.argv[1]
    units = [json.loads(l) for l in open(os.path.join(T3, "%s_input.jsonl" % batch),
                                         encoding="utf-8") if l.strip()]
    master = load_master()

    zhpath = os.path.join(T3, "%s_zh.jsonl" % batch)
    got = {}
    for line in open(zhpath, encoding="utf-8"):
        line = line.strip()
        if not line:
            continue
        r = json.loads(line)
        got[r["id"]] = r["zh"]

    missing = sorted({u["source"] for u in units if u["source"] not in master})
    bad = []
    added = 0
    for u in units:
        if u["source"] in master:
            continue
        if u["id"] not in got:
            bad.append("%s: missing translation" % u["id"])
            continue
        zh = got[u["id"]]
        for p in check(u["source"], zh):
            bad.append("%s: %s" % (u["id"], p))
        if u["id"] in got and all(check(u["source"], got[u["id"]]) == [] for _ in (0,)):
            if u["source"] not in master:
                master[u["source"]] = zh
                added += 1
    leftover = [s for s in missing if s not in master]
    if bad or leftover:
        for b in bad[:40]:
            print("BAD", b)
        print("missing coverage:", len(leftover))
        return 2

    save_master(master)
    os.makedirs(BATCHES, exist_ok=True)
    out = []
    for u in units:
        out.append({"id": u["id"], "zh": master[u["source"]]})
    opath = os.path.join(BATCHES, "%s.jsonl" % batch)
    with open(opath, "w", encoding="utf-8", newline="\n") as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("batch=%s units=%d new_sources=%d master=%d -> %s" %
          (batch, len(out), added, len(master), opath))
    return 0


if __name__ == "__main__":
    sys.exit(main())
