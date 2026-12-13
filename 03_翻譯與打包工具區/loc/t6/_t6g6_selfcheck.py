import json, re

bad = []
m = {}
for b in ['b059', 'b060', 'b061']:
    todo = {}
    for l in open('loc/t6/%s_todo.jsonl' % b, encoding='utf-8'):
        if l.strip():
            r = json.loads(l)
            todo[r['id']] = r
    for l in open('loc/t6/%s_zh.jsonl' % b, encoding='utf-8'):
        if not l.strip():
            continue
        r = json.loads(l)
        z = r['zh']
        s = todo[r['id']]['source']
        if '"' in z:
            bad.append((b, r['id'], 'ascii dquote'))
        if z != z.strip():
            bad.append((b, r['id'], 'whitespace'))
        for w in ['哥們', '玩意兒', '咱', '俺', '咋', '啥', '靠譜', '牛逼', '忽悠',
                  '折騰', '得瑟', '大夥兒', '這會兒', '那會兒', '事兒', '頭兒', '自個兒', '甭']:
            if w in z:
                bad.append((b, r['id'], 'word:' + w))
        if re.search(r'[a-zA-Z]', z):
            bad.append((b, r['id'], 'latin:' + z))
        if s in m and m[s] != z:
            bad.append((b, r['id'], 'tm-conflict ' + s))
        m[s] = z
print('problems:', len(bad))
for x in bad:
    print(x)
