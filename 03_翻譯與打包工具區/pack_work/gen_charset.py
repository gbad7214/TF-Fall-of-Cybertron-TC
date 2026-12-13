# -*- coding: utf-8 -*-
r"""Build the final UDK charset list (UTF-16 LE + BOM, single line) from the finalized zh-TW files.

路徑以本檔所在位置推算，搬移資料夾後仍可直接執行：
    <專案>\02_最終定稿文本_INT\%ROOTDIR%TransGame\Localization\INT\*.int
輸出：
    <pack_work>\udk_charset_utf16_singleline.txt
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(os.path.dirname(HERE))
BASE = os.path.join(PROJ, '02_最終定稿文本_INT', '%ROOTDIR%TransGame', 'Localization', 'INT')
OUT = os.path.join(HERE, 'udk_charset_utf16_singleline.txt')

ZH_FILES = [
    'UIText.int', 'UIText_PC.int', 'Launch.int', 'TransGame.int', 'TransGame_PC.int',
    'TransContent.int', 'DLCMaps__TransGame.int', 'Engine.int', 'Subtitles.int',
    'Switchboard.int', 'GFxUI.int', 'OnlineSubsystemDemonware.int', 'Descriptions.int',
]


def is_han(c):
    cp = ord(c)
    return (0x3400 <= cp <= 0x4DBF or 0x4E00 <= cp <= 0x9FFF or 0xF900 <= cp <= 0xFAFF
            or 0x20000 <= cp <= 0x2FA1F)


def cat(c):
    cp = ord(c)
    if is_han(c):
        return 'han'
    if 0x20 <= cp <= 0x7E:
        return 'ascii'
    if 0x3000 <= cp <= 0x303F or 0xFE10 <= cp <= 0xFE1F or 0xFE30 <= cp <= 0xFE4F:
        return 'fw_punct'
    if 0xFF00 <= cp <= 0xFFEF:
        return 'fw_punct'
    return 'symbol'


def main():
    chars = set()
    bad = []
    missing = []
    for name in ZH_FILES:
        p = os.path.join(BASE, name)
        if not os.path.exists(p):
            missing.append(name)
            continue
        with open(p, encoding='utf-8-sig', errors='surrogatepass', newline='') as fh:
            text = fh.read()
        for ln, line in enumerate(text.replace('\r\n', '\n').split('\n'), 1):
            for c in line:
                if c in '\r\n\t':
                    continue
                cp = ord(c)
                if c == '\ufffd' or 0xD800 <= cp <= 0xDFFF:
                    bad.append((name, ln, hex(cp)))
                    continue
                chars.add(c)

    if missing:
        print('[!] missing files:', missing)
    if bad:
        print('[!] anomalous chars found:', bad)

    # 補齊整個可列印 ASCII（0x20–0x7E）：玩家自訂名稱可能用到 ! & + : @ ^ | ~ 等未出現字元
    for cp in range(0x20, 0x7F):
        chars.add(chr(cp))

    ordered = sorted(chars, key=ord)
    buckets = {}
    for c in ordered:
        buckets.setdefault(cat(c), []).append(c)

    data = ''.join(ordered)
    with open(OUT, 'wb') as f:
        f.write(b'\xff\xfe')
        f.write(data.encode('utf-16-le', errors='surrogatepass'))

    raw = open(OUT, 'rb').read()
    assert raw[:2] == b'\xff\xfe'
    back = raw[2:].decode('utf-16-le')
    assert list(back) == ordered, 'roundtrip mismatch'

    print(f'[OK] {OUT}')
    print(f'  total unique glyphs : {len(ordered)}')
    for k in ('han', 'fw_punct', 'symbol', 'ascii'):
        print(f'    {k:9s}: {len(buckets.get(k, []))}')
    print(f'  bytes: {len(raw)}  encoding: UTF-16 LE with BOM  line ending: none (single line)')
    print(f'  anomalous chars: {len(bad)}')
    print('  fullwidth punct :', ''.join(buckets.get('fw_punct', [])))
    print('  symbols         :', ' '.join(f'{c}(U+{ord(c):04X})' for c in buckets.get('symbol', [])))


if __name__ == '__main__':
    main()
