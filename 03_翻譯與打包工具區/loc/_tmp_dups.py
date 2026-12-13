import json, collections
allr = []
for b in ['b041', 'b042', 'b043']:
    for l in open('loc/t6/%s_todo.jsonl' % b, encoding='utf-8'):
        if l.strip():
            r = json.loads(l)
            r['batch'] = b
            allr.append(r)
c = collections.Counter(r['source'] for r in allr)
for s, n in c.items():
    if n > 1:
        print(n, len(s), repr(s), [r['id'] + '/' + r['batch'] for r in allr if r['source'] == s])
