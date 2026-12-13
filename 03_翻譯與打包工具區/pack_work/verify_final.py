# -*- coding: utf-8 -*-
"""End-to-end verification of the final Coalesced_zhTW.int package."""
import os
import json
import struct

W = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PW = os.path.dirname(os.path.abspath(__file__))
INT_ZH = os.path.join(W, '02_最終定稿文本_INT', '%ROOTDIR%TransGame', 'Localization', 'INT')
KEY = b"as;dwepo2345098]qw]{}p2039458pseasdfzcvvp;aseiurwefsdcfszdcvn"
KL = len(KEY)
PREFIX = r'%ROOTDIR%TransGame\Localization\INT'

ZH12 = ['UIText.int', 'UIText_PC.int', 'Launch.int', 'TransGame.int', 'TransGame_PC.int',
        'TransContent.int', 'DLCMaps__TransGame.int', 'Engine.int', 'Subtitles.int',
        'Switchboard.int', 'GFxUI.int', 'OnlineSubsystemDemonware.int']


def parse_names(p):
    d = open(p, 'rb').read()
    pos = 0
    total = struct.unpack('<I', d[pos:pos + 4])[0]
    pos += 4
    kp = 0
    ents = []
    while pos < len(d):
        nl = struct.unpack('<i', d[pos:pos + 4])[0]
        pos += 4
        n = abs(nl)
        nb = bytearray(d[pos:pos + n])
        pos += n
        for i in range(n - 1):
            nb[i] ^= KEY[kp % KL]
            kp += 1
        name = nb[:-1].decode('latin-1')
        cl = struct.unpack('<i', d[pos:pos + 4])[0]
        pos += 4
        uni = cl < 0
        c = abs(cl)
        pos += c * 2 if uni else c
        kp += max(c - 1, 0)
        ents.append((name, uni, c))
    assert pos == len(d), 'length mismatch'
    return total, ents, len(d)


def norm(b):
    return b.replace(b'\r\n', b'\n').replace(b'\r', b'\n').replace(b'\n', b'\r\n')


def main():
    fails = []

    # --- 1. structure ---
    ot, oents, osize = parse_names(os.path.join(PW, 'Coalesced.int'))
    nt, nents, nsize = parse_names(os.path.join(PW, 'Coalesced_zhTW.int'))
    print(f'[1] header {nt} (entries {len(nents)}), size {nsize} (orig {osize})')
    if ot != nt:
        fails.append('header changed')
    if [e[0] for e in oents] != [e[0] for e in nents]:
        fails.append('entry name/order changed')
    if len(nents) != 30:
        fails.append('entry count != 30')

    # --- 2. 12 translated entries round-trip byte-identical to int_zhTW ---
    for f in ZH12:
    a = open(os.path.join(INT_ZH, f), 'rb').read()
        b = open(os.path.join(PW, 'verify', PREFIX, f), 'rb').read()
        if a != b:
            fails.append(f'int_zhTW mismatch {f}')
    print('[2] 12 translated entries unpack byte-identical to int_zhTW:',
    all(open(os.path.join(INT_ZH, f), 'rb').read()
              == open(os.path.join(PW, 'verify', PREFIX, f), 'rb').read() for f in ZH12))

    # --- 3. untouched entries byte-identical (after LF->CRLF normalisation) ---
    man = json.load(open(os.path.join(PW, 'unpacked', '_manifest.json'), encoding='utf-8'))
    untouched = 0
    for e in man:
        short = e['rel'].rsplit('\\', 1)[-1]
        if e['rel'].startswith(PREFIX) and short in ZH12:
            continue
        a = open(os.path.join(PW, 'unpacked', e['rel']), 'rb').read()
        b = open(os.path.join(PW, 'verify', e['rel']), 'rb').read()
        if norm(a) != b:
            fails.append('untouched content changed: ' + e['rel'])
        untouched += 1
    print(f'[3] untouched entries byte-identical: {untouched}/{len(man) - 12}')

    # --- 4. text content equality for every entry ---
    bad = 0
    for e in man:
        a = open(os.path.join(PW, 'unpacked', e['rel']), encoding='utf-8-sig',
                 errors='surrogatepass', newline='').read().replace('\r\n', '\n')
        b = open(os.path.join(PW, 'verify', e['rel']), encoding='utf-8-sig',
                 errors='surrogatepass', newline='').read().replace('\r\n', '\n')
        if a != b:
            bad += 1
            fails.append('text mismatch ' + e['rel'])
    print(f'[4] full text round-trip mismatches: {bad}/30')

    # --- 5. anomalous characters in the shipped Chinese files ---
    fffd = sur = 0
    for f in ZH12 + ['Descriptions.int']:
        t = open(os.path.join(PW, 'verify', PREFIX, f), encoding='utf-8-sig',
                 errors='surrogatepass', newline='').read()
        fffd += t.count('\ufffd')
        sur += sum(1 for c in t if 0xD800 <= ord(c) <= 0xDFFF)
    print(f'[5] U+FFFD {fffd}, lone surrogates {sur}')
    if fffd or sur:
        fails.append('anomalous chars')

    # --- 6. charset file covers every character actually shipped ---
    raw = open(os.path.join(PW, 'udk_charset_utf16.txt'), 'rb').read()
    assert raw[:2] == b'\xff\xfe', 'missing UTF-16 LE BOM'
    listed = set(raw[2:].decode('utf-16-le').replace('\r\n', ''))
    used = set()
    for f in ZH12 + ['Descriptions.int']:
        t = open(os.path.join(PW, 'verify', PREFIX, f), encoding='utf-8-sig',
                 errors='surrogatepass', newline='').read()
        used |= {c for c in t if c not in '\r\n\t'}
    print(f'[6] charset {len(listed)} glyphs, unused entries {len(listed - used)}, '
          f'missing {len(used - listed)}')
    if listed - used:
        fails.append('charset has chars not in files')
    if used - listed:
        fails.append('charset missing chars')

    # --- 7. encoding flags ---
    uni = [n.rsplit('\\', 1)[-1] for n, u, c in nents if u]
    print(f'[7] Unicode entries {len(uni)}: ' + ', '.join(uni))
    switched = [o[0].rsplit('\\', 1)[-1] for o, n in zip(oents, nents) if o[1] != n[1]]
    print(f'    ANSI->Unicode switched {len(switched)}: ' + ', '.join(switched))

    print('\nRESULT:', 'ALL OK' if not fails else 'FAILURES: ' + '; '.join(fails))


if __name__ == '__main__':
    main()
