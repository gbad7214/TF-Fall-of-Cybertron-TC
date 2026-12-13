import codecs
import glob
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAIRS = [
    ("賽博坦隕落", "賽博坦殞落"),
    ("調整亮度，直到左側徽章幾乎看不見。", "調整亮度，直到左側徽章隱約可見。"),
]

files = [
    os.path.join(ROOT, "loc", "glossary.tsv"),
    os.path.join(ROOT, "loc", "glossary.md"),
    os.path.join(ROOT, "loc", "glossary_final.md"),
    os.path.join(ROOT, "loc", "glossary_seed.tsv"),
    os.path.join(ROOT, "loc", "tm.jsonl"),
]
files += sorted(glob.glob(os.path.join(ROOT, "loc", "batches", "*.jsonl")))

total = {a: 0 for a, _ in PAIRS}
for path in files:
    if not os.path.exists(path):
        continue
    raw = open(path, "rb").read()
    bom = raw.startswith(codecs.BOM_UTF8)
    text = raw.decode("utf-8-sig")
    changed = 0
    for old, new in PAIRS:
        n = text.count(old)
        if n:
            text = text.replace(old, new)
            total[old] += n
            changed += n
    if changed:
        data = text.encode("utf-8")
        if bom:
            data = codecs.BOM_UTF8 + data
        if not raw.endswith(b"\n") and not data.endswith(b"\n"):
            pass
        open(path, "wb").write(data)
        print("%-46s %d" % (os.path.basename(path), changed))

print("---- totals ----")
for old, new in PAIRS:
    print("%s -> %s : %d" % (old, new, total[old]))
