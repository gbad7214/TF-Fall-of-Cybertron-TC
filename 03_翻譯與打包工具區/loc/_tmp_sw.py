# -*- coding: utf-8 -*-
import json, re
hits = []
for path in ['loc/tm.jsonl', 'loc/t3/master.jsonl']:
    try:
        f = open(path, encoding='utf-8')
    except OSError:
        continue
    for l in f:
        if 'hockwave' not in l:
            continue
        r = json.loads(l)
        src = r.get('source') or r.get('src') or ''
        tgt = r.get('zh') or r.get('target') or ''
        if re.search(r'shockwave', src, re.I) and 'Shockwave' not in src:
            hits.append((path, src, tgt))
out = open('loc/_tmp_sw.txt', 'w', encoding='utf-8')
for h in hits[:60]:
    out.write(' | '.join(h) + '\n')
out.close()
print(len(hits))
