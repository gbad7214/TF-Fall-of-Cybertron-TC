import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))

rep33 = {
    "Switchboard.int:741": "節點已佔領！",
    "Switchboard.int:743": "力量密鑰被奪走了！",
    "Switchboard.int:745": "力量密鑰已送回基地！",
    "Switchboard.int:751": "我們拿到炸彈了！",
    "Switchboard.int:755": "炸彈已放置！",
    "Switchboard.int:758": "軌道信標上線",
    "Switchboard.int:759": "敵方軌道信標上線",
    "Switchboard.int:762": "倒數滅絕",
    "Switchboard.int:777": "剩下 2 分鐘！",
    "Switchboard.int:778": "剩下 1 分鐘！",
    "Switchboard.int:779": "剩 30 秒！",
    "Switchboard.int:785": "消滅敵軍",
    "Switchboard.int:786": "你已失去領先！",
    "Switchboard.int:787": "你已取得領先！",
    "Switchboard.int:788": "還剩 3 次擊殺！",
    "Switchboard.int:789": "還剩 2 次擊殺！",
    "Switchboard.int:790": "還剩 1 次擊殺！",
    "Switchboard.int:793": "消滅敵方隊伍",
    "Switchboard.int:795": "還剩 5 次擊殺！",
    "Switchboard.int:798": "奪取並守住節點！",
    "Switchboard.int:799": "節點已佔領",
    "Switchboard.int:802": "在敵方基地放置炸彈！",
    "Switchboard.int:805": "據點已奪取",
}
rep34 = {
    "Switchboard.int:807": "打蒼蠅！",
    "Switchboard.int:817": "9 連殺",
    "Switchboard.int:818": "12 連殺",
    "Switchboard.int:819": "15 連殺",
    "Switchboard.int:820": "20 連殺",
    "Switchboard.int:821": "我們輸了這場比賽！",
    "Switchboard.int:823": "我們佔領了 B",
    "Switchboard.int:824": "我們佔領了 C",
    "Switchboard.int:825": "我們佔領了 D",
    "Switchboard.int:826": "我們佔領了 E",
    "Switchboard.int:827": "A 據點快失守了",
    "Switchboard.int:828": "B 據點快失守了",
    "Switchboard.int:829": "C 據點快失守了",
    "Switchboard.int:830": "D 據點快失守了",
    "Switchboard.int:831": "E 據點快失守了",
    "Switchboard.int:832": "我們失去了 A 據點",
    "Switchboard.int:833": "我們失去了 B 據點",
    "Switchboard.int:834": "我們失去了 C 據點",
    "Switchboard.int:835": "我們失去了 D 據點",
    "Switchboard.int:836": "我們失去了 E 據點",
    "Switchboard.int:837": "還剩 1 次擊殺！",
    "Switchboard.int:838": "還剩 3 次擊殺！",
    "Switchboard.int:839": "你已取得領先",
    "Switchboard.int:840": "你已失去領先！",
    "Switchboard.int:842": "奪取能量晶節點",
    "Switchboard.int:843": "我們佔領了 A",
    "Switchboard.int:844": "還剩 5 次擊殺！",
    "Switchboard.int:845": "還剩 10 次擊殺！",
    "Switchboard.int:848": "博派已勝利在望",
    "Switchboard.int:849": "狂派已勝利在望",
    "Switchboard.int:851": "我們正在佔領 A",
    "Switchboard.int:852": "我們正在佔領 B",
    "Switchboard.int:853": "我們正在佔領 C",
    "Switchboard.int:854": "我們正在佔領 D",
    "Switchboard.int:855": "我們正在佔領 E",
    "Switchboard.int:856": "已取得冷卻器",
    "Switchboard.int:858": "已取得核子震波加農砲",
    "Switchboard.int:859": "已裝備核子震波加農砲",
    "Switchboard.int:860": "已取得能量晶充能器",
    "Switchboard.int:861": "已取得電磁脈衝",
    "Switchboard.int:862": "我方能力已被干擾！",
    "Switchboard.int:863": "敵方能力已被干擾！",
    "Switchboard.int:864": "已取得軌道信標！",
    "Switchboard.int:865": "軌道信標上線",
    "Switchboard.int:867": "敵方信標上線！",
}
rep32 = {"Switchboard.int:690": "收到！"}


def apply(batch, rep):
    p = os.path.join(HERE, "%s_zh.jsonl" % batch)
    rows = [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()]
    n = 0
    for r in rows:
        if r["id"] in rep:
            r["zh"] = rep[r["id"]]
            n += 1
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(batch, n, "of", len(rep))


apply("b032", rep32)
apply("b033", rep33)
apply("b034", rep34)
