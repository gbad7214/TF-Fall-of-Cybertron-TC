# -*- coding: utf-8 -*-
"""Scan packed .int files: unique charset extraction + simplified-Chinese audit.

Reads the files that ship Traditional Chinese text (the 12 finalized files,
plus Descriptions.int when it has been translated), extracts every distinct
character used, and audits it against OpenCC for Simplified forms.
"""
import os
import sys
import json
import unicodedata
from collections import OrderedDict

from opencc import OpenCC

_HERE = os.path.dirname(os.path.abspath(__file__))
_PROJ = os.path.dirname(os.path.dirname(_HERE))
BASE = os.path.join(_PROJ, '02_最終定稿文本_INT', '%ROOTDIR%TransGame', 'Localization', 'INT')
OUT_CHARSET = os.path.join(_HERE, 'udk_charset_utf16_singleline.txt')

# The 12 finalized Traditional Chinese files (T6 report) + Descriptions.int
ZH_FILES = [
    r'%ROOTDIR%TransGame\Localization\INT\UIText.int',
    r'%ROOTDIR%TransGame\Localization\INT\UIText_PC.int',
    r'%ROOTDIR%TransGame\Localization\INT\Launch.int',
    r'%ROOTDIR%TransGame\Localization\INT\TransGame.int',
    r'%ROOTDIR%TransGame\Localization\INT\TransGame_PC.int',
    r'%ROOTDIR%TransGame\Localization\INT\TransContent.int',
    r'%ROOTDIR%TransGame\Localization\INT\DLCMaps__TransGame.int',
    r'%ROOTDIR%TransGame\Localization\INT\Engine.int',
    r'%ROOTDIR%TransGame\Localization\INT\Subtitles.int',
    r'%ROOTDIR%TransGame\Localization\INT\Switchboard.int',
    r'%ROOTDIR%TransGame\Localization\INT\GFxUI.int',
    r'%ROOTDIR%TransGame\Localization\INT\OnlineSubsystemDemonware.int',
    r'%ROOTDIR%TransGame\Localization\INT\Descriptions.int',
]

# Characters whose simplified form is identical to a valid traditional
# character: a bare character check cannot decide, so they are reported
# for context review.
AMBIGUOUS = set('后里台么只面云干并采系松余制划')


def is_han(c):
    cp = ord(c)
    return (
        0x3400 <= cp <= 0x4DBF
        or 0x4E00 <= cp <= 0x9FFF
        or 0xF900 <= cp <= 0xFAFF
        or 0x20000 <= cp <= 0x2FA1F
    )


def is_fullwidth_punct(c):
    cp = ord(c)
    return (
        0x3000 <= cp <= 0x303F      # CJK symbols & punctuation
        or 0xFE10 <= cp <= 0xFE1F   # vertical forms
        or 0xFE30 <= cp <= 0xFE4F   # CJK compatibility forms
        or 0xFF00 <= cp <= 0xFFEF and not (0xFF01 <= cp <= 0xFF5E and False)
    )


def classify(c):
    cp = ord(c)
    if is_han(c):
        return 'han'
    if 0x20 <= cp <= 0x7E:
        return 'ascii'
    if is_fullwidth_punct(c):
        return 'fw_punct'
    return 'symbol'


def main():
    cc_s2t = OpenCC('s2t')
    cc_t2s = OpenCC('t2s')

    seen = OrderedDict()   # char -> {'count':n, 'files':{file:count}, 'lines':[(file,line)]}
    fffd = []
    surrogates = []
    per_file = []

    for rel in ZH_FILES:
        path = os.path.join(BASE, rel)
        if not os.path.exists(path):
            print('[!] MISSING', rel)
            continue
        text = open(path, encoding='utf-8-sig', errors='surrogatepass', newline='').read()
        lines = text.split('\n')
        per_file.append((rel, len(text), len(lines)))
        for ln, line in enumerate(lines, 1):
            for c in line:
                cp = ord(c)
                if c == '\ufffd':
                    fffd.append((rel, ln, line.strip()[:120]))
                    continue
                if 0xD800 <= cp <= 0xDFFF:
                    surrogates.append((rel, ln, hex(cp)))
                    continue
                if c in '\r\n':
                    continue
                rec = seen.setdefault(c, {'count': 0, 'files': OrderedDict(), 'lines': []})
                rec['count'] += 1
                rec['files'][rel.rsplit('\\', 1)[-1]] = rec['files'].get(rel.rsplit('\\', 1)[-1], 0) + 1
                if len(rec['lines']) < 40:
                    rec['lines'].append((rel.rsplit('\\', 1)[-1], ln))

    cats = {'han': [], 'fw_punct': [], 'symbol': [], 'ascii': []}
    for c in seen:
        cats[classify(c)].append(c)

    print('=== per-file ===')
    for rel, n, nl in per_file:
        print(f'{rel.rsplit(chr(92),1)[-1]:32s} chars={n:7d} lines={nl}')
    print(f'\nunique total: {len(seen)}')
    for k in ('han', 'fw_punct', 'symbol', 'ascii'):
        print(f'  {k:9s} {len(cats[k]):5d}')

    print('\n=== U+FFFD ===', len(fffd))
    for f, ln, s in fffd:
        print(' ', f, ln, s)
    print('=== lone surrogates ===', len(surrogates))
    for f, ln, h in surrogates:
        print(' ', f, ln, h)

    # --- simplified detection ---
    strict, ambiguous = [], []
    for c in cats['han']:
        s = cc_s2t.convert(c)
        if s != c:
            if c in AMBIGUOUS:
                ambiguous.append(c)
            else:
                strict.append(c)
    print('\n=== simplified (strict) ===', len(strict))
    for c in strict:
        rec = seen[c]
        print(f'  {c} U+{ord(c):04X} n={rec["count"]} files={list(rec["files"])} lines={rec["lines"][:6]}')
        print(f'      s2t -> {cc_s2t.convert(c)}  t2s -> {cc_t2s.convert(c)}')
    print('\n=== ambiguous ===', len(ambiguous))
    for c in ambiguous:
        rec = seen[c]
        print(f'  {c} U+{ord(c):04X} n={rec["count"]} s2t->{cc_s2t.convert(c)} lines={rec["lines"][:8]}')

    print('\n=== fullwidth punct set ===')
    print(''.join(sorted(cats['fw_punct'])))
    print('\n=== symbol set ===')
    print(' '.join(f'{c}(U+{ord(c):04X})' for c in sorted(cats['symbol'], key=ord)))
    print('\n=== ascii set ===')
    print(''.join(sorted(cats['ascii'])))

    json.dump({c: {'count': v['count'], 'files': dict(v['files'])} for c, v in seen.items()},
              open(r'D:\DeepSeekHarness\work\pack_work\_charset_stats.json', 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
