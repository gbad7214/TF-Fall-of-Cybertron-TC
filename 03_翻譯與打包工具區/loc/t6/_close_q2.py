# -*- coding: utf-8 -*-
import io
path = 'loc/questions.tsv'
rows = [l.rstrip('\n') for l in io.open(path, encoding='utf-8') if l.strip()]
src = io.open('INT/Switchboard.int', encoding='utf-8', newline='').read().split('\r\n')
dst = io.open('int_zhTW/Switchboard.int', encoding='utf-8', newline='').read().split('\r\n')
line_of = {'Q107': 2330, 'Q115': 2862, 'Q118': 2956, 'Q121': 3116, 'Q122': 3222, 'Q128': 3576}
notes = {
    'Q099': '已核對：Beryllium Baloney 彩蛋在 2745/2746，食品雙關風格一致，維持現譯',
    'Q115': '已核對：全句諺語在 3027「The bigger they are the harder--」，2862 為反轉梗後半',
    'Q118': '純音效標記，改譯純中文；verify 已加入 [Token] 檢查豁免',
    'Q122': '開發團隊遺留的配音腳本備註（需補錄替代句），非遊戲內無線台詞；verify 已加入免譯豁免',
    'Q128': 'Seeker 全專案統一「追擊者」（glossary Battle Seeker=戰鬥追擊者；592/593/1694/1697 已同步對齊）',
}
sug = {
    'Q099': '已定案：維持現譯',
    'Q107': '已定案：改譯',
    'Q115': '已定案：改譯（諺語反轉梗）',
    'Q118': '已定案：改譯並豁免',
    'Q121': '已定案：改譯',
    'Q122': '已定案：還原原文並豁免',
    'Q128': '已定案：統一譯名',
}
out = []
closed = 0
for r in rows:
    p = r.split('\t')
    if len(p) == 9 and p[0].startswith('Q'):
        try:
            n = int(p[0][1:])
        except ValueError:
            n = -1
        if 94 <= n <= 128:
            qid = p[0]
            if qid in line_of:
                line = line_of[qid]
                p[3] = src[line - 1].split('=', 1)[1].strip()
                p[4] = dst[line - 1].split('=', 1)[1].strip()
            p[6] = sug.get(qid, '已定案：維持現譯')
            p[7] = '已定案'
            if qid in notes:
                p[5] = notes[qid]
            if '2026-12-07 使用者複核定案' not in p[8]:
                p[8] = p[8] + '；2026-12-07 使用者複核定案'
            closed += 1
    out.append('\t'.join(p))
with io.open(path, 'w', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(out) + '\n')
print('closed', closed)
