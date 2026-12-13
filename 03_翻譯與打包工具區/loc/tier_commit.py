#!/usr/bin/env python3
"""Commit one tier batch (t4/t5/...) and emit loc/batches/<batch>.jsonl.

Usage: python loc/tier_commit.py t4 b024
Shares loc/t3/master.jsonl and loc/t3/overrides.json.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
MASTER = os.path.join(HERE, "t3", "master.jsonl")
OVERRIDES = os.path.join(HERE, "t3", "overrides.json")
BATCHES = os.path.join(HERE, "batches")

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
        problems.append("placeholder/tag mismatch")
    if intloc.tag_sequence(src) != intloc.tag_sequence(zh):
        problems.append("tag order mismatch")
    if src.count("\\n") != zh.count("\\n"):
        problems.append("\\n count mismatch")
    if src.count("`q") != zh.count("`q"):
        problems.append("`q count mismatch")
    return problems


def main():
    tier, batch = sys.argv[1], sys.argv[2]
    base = os.path.join(HERE, tier)
    units = [json.loads(l) for l in open(os.path.join(base, "%s_input.jsonl" % batch),
                                         encoding="utf-8") if l.strip()]
    master = load_master()
    got = {}
    for line in open(os.path.join(base, "%s_zh.jsonl" % batch), encoding="utf-8"):
        line = line.strip()
        if line:
            r = json.loads(line)
            got[r["id"]] = r["zh"]

    bad, pending = [], {}
    keep_terms = intloc.load_keep_terms(intloc.load_glossary())
    for u in units:
        s = u["source"]
        if s in master or s in pending:
            continue
        if u["id"] not in got:
            if (intloc.is_template_only(s) or intloc.is_key_name(s)
                    or intloc.is_keep_source(s, keep_terms)):
                pending[s] = s
            else:
                bad.append("%s: missing translation" % u["id"])
            continue
        zh = got[u["id"]]
        for p in check(s, zh):
            bad.append("%s: %s" % (u["id"], p))
        pending[s] = zh
    leftover = [s for s in {u["source"] for u in units}
                if s not in master and s not in pending]
    if bad or leftover:
        for b in bad[:40]:
            print("BAD", b)
        print("missing coverage:", len(leftover))
        return 2

    for s, z in pending.items():
        master[s] = z
    save_master(master)
    os.makedirs(BATCHES, exist_ok=True)
    overrides = {}
    if os.path.exists(OVERRIDES):
        overrides = json.load(open(OVERRIDES, encoding="utf-8"))
    out = [{"id": u["id"], "zh": overrides.get(u["id"], master[u["source"]])}
           for u in units]
    opath = os.path.join(BATCHES, "%s.jsonl" % batch)
    with open(opath, "w", encoding="utf-8", newline="\n") as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("tier=%s batch=%s units=%d new_sources=%d master=%d -> %s" %
          (tier, batch, len(out), len(pending), len(master), opath))
    return 0


if __name__ == "__main__":
    sys.exit(main())
