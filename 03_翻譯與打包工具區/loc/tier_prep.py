#!/usr/bin/env python3
"""Prepare one tier batch (t4/t5/...): unique missing sources + used terms.

Usage: python loc/tier_prep.py t4 b024
Reads  loc/<tier>/<batch>_input.jsonl
Writes loc/<tier>/<batch>_todo.jsonl and <batch>_terms.tsv
Shares loc/t3/master.jsonl as the project translation memory.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MASTER = os.path.join(HERE, "t3", "master.jsonl")


def load_master():
    m = {}
    if os.path.exists(MASTER):
        for line in open(MASTER, encoding="utf-8"):
            line = line.strip()
            if line:
                r = json.loads(line)
                m[r["source"]] = r["zh"]
    return m


def load_terms():
    terms = []
    path = os.path.join(HERE, "glossary.tsv")
    with open(path, encoding="utf-8-sig") as f:
        next(f, None)
        for line in f:
            p = line.rstrip("\n").split("\t")
            if len(p) < 6:
                continue
            p += [""] * (9 - len(p))
            en = p[1].strip()
            raw = p[7].strip() or p[5].strip()
            if en:
                terms.append((p[0].strip(), en, raw))
    return terms


def main():
    tier, batch = sys.argv[1], sys.argv[2]
    base = os.path.join(HERE, tier)
    inp = os.path.join(base, "%s_input.jsonl" % batch)
    units = [json.loads(l) for l in open(inp, encoding="utf-8") if l.strip()]
    master = load_master()
    seen, missing = set(), []
    for u in units:
        s = u["source"]
        if s in seen:
            continue
        seen.add(s)
        if s not in master:
            missing.append(u)
    with open(os.path.join(base, "%s_todo.jsonl" % batch), "w",
              encoding="utf-8", newline="\n") as f:
        for u in missing:
            f.write(json.dumps({"id": u["id"], "source": u["source"],
                                "section": u["section"], "key": u["key"]},
                               ensure_ascii=False) + "\n")
    terms = load_terms()
    used = [t for t in terms
            if any(t[1].lower() in u["source"].lower() for u in missing)]
    with open(os.path.join(base, "%s_terms.tsv" % batch), "w",
              encoding="utf-8", newline="\n") as f:
        f.write("類別\t原文\t定稿譯名\n")
        for row in used:
            f.write("\t".join(row) + "\n")
    print("tier=%s batch=%s units=%d unique=%d missing=%d terms=%d" %
          (tier, batch, len(units), len(seen), len(missing), len(used)))


if __name__ == "__main__":
    main()
