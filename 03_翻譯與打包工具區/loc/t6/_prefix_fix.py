# -*- coding: utf-8 -*-
"""One-off pre-phase fixes: Vortex check, erhua cleanup, Q044/Q050/Q086."""
import io, json

SRC = io.open('INT/Switchboard.int', encoding='utf-8', newline='').read().split('\r\n')
def key_of(line):
    return SRC[line - 1].split('=', 1)[0]
def src_of(line):
    return SRC[line - 1].split('=', 1)[1]

changes = {
    29:  '派對終結者！！',
    395: '自己想辦法吧，鏽斑大人！',
    396: '我是說「大人」啦。',
    1352: None,  # erhua handled below
    1429: None,
    1433: None,
    1450: None,
    1451: None,
    1511: None,
    1551: '空間不夠！交給你了！',
}

master = {}
order = []
for line in io.open('loc/t3/master.jsonl', encoding='utf-8'):
    if line.strip():
        r = json.loads(line)
        master[r['source']] = r['zh']
        order.append(r['source'])

def put(line, newzh):
    s = src_of(line)
    assert s in master, (line, key_of(line))
    old = master[s]
    master[s] = newzh
    print('%d %s\n  old: %s\n  new: %s' % (line, key_of(line), old, newzh))

# explicit rewrites
for line in (29, 395, 396, 1551):
    put(line, changes[line])

# erhua: targeted substitutions on existing translations
subs = [
    (1352, '玩意兒', '玩意'),
    (1429, '玩意兒', '玩意'),
    (1433, '哥們兒', '弟兄'),
    (1450, '玩意兒', '玩意'),
    (1451, '玩意兒', '玩意'),
    (1511, '玩意兒', '玩意'),
]
for line, a, b in subs:
    s = src_of(line)
    old = master[s]
    assert a in old, (line, a, old)
    put(line, old.replace(a, b))

with io.open('loc/t3/master.jsonl', 'w', encoding='utf-8', newline='\n') as f:
    for s in order:
        f.write(json.dumps({'source': s, 'zh': master[s]}, ensure_ascii=False) + '\n')
print('master entries:', len(master))
