# 《變形金剛：賽博坦殞落》PC 版中文化 — T3 完成報告

- 報告日期：2026-11-29
- 工作區：`D:\DeepSeekHarness\work`
- 本階段：T3（`TransGame.int` + `TransGame_PC.int`）
- 結果：**2,705 / 2,705 條完成，verify 0 Error**

## 一、現況確認（T1 + T2）

| Tier | 檔案 | 條目 | Error | 狀態 |
|---|---|---:|---:|---|
| T1 | UIText.int / UIText_PC.int / Launch.int | 1,007 | 0 | 已完成 |
| T2 | TransContent.int / DLCMaps__TransGame.int / OnlineSubsystemDemonware.int | 82 | 0 | 已完成 |
| **合計** | | **1,089** | **0** | 與先前紀錄一致 |

驗證指令：

```
python tools\intloc.py verify --only "UIText.int,UIText_PC.int,Launch.int,TransContent.int,DLCMaps__TransGame.int,OnlineSubsystemDemonware.int" --log verify_T1T2.log
```

## 二、T3 執行結果

| 批次 | 檔案 | 條目 | 累計 | Error | Warning |
|---|---|---:|---:|---:|---:|
| b008 | TransGame.int | 170 | 1,259 | 0 | 1 |
| b009 | TransGame.int | 170 | 1,429 | 0 | 0 |
| b010 | TransGame.int | 170 | 1,599 | 0 | 4 |
| b011 | TransGame.int | 170 | 1,769 | 0 | 4 |
| b012 | TransGame.int | 170 | 1,939 | 0 | 0 |
| b013 | TransGame.int | 170 | 2,109 | 0 | 43 |
| b014 | TransGame.int | 170 | 2,279 | 0 | 5 |
| b015 | TransGame.int | 170 | 2,449 | 0 | 2 |
| b016 | TransGame.int | 170 | 2,619 | 0 | 0 |
| b017 | TransGame.int | 170 | 2,789 | 0 | 9 |
| b018 | TransGame.int | 170 | 2,959 | 0 | 7 |
| b019 | TransGame.int | 170 | 3,129 | 0 | 6 |
| b020 | TransGame.int | 170 | 3,299 | 0 | 7 |
| b021 | TransGame.int | 170 | 3,469 | 0 | 5 |
| b022 | TransGame.int | 170 | 3,639 | 0 | 7 |
| b023 | TransGame.int / TransGame_PC.int | 155 | **3,794** | 0 | 3 |

- 每批流程：`t3_prep.py`（比對翻譯記憶、抽出待譯）→ 翻譯 → `t3_commit.py`（佔位符／標籤／`q 檢查）→ `intloc.py apply`（全批次套用）→ `intloc.py verify --only ...`。
- 去重：2,705 條單元 = **1,842 條唯一原文**；重複字串由 `loc/t3/master.jsonl` 自動帶入，確保同一原文同一譯文。
- 最終驗證：

```
python tools\intloc.py verify --only "TransGame.int,TransGame_PC.int" --log verify_T3.log
→ units=7621 errors=0 warnings=106 → exit 0
```

- 106 筆 Warning 均為記錄級：103 筆視覺寬度／英文品牌（EMP、X18、A-4、M1、Mark-0、Alpha/Beta 等）／格式碼，3 筆為 T1 短標籤（Select、Alert）與 Shockwave 的短字 TM 變體。**0 Error，無阻擋項。**

## 三、產出與資產

| 路徑 | 說明 |
|---|---|
| `int_zhTW\TransGame.int`、`TransGame_PC.int` | 已套用 T3 譯文（UTF-8 無 BOM、CRLF 不變） |
| `loc\batches\b008.jsonl` ～ `b023.jsonl` | 16 個批次套用檔 |
| `loc\t3\master.jsonl` | 1,842 條唯一原文→譯文對照（T3 翻譯記憶） |
| `loc\t3\overrides.json` | 同原文不同情境例外（Shockwave 角色） |
| `loc\t3\b0xx_input/todo/zh` | 每批輸入、待譯、譯文紀錄 |
| `loc\tm.jsonl` | 已同步 358 條術語 + 2,649 條單元翻譯記憶 |
| `loc\progress.tsv` | 已追加 b008～b023，累計 3,794 條 |
| `loc\questions.tsv` | 已追加 12 條 T3 決策（Q014～Q025，Q023 待確認） |
| `loc\verify_T3.log`、`verify_T1T2.log` | 分檔驗證紀錄 |

## 四、本次工具修正（不改變翻譯規則）

1. 保留詞比對：先去除 `<font>` 等標籤，並將原檔既有 U+FFFD 正規化為空白（PlayStation Network）。
2. 純模板字串免譯：`\`k [Car] \`o` 等僅含色碼與 `[Token]` 的擊殺訊息維持原樣。
3. 鍵帽名免譯：CTRL、SHIFT、SPACE、ESC 等。
4. 百分比格式碼 regex 收斂，修正「50% while」被誤判為 `% w` 的問題。
5. Shockwave 判定：角色＝震盪波；技能／`shockwave ability`／`shockwave round` 等＝震波，新增章節與語境豁免。
6. `verify` 新增 `--only`／`--log`，可逐 Tier 驗收；警告輸出會先剝除 UI 標記，避免 `<<UseInteract>>` 誤報。

## 五、待確認事項

- **Q023**：`TransGame.int:3093` 的 XP 事件「Domination」目前譯為「完全壓制」。對照表將遊戲模式 Domination 定為「佔領戰」，但此處語意為「連續擊殺同一敵人 4 次」。目前保留「完全壓制」（僅 Warning）。若要求與對照表完全一致，可改為「佔領戰」。

## 六、剩餘範圍（尚未開始）

T1～T3 已完成 3,794 / 7,621 條；其餘 **3,827 條**：

| 檔案 | 條目 |
|---|---:|
| Switchboard.int | 3,555 |
| Engine.int | 177 |
| Subtitles.int | 95 |

`int_test\` 與編碼實測依既定規則延後，未列入本階段驗證。
