import os
import json
import struct

KEY = b"as;dwepo2345098]qw]{}p2039458pseasdfzcvvp;aseiurwefsdcfszdcvn"
KLEN = len(KEY)


def unpack_tree(input_file='Coalesced.int', out_dir='Coalesced'):
    if not os.path.exists(input_file):
        print(f"[!] 找不到檔案: {input_file}")
        return

    with open(input_file, 'rb') as f:
        data = f.read()

    pos = 0
    total_entries = struct.unpack('<I', data[pos:pos+4])[0]
    pos += 4
    print(f"[*] 標頭指示條目數: {total_entries}")

    key_pos = 0
    manifest = []

    while pos < len(data):
        # 檔名
        name_len = struct.unpack('<i', data[pos:pos+4])[0]
        pos += 4
        char_count = abs(name_len)
        name_bytes = bytearray(data[pos:pos+char_count])
        pos += char_count
        for i in range(char_count - 1):
            name_bytes[i] ^= KEY[key_pos % KLEN]
            key_pos += 1
        raw_name = name_bytes[:-1].decode('latin-1')

        clean_rel = raw_name.replace('..\\', '').replace('../', '').lstrip('\\/')
        save_path = os.path.join(out_dir, clean_rel)
        os.makedirs(os.path.dirname(save_path), exist_ok=True)

        # 內容
        content_len = struct.unpack('<i', data[pos:pos+4])[0]
        pos += 4
        is_unicode = content_len < 0
        c_count = abs(content_len)

        if is_unicode:
            byte_len = c_count * 2
            raw_content = bytearray(data[pos:pos+byte_len])
            pos += byte_len
            units = []
            for i in range(c_count - 1):
                low = raw_content[2 * i] ^ KEY[key_pos % KLEN]
                high = raw_content[2 * i + 1]
                key_pos += 1
                units.append(low | (high << 8))
            text = b''.join(u.to_bytes(2, 'little') for u in units).decode('utf-16-le', errors='surrogatepass')
        else:
            raw_content = bytearray(data[pos:pos+c_count])
            pos += c_count
            for i in range(c_count - 1):
                raw_content[i] ^= KEY[key_pos % KLEN]
                key_pos += 1
            text = bytes(raw_content[:-1]).decode('utf-8', errors='surrogateescape')

        # newline='' 不要讓 Windows 把 \n 再轉成 \r\n（否則 \r\n 會變 \r\r\n）
        with open(save_path, 'w', encoding='utf-8', errors='surrogatepass', newline='') as out_f:
            out_f.write(text)

        manifest.append({
            'raw_name': raw_name,
            'rel': clean_rel,
            'unicode': is_unicode,
            'content_len': content_len,
        })
        print(f"[{len(manifest):02d}] {'U' if is_unicode else 'A'} {clean_rel}")

    with open(os.path.join(out_dir, '_manifest.json'), 'w', encoding='utf-8') as mf:
        json.dump(manifest, mf, ensure_ascii=False, indent=1)

    print(f"\n[OK] 導出 {len(manifest)} 個檔案至 [{out_dir}]（含 _manifest.json，打包時需要）")


if __name__ == '__main__':
    unpack_tree()

