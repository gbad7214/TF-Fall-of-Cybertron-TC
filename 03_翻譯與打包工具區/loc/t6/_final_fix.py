# -*- coding: utf-8 -*-
import io, json
SRC = io.open('INT/Switchboard.int', encoding='utf-8', newline='').read().split('\r\n')
def src_of(line):
    return SRC[line - 1].split('=', 1)[1]

master = {}
order = []
for line in io.open('loc/t3/master.jsonl', encoding='utf-8'):
    if line.strip():
        r = json.loads(line)
        master[r['source']] = r['zh']
        order.append(r['source'])

def put(line, newzh_or_func):
    s = src_of(line)
    assert s in master, (line, s[:40])
    old = master[s]
    new = newzh_or_func(old) if callable(newzh_or_func) else newzh_or_func
    assert new != old, (line, 'unchanged')
    master[s] = new
    print('%d\n  OLD %s\n  NEW %s' % (line, old, new))

# Seeker unification -> 追擊者 (aligned with glossary Battle Seeker=戰鬥追擊者)
put(592, lambda z: z.replace('追蹤者', '追擊者'))
put(593, lambda z: z.replace('追蹤者', '追擊者'))
put(1694, lambda z: z.replace('搜索者', '追擊者'))
put(1697, lambda z: z.replace('搜索者', '追擊者'))

# Q107
put(2330, '我看到你——正盯著我看呢。')
# Q115
put(2862, '打起人來就越狠！')
# Q118
put(2956, '（尖叫聲）')
# Q121
put(3116, '你們這根本像在幫他搔癢！')
# Q122 restore VO script note verbatim
put(3222, lambda z: src_of(3222))

with io.open('loc/t3/master.jsonl', 'w', encoding='utf-8', newline='\n') as f:
    for s in order:
        f.write(json.dumps({'source': s, 'zh': master[s]}, ensure_ascii=False) + '\n')
print('master entries:', len(master))
