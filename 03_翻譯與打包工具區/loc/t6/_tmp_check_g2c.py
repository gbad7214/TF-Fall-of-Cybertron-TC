import json
import re

half = re.compile(r"[a-zA-Z0-9,;:!?()\[\]{}<>\"']")
for b in ("b047", "b048", "b049"):
    for line in open("loc/t6/%s_zh.jsonl" % b, encoding="utf-8"):
        r = json.loads(line)
        z = r["zh"]
        hits = half.findall(z)
        if hits:
            print(b, r["id"], "".join(hits), "|", z)
print("ascii scan complete")
