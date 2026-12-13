import json
import opencc

cc_s2t = opencc.OpenCC("s2t")
cc_t2s = opencc.OpenCC("t2s")

for b in ("b047", "b048", "b049"):
    for line in open("loc/t6/%s_zh.jsonl" % b, encoding="utf-8"):
        r = json.loads(line)
        z = r["zh"]
        back = cc_s2t.convert(z)
        if back != z:
            diff = [(a, c) for a, c in zip(z, back) if a != c]
            print("SIMP?", b, r["id"], diff, "|", z)
print("scan complete")
