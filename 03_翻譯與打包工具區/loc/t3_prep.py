#!/usr/bin/env python3
"""Prepare one T3 batch: find still-untranslated unique source strings.

Usage: python loc/t3_prep.py b008
Outputs:
  loc/t3/<batch>_todo.jsonl   {"id","source","section","key"} for unique missing sources
  loc/t3/<batch>_terms.tsv    glossary terms that occur in this batch
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
T3 = os.path.join(HERE, "t3")
MASTER = os.path.join(T3, "master.jsonl")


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
            raw = (p[7].strip() or p[5].strip())
            if en:
                terms.append((p[0].strip(), en, raw))
    return terms


def main():
    batch = sys.argv[1]
    inp = os.path.join(T3, "%s_input.jsonl" % batch)
    units = [json.loads(l) for l in open(inp, encoding="utf-8") if l.strip()]
    master = load_master()
    seen = set()
    missing = []
    for u in units:
        s = u["source"]
        if s in seen:
            continue
        seen.add(s)
        if s not in master:
            missing.append(u)
    todo = os.path.join(T3, "%s_todo.jsonl" % batch)
    with open(todo, "w", encoding="utf-8", newline="\n") as f:
        for u in missing:
            f.write(json.dumps({"id": u["id"], "source": u["source"],
                                "section": u["section"], "key": u["key"]},
                               ensure_ascii=False) + "\n")
    terms = load_terms()
    used = []
    for cat, en, zh in terms:
        low = en.lower()
        if any(low in u["source"].lower() for u in missing):
            used.append((cat, en, zh))
    tpath = os.path.join(T3, "%s_terms.tsv" % batch)
    with open(tpath, "w", encoding="utf-8", newline="\n") as f:
        f.write("類別\t原文\t定稿譯名\n")
        for row in used:
            f.write("\t".join(row) + "\n")
    print("batch=%s units=%d unique=%d missing=%d terms=%d" %
          (batch, len(units), len(seen), len(missing), len(used)))
    print("todo ->", todo)
    print("terms ->", tpath)


if __name__ == "__main__":
    main()
