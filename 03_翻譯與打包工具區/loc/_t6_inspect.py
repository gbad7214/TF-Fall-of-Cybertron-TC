import json, collections
units=[json.loads(l) for l in open('loc/units.jsonl',encoding='utf-8')]
sb=[u for u in units if u['file']=='Switchboard.int']
print('count', len(sb))
print('kinds', collections.Counter(u['kind'] for u in sb))
print('sections', len(set(u['section'] for u in sb)))
for s,c in collections.Counter(u['section'] for u in sb).most_common():
    print('%-40s %d' % (s,c))
print('--- first 8 ---')
for u in sb[:8]:
    print(json.dumps(u, ensure_ascii=False))
print('--- sample every 200 ---')
for u in sb[::200]:
    print(json.dumps(u, ensure_ascii=False))
