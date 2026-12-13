# -*- coding: utf-8 -*-
import io
path = 'loc/questions.tsv'
rows = [l.rstrip('\n') for l in io.open(path, encoding='utf-8') if l.strip()]
out = []
changed = []
for r in rows:
    p = r.split('\t')
    if len(p) == 9 and p[0].startswith('Q'):
        try:
            n = int(p[0][1:])
        except ValueError:
            n = -1
        if 35 <= n <= 93:
            nid = p[0]
            if nid == 'Q044':
                p[3] = '派對終結者！！'
                p[6] = '已定案：改譯「派對終結者！！」'
            elif nid == 'Q050':
                p[4] = '我是說「大人」啦。'
                p[5] = 'Sir Rust-A-Lot 的雙關；同段 395 行暱稱已改「鏽斑大人」，兩句皆含「大人」'
                p[6] = '已定案：改譯並對齊綽號'
            elif nid == 'Q082':
                p[4] = p[4].replace('哥們兒', '弟兄')
                p[6] = '已定案：改譯（去除兒化音）'
            elif nid == 'Q084':
                p[4] = p[4].replace('玩意兒', '玩意')
                p[6] = '已定案：改譯（去除兒化音）'
            elif nid == 'Q086':
                p[4] = '空間不夠！交給你了！'
                p[6] = '已定案：改譯'
            else:
                p[6] = '已定案：維持現譯'
            p[7] = '已定案'
            if '2026-12-07 使用者核對後定案' not in p[8]:
                p[8] = p[8] + '；2026-12-07 使用者核對後定案'
            changed.append(nid)
    out.append('\t'.join(p))
with io.open(path, 'w', encoding='utf-8', newline='\n') as f:
    for r in out:
        f.write(r + '\n')
print('rows', len(out), 'closed', len(changed), changed[0], '..', changed[-1])
