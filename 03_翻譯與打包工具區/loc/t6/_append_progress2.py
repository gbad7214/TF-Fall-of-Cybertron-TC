# -*- coding: utf-8 -*-
import io
warn = {44:0,45:1,46:0,47:10,48:1,49:2,50:25,51:3,52:0,53:5,54:0,55:3,
        56:13,57:0,58:5,59:1,60:9,61:1}
units = {61: 55}
lines = []
cum = 5866
for b in range(44, 62):
    n = units.get(b, 100)
    cum += n
    lines.append('\t'.join(['b%03d' % b, 'T6', 'Switchboard.int', str(n),
                            str(cum), '0', str(warn[b]), '2026-12-07 22:55']))
with io.open('loc/progress.tsv', 'a', encoding='utf-8', newline='') as f:
    for line in lines:
        f.write(line + '\r\n')
print('appended', len(lines), 'rows; cumulative', cum)
