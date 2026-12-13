# -*- coding: utf-8 -*-
import json, re, sys, os
sys.path.insert(0, os.path.join(os.getcwd(), 'tools'))
import intloc
rows = []
for b in ['b041', 'b042', 'b043']:
    for l in open('loc/t6/%s_zh.jsonl' % b, encoding='utf-8'):
        r = json.loads(l); r['batch'] = b; rows.append(r)
src = {}
for b in ['b041', 'b042', 'b043']:
    for l in open('loc/t6/%s_todo.jsonl' % b, encoding='utf-8'):
        if l.strip():
            r = json.loads(l); src[r['id']] = r
w = 0
for r in rows:
    s = src[r['id']]['source'].strip(); z = r['zh'].strip()
    if len(s) <= 6:
        continue
    ws, wz = intloc.disp_width(s), intloc.disp_width(z)
    if wz > 90 or (ws and wz > ws * 1.3):
        w += 1
        print('WIDTH', r['batch'], r['id'], ws, '->', wz, z[:20])
print('width warnings', w, 'of', len(rows))
