# -*- coding: utf-8 -*-
import io, collections, os, sys
sys.path.insert(0, 'tools')
import intloc

c = collections.Counter()
for l in io.open('loc/verify_T1_T6_final.log', encoding='utf-8'):
    if not l.startswith('WARN'):
        continue
    if 'width ' in l:
        c['width'] += 1
    elif "term '" in l:
        c['term'] += 1
    elif 'ascii token' in l:
        c['ascii'] += 1
    elif 'halfwidth' in l:
        c['punct'] += 1
    elif 'TM inconsistency' in l:
        c['tm'] += 1
    else:
        c['other'] += 1
print('warnings', dict(c), 'sum', sum(c.values()))

ok = True
for f in intloc.PC_FILES:
    sl, st = intloc.read_lines(os.path.join('INT', f))
    tl, tt = intloc.read_lines(os.path.join('int_zhTW', f))
    sb = open(os.path.join('INT', f), 'rb').read()
    tb = open(os.path.join('int_zhTW', f), 'rb').read()
    good = (len(sl) == len(tl) and st == tt and sb.count(b'\r\n') == tb.count(b'\r\n')
            and sb.startswith(b'\xef\xbb\xbf') == tb.startswith(b'\xef\xbb\xbf'))
    ok = ok and good
    print('%-32s %5d/%5d crlf %5d/%5d %s' % (f, len(sl), len(tl),
          sb.count(b'\r\n'), tb.count(b'\r\n'), 'OK' if good else 'FAIL'))
print('ALL OK' if ok else 'FAIL')
