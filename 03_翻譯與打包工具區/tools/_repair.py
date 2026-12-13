import io
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "intloc.py")
lines = open(P, encoding="utf-8").read().split("\n")

REPL = {
    434: '            if parts[0] == "類別":',
    480: '    header = "類別\\t原文\\t出現次數\\t出現檔案\\t上下文範例\\t參考譯名\\t譯名來源\\t定稿譯名\\t備註"',
    501: '        f.write("# 專有名詞對照表（階段一產出）\\n\\n")',
    502: '        f.write("> 「定稿譯名」欄位由你填寫；空白表示沿用參考譯名。標「待確認」者請優先確認。\\n\\n")',
    504: '            f.write("## %s（%d）\\n\\n" % (cat, len(items)))',
    505: '            f.write("| 原文 | 參考譯名 | 次數 | 來源 |\\n|---|---|---:|---|\\n")',
    509: '                    % (r["en"], r["zh"] or "待確認", r["count"], r["origin"] or "-")',
    592: '                if final in ("保留", "保留原文", "keep") or (',
    593: '                    not final and ref in ("保留", "保留原文")',
    772: '    """One-string in-game test: MainMenu PressStart -> 按下{ButtonStart}開始."""',
    786: '    zh = "按下{ButtonStart}開始"',
    825: '    p.add_argument("--seed", help="TSV: 類別\\\\t原文\\\\t參考譯名\\\\t譯名來源")',
    828: '        default="角色,陣營,武器,裝備,零件,技能,地點,章節,模式,UI術語,品牌,其他",',
}

README = [
    '            "單條字串編碼／字型測試\\n"',
    '            "====================\\n\\n"',
    '            "內容：只翻譯 UIText.int -> [MainMenu] PressStart（標題畫面「Press {ButtonStart}」）\\n"',
    '            "譯文：按下{ButtonStart}開始\\n\\n"',
    '            "測試步驟：\\n"',
    '            "1. 先備份遊戲原檔 ...\\\\CookedPC\\\\...\\\\Localization\\\\INT\\\\UIText.int\\n"',
    '            "2. 複製 utf8\\\\UIText.int 覆蓋，啟動遊戲，看標題畫面的開始提示。\\n"',
    '            "   - 顯示「按下 (A) 開始」= UTF-8 可用\\n"',
    '            "   - 出現亂碼 / 空白 / 方框 = 換 utf16le\\\\UIText.int 再測\\n"',
    '            "3. 回報結果：utf8 正常 / 需 utf16le / 都亂碼（我再出 BOM 或 big5 變體）\\n"',
]

for i, new in REPL.items():
    old = lines[i]
    print(i + 1, "|", old.strip()[:50], "->", new.strip()[:50])
    lines[i] = new

print(800, "README block", lines[799][:40], lines[808][:40])
lines[799:809] = README

open(P, "w", encoding="utf-8", newline="\n").write("\n".join(lines))
print("repaired lines:", len(REPL) + len(README))
