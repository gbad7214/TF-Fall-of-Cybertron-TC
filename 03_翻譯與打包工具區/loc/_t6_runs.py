import json, collections
units=[json.loads(l) for l in open('loc/units.jsonl',encoding='utf-8')]
sb=[u for u in units if u['file']=='Switchboard.int']
# section runs in order
runs=[]
prev=None
for i,u in enumerate(sb):
    if u['section']!=prev:
        runs.append([u['section'],i,i])
        prev=u['section']
    else:
        runs[-1][2]=i
print('runs',len(runs))
for name,a,b in runs:
    print('%-14s units %4d..%4d  count %4d  lines %d..%d' % (name,a,b,b-a+1,sb[a]['line'],sb[b]['line']))
print('total',len(sb))
