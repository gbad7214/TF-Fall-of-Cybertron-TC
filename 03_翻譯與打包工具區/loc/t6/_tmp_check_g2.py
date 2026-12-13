import json, sys

SIMP = set(
    "会这个们说时间过还里后发现让给对于关系制动员军队战术装备弹药优势击毁伤态势复杂"
    "台湾体金钱铁钢锁战场线无声音电开关闭门问间谁知觉忧郁惊骇异样模拟虚拟装置备毁"
    "绝错误读写绘画图图纸张长宽高远近距离边缘处所结构建设施维护卫区域领域范围围栏杆"
    "仅从众优传伤价众优伟传伤伪伞伟传"
)

def check(b):
    bad = 0
    for n, line in enumerate(open("loc/t6/%s_zh.jsonl" % b, encoding="utf-8"), 1):
        r = json.loads(line)
        z = r["zh"]
        hits = [c for c in z if c in SIMP]
        if hits:
            bad += 1
            print(b, r["id"], "SIMPLIFIED?", "".join(hits), "|", z)
        if '"' in z:
            bad += 1
            print(b, r["id"], "ASCII-DQUOTE |", z)
        if "'" in z:
            bad += 1
            print(b, r["id"], "ASCII-SQUOTE |", z)
        if z != z.strip():
            bad += 1
            print(b, r["id"], "WHITESPACE |", repr(z))
        if "\n" in z:
            bad += 1
            print(b, r["id"], "NEWLINE")
        for w in ["哥們", "玩意兒", "這會兒", "那會兒", "一點兒", "大夥兒", "自個兒", "事兒",
                  "咱", "俺", "咋", "啥", "甭", "靠譜", "牛逼", "忽悠", "折騰", "得瑟"]:
            if w in z:
                bad += 1
                print(b, r["id"], "BANNED", w, "|", z)
    print(b, "issues:", bad)

for b in ("b047", "b048", "b049"):
    check(b)
