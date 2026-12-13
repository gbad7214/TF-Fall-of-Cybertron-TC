#!/usr/bin/env python3
"""Validate one T6 translation batch file against its todo list.

Usage: python loc/t6/check_batch.py b026
Checks: JSON validity, exact id coverage, non-empty, placeholder/tag
signature & order, \\n and `q counts, accidental unchanged long text.
Exit 0 = pass.
"""
import collections
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import intloc  # noqa: E402


def main():
    if len(sys.argv) < 2:
        print("usage: check_batch.py bNNN [bNNN ...]")
        return 2
    total_bad = 0
    for batch in sys.argv[1:]:
        todo_p = os.path.join(HERE, "%s_todo.jsonl" % batch)
        zh_p = os.path.join(HERE, "%s_zh.jsonl" % batch)
        problems = []
        todo = {}
        order = []
        for line in open(todo_p, encoding="utf-8"):
            if not line.strip():
                continue
            r = json.loads(line)
            todo[r["id"]] = r
            order.append(r["id"])
        got = {}
        if not os.path.exists(zh_p):
            print("%s: MISSING %s" % (batch, zh_p))
            total_bad += 1
            continue
        for n, line in enumerate(open(zh_p, encoding="utf-8"), 1):
            if not line.strip():
                continue
            try:
                r = json.loads(line)
            except Exception as e:
                problems.append("line %d: bad json: %s" % (n, e))
                continue
            if "id" not in r or "zh" not in r:
                problems.append("line %d: missing id/zh" % n)
                continue
            if r["id"] in got:
                problems.append("%s: duplicate id" % r["id"])
            got[r["id"]] = r["zh"]
        for i in order:
            if i not in got:
                problems.append("%s: missing translation" % i)
        for i in got:
            if i not in todo:
                problems.append("%s: extra id not in todo" % i)
        for i in order:
            if i not in got:
                continue
            s, z = todo[i]["source"], got[i]
            if not z.strip():
                problems.append("%s: empty" % i)
                continue
            if not intloc.sig_equal(intloc.signature(s), intloc.signature(z)):
                problems.append("%s: placeholder/tag mismatch | %s => %s" % (i, s, z))
            elif intloc.tag_sequence(s) != intloc.tag_sequence(z):
                problems.append("%s: tag order mismatch" % i)
            if s.count("\\n") != z.count("\\n"):
                problems.append("%s: backslash-n count mismatch" % i)
            if s.count("`q") != z.count("`q"):
                problems.append("%s: `q count mismatch" % i)
            if z == s and len(intloc.TAG_STRIP_RE.sub("", s).strip()) > 3:
                problems.append("%s: unchanged source" % i)
        if problems:
            total_bad += 1
            print("%s: %d problem(s)" % (batch, len(problems)))
            for p in problems:
                print("  -", p)
        else:
            print("%s: OK %d/%d" % (batch, len(got), len(todo)))
    return 0 if total_bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
