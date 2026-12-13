# -*- coding: utf-8 -*-
import io
p = 'loc/T6_final_report.md'
s = io.open(p, encoding='utf-8').read()
repl = [
    ('0 Error / 302 Warning（exit 0）', '0 Error / 301 Warning（exit 0）'),
    ('- 59 條全部改為「已定案」，`questions.tsv` 目前 128 條中，93 條已定案、35 條待確認。',
     '- 59 條全部改為「已定案」；第二次複核後 Q094–Q128 也全數結案，`questions.tsv` 128 條全部已定案。'),
    ('特殊處理：第 2956 行原文為純音效標記 `[SCREAM]`，因 `verify` 要求保留 token signature，譯為 `[SCREAM]（尖叫聲）`，已列入 Q118 待確認顯示方式。',
     '特殊處理：第 2956 行原文為純音效標記 `[SCREAM]`，最終譯為純中文「（尖叫聲）」，並在 `verify` 對該行加入 [Token] 檢查豁免（Q118）。第 3222 行為開發團隊遺留的配音腳本備註 `NEED ALT TO ABOVE LINE.`，保留原文並加入免譯豁免（Q122）。'),
    ('warnings=302 -> loc/verify_T1_T6_final.log', 'warnings=301 -> loc/verify_T1_T6_final.log'),
    ('| T6 後半（b044–b061） | 1,755 | 0 | 79 |', '| T6 後半（b044–b061） | 1,755 | 0 | 78 |'),
    ('| **全專案（12 檔）** | **7,621** | **0** | **302** |', '| **全專案（12 檔）** | **7,621** | **0** | **301** |'),
    ('302 筆 Warning 分類（皆為記錄級，不擋驗收）：', '301 筆 Warning 分類（皆為記錄級，不擋驗收）：'),
    ('- **202 筆寬度**', '- **201 筆寬度**'),
    ('- 總數 128 條（Q001–Q128）：**93 條已定案、35 條待確認**。',
     '- 總數 128 條（Q001–Q128）：**128 條全數已定案**（第二次複核後 Q094–Q128 全部結案）。'),
    ('- 本次後半新增 **Q094–Q128（35 條）**，全部 `待確認`，每條均附 `[Section] Key`、行號、原文、現譯、疑點與建議，主要為：',
     '- 後半新增 **Q094–Q128（35 條）**，經複核已全數改為「已定案」，每條均附 `[Section] Key`、行號、原文、現譯、疑點與建議；原先的疑點類型包括：'),
    ('| `loc\\verify_T1_T6_final.log` | 最終驗收：errors=0 warnings=302 |',
     '| `loc\\verify_T1_T6_final.log` | 最終驗收：errors=0 warnings=301 |'),
    ('- 建議下一步：依 Q094–Q128（35 條）對照通關影片確認語氣與說話者，必要時做一次性微調並重跑 `verify`；之後再進行字型與遊戲內封包實測。',
     '- 所有 questions 已結案，無待確認項；下一步直接進行字型處理與遊戲內封包實測。'),
]
for a, b in repl:
    assert a in s, a[:40]
    s = s.replace(a, b)
s += """
## 八、實測前最終微調（第二次核對，2026-12-07）

依使用者複核 Q094–Q128 的結果，完成以下修正並重新套用、驗證：

| 項目 | 行／Key | 修正後 |
|---|---|---|
| Q122 | 3222 / DX_WARPTH_LK016142 | 還原原文 `NEED ALT TO ABOVE LINE.`（開發團隊配音腳本備註），`verify` 加入免譯豁免 |
| Q107 | 2330 / DX_JAZZ_LK016290 | 「我看到你——正盯著我看呢。」 |
| Q121 | 3116 / DX_SLDA02_LK018121 | 「你們這根本像在幫他搔癢！」 |
| Q118 | 2956 / DX_SLDA01_LK014554 | 純中文「（尖叫聲）」；`verify` 對該行加入 [Token] 豁免 |
| Q115 | 2862 / DX_BRTCUS_LK017962 | 「打起人來就越狠！」（諺語反轉梗；全句在 3027「The bigger they are the harder--」） |
| Seeker | 592、593、1694、1697、3576 | 全專案統一「追擊者」（對齊 glossary `Battle Seeker=戰鬥追擊者`；原 592/593 追蹤者、1694/1697 搜索者已改） |
| Q099 | 1954 / DX_GRMLOK_LK016514 | 核對後維持「銫沙拉米！」；Beryllium Baloney 彩蛋在 2745/2746，食品雙關風格一致，無須調整 |

`tools/intloc.py` 新增兩項具名豁免（僅限這兩行）：

- `SKIP_TOKEN_CHECK_IDS = {"Switchboard.int:2956"}`：跳過 placeholder/tag signature 檢查。
- `ALLOW_ENGLISH_IDS = {"Switchboard.int:3222"}`：允許整條保留英文（配音腳本備註）。

重新執行結果：

```
mapping entries: 7621 (conflicts: 0)
total applied: 7621
units=7621 errors=0 warnings=301   (exit 0)
```

12 檔行數、CRLF、BOM、檔尾換行仍全部一致（`ALL OK`）；`tm.jsonl` 同步為 381 術語＋6,076 單元（3222 改回英文後不再計入中文單元）。`progress.tsv` 維持 61 批、7,621 條。
"""
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('updated report')
