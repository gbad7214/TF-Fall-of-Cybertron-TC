import json, re, collections, csv
rows = []
for b in ['b041', 'b042', 'b043']:
    for l in open('loc/t6/%s_zh.jsonl' % b, encoding='utf-8'):
        r = json.loads(l); r['batch'] = b; rows.append(r)
src = {}
for b in ['b041', 'b042', 'b043']:
    for l in open('loc/t6/%s_todo.jsonl' % b, encoding='utf-8'):
        if l.strip():
            r = json.loads(l); src[r['id']] = r
# ascii letters / 震波 / double spaces
for r in rows:
    z = r['zh']; s = src[r['id']]['source']
    if re.search(r'[A-Za-z]', z):
        print('LATIN', r['batch'], r['id'], z)
    if '震波' in z.replace('震盪波', ''):
        print('SHOCKWAVE-WORD', r['batch'], r['id'], z)
    if '  ' in z:
        print('DBLSPACE', r['batch'], r['id'], z)
# glossary term check (core must appear in zh)
gl = []
for row in csv.reader(open('loc/glossary.tsv', encoding='utf-8-sig'), delimiter='\t'):
    if len(row) >= 6 and row[2].strip().isdigit():
        gl.append(row)
missing = collections.Counter()
for r in rows:
    s = src[r['id']]['source']; z = r['zh']
    low = s.lower()
    for row in gl:
        en = row[1]
        if len(en) < 2 or en.lower() not in low:
            continue
        if not re.search(r'(?<![A-Za-z])' + re.escape(en) + r'(?![A-Za-z])', s):
            continue
        core = row[5]
        if core and core not in z:
            missing[(en, core, row[0])] += 1
            print('TERM?', r['batch'], r['id'], en, '->', core, '|', s, '|', z)
print('rows', len(rows))
