# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, 'tools')
import intloc
files = intloc.PC_FILES
print("| 檔案 | 行數（原/譯） | CRLF | BOM | 檔尾換行 | 結果 |")
print("|---|---:|---|---|---|---|")
ok = True
for f in files:
    sl, st = intloc.read_lines(os.path.join('INT', f))
    tl, tt = intloc.read_lines(os.path.join('int_zhTW', f))
    sb = open(os.path.join('INT', f), 'rb').read()
    tb = open(os.path.join('int_zhTW', f), 'rb').read()
    good = (len(sl) == len(tl) and st == tt and sb.count(b'\r\n') == tb.count(b'\r\n')
            and (sb.startswith(b'\xef\xbb\xbf') == tb.startswith(b'\xef\xbb\xbf')))
    ok = ok and good
    print("| %s | %d / %d | %d / %d | %s | %s | %s |" % (
        f, len(sl), len(tl), sb.count(b'\r\n'), tb.count(b'\r\n'),
        '無', '一致' if st == tt else '不一致', 'OK' if good else 'FAIL'))
print('ALL OK' if ok else 'FAIL')
