# -*- coding: utf-8 -*-
import json, re, csv, collections
src = {}
zh = {}
for b in ['b041', 'b042', 'b043']:
    for l in open('loc/t6/%s_todo.jsonl' % b, encoding='utf-8'):
        if l.strip():
            r = json.loads(l); src[r['id']] = r; r['batch'] = b
    for l in open('loc/t6/%s_zh.jsonl' % b, encoding='utf-8'):
        if l.strip():
            r = json.loads(l); zh[r['id']] = r['zh']

gl = []
for row in csv.reader(open('loc/glossary.tsv', encoding='utf-8-sig'), delimiter='\t'):
    if len(row) >= 8 and row[2].strip().isdigit():
        core = (row[7].strip() or row[5]).split('（')[0].strip()
        gl.append((row[0], row[1], core, row[7]))

out = open('loc/t6/_t6g6_terms.out', 'w', encoding='utf-8')
warn = 0
for i, u in src.items():
    s, z = u['source'], zh[i]
    low = s.lower()
    for cat, en, core, final in gl:
        if len(en) < 2 or en.lower() not in low:
            continue
        if not re.search(r'(?<![A-Za-z])' + re.escape(en) + r'(?![A-Za-z])', s):
            continue
        if cat in ('UI術語', '零件', '模式') and low.strip() != en.lower():
            continue
        if en == 'Shockwave' and not (('shockwave attack' in low) or ('shockwave ability' in low)):
            pass
        if core and core not in z:
            warn += 1
            out.write('%s|%s|%s|%s|%s|%s\n' % (u['batch'], i, en, core, s, z))
out.close()
print('term warnings', warn)
print('rows', len(src), len(zh))
