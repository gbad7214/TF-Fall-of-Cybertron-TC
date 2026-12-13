# -*- coding: utf-8 -*-
import io, collections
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
print(dict(c), 'sum', sum(c.values()))
