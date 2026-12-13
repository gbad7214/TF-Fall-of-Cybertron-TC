import json, os
units=[json.loads(l) for l in open('loc/units.jsonl',encoding='utf-8')]
sb=[u for u in units if u['file']=='Switchboard.int']
os.makedirs('loc/t6',exist_ok=True)
B=100
for n in range(0, len(sb), B):
    chunk=sb[n:n+B]
    bno=26+ n//B
    batch='b%03d'%bno
    p='loc/t6/%s_input.jsonl'%batch
    if os.path.exists(p):
        continue
    with open(p,'w',encoding='utf-8',newline='\n') as f:
        for u in chunk:
            f.write(json.dumps({'id':u['id'],'source':u['source'],'section':u['section'],'key':u['key']},ensure_ascii=False)+'\n')
print('batches', (len(sb)+B-1)//B, 'last size', len(sb)%B)
print('first18 units', sum(1 for n in range(0,1800)))
