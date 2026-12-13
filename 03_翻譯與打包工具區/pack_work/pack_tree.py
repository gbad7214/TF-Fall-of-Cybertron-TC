import os
import json
import struct

KEY = b"as;dwepo2345098]qw]{}p2039458pseasdfzcvvp;aseiurwefsdcfszdcvn"
KLEN = len(KEY)

# .int 檔統一成 CRLF（修掉混雜的 \r\r\n / 單獨 \n）。不想動換行就改成 False
NORMALIZE_INT_NEWLINES = True


def normalize_newlines(text):
    text = text.replace('\r\r\n', '\r\n')
    text = text.replace('\r\n', '\n').replace('\r', '\n')
    return text.replace('\n', '\r\n')


def pack_tree(in_dir='Coalesced', out_file='Coalesced_new.int'):
    with open(os.path.join(in_dir, '_manifest.json'), encoding='utf-8') as mf:
        manifest = json.load(mf)

    buf = bytearray()
    # 標頭數字 = 檔案數 x 2（檔名、內容各算一個字串；真實 Coalesced.int 實測 30 個檔案 -> 60）
    buf += struct.pack('<I', len(manifest) * 2)
    key_pos = 0
    n_unicode_forced = 0

    for e in manifest:
        # 檔名（和解包時同一條 key 串流）
        nb = e['raw_name'].encode('latin-1')
        buf += struct.pack('<i', len(nb) + 1)
        for b in nb:
            buf.append(b ^ KEY[key_pos % KLEN])
            key_pos += 1
        buf.append(0)

        # 內容
        path = os.path.join(in_dir, e['rel'])
        with open(path, 'r', encoding='utf-8-sig', errors='surrogatepass', newline='') as f:
            text = f.read()   # utf-8-sig：有 BOM 會自動剝掉

        if NORMALIZE_INT_NEWLINES and e['rel'].lower().endswith('.int'):
            text = normalize_newlines(text)

        # 只有「真正的寬字元」才強制轉 Unicode；surrogateescape 產生的孤立代理字元
        # （\udcXX，代表原始 ANSI 檔的 0x80–0xFF 位元組，例如 PlayStation® 的 0xAE）
        # 不算寬字元，否則未翻譯的 ANSI 檔會被誤轉成 UTF-16 而破壞原內容。
        has_wide = any(
            ord(c) > 127 and not (0xD800 <= ord(c) <= 0xDFFF)
            for c in text
        )
        use_unicode = e['unicode'] or has_wide
        if use_unicode and not e['unicode']:
            n_unicode_forced += 1

        if text == '' and e['content_len'] == 0:
            buf += struct.pack('<i', 0)
        elif use_unicode:
            u = text.encode('utf-16-le', errors='surrogatepass')
            units = [u[i] | (u[i + 1] << 8) for i in range(0, len(u), 2)]
            buf += struct.pack('<i', -(len(units) + 1))
            for unit in units:
                buf.append((unit & 0xFF) ^ KEY[key_pos % KLEN])
                buf.append(unit >> 8)          # 高位元組不加密（和解包一致）
                key_pos += 1
            buf += b'\x00\x00'
        else:
            raw = text.encode('utf-8', errors='surrogateescape')
            buf += struct.pack('<i', len(raw) + 1)
            for b in raw:
                buf.append(b ^ KEY[key_pos % KLEN])
                key_pos += 1
            buf.append(0)

    with open(out_file, 'wb') as f:
        f.write(buf)
    print(f"[OK] 打包 {len(manifest)} 個檔案 -> {out_file}（{len(buf)} bytes）")
    if n_unicode_forced:
        print(f"[*] 其中 {n_unicode_forced} 個原本是 ANSI、因含中文改存成 Unicode")


if __name__ == '__main__':
    pack_tree()

