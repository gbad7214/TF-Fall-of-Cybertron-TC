# 《變形金剛：賽博坦殞落》PC 版中文化 — T4、T5 完成報告

- 報告日期：2026-11-29
- 本階段：T4（`Engine.int`）＋ T5（`Subtitles.int`）
- 結果：**T4 177/177、T5 95/95 完成，兩者 verify 皆 0 Error**
- 尚未開始 T6（`Switchboard.int`）

## 一、驗收結果

| Tier | 檔案 | 條目 | 唯一原文 | Error | Warning | 累計 |
|---|---|---:|---:|---:|---:|---:|
| T4 | Engine.int | 177 | 160 | 0 | 14 | 3,971 |
| T5 | Subtitles.int | 95 | 95 | 0 | 10 | **4,066** |

```
verify --only "Engine.int"    → errors=0 warnings=14
verify --only "Subtitles.int" → errors=0 warnings=10
verify --only "T1–T5 共 10 檔" → errors=0 warnings=156
```

T1～T3 回歸驗證仍為 0 Error（T1/T2 36 Warning、T3 105 Warning，皆為既有記錄級項目）。

## 二、T4（Engine.int）

- 160 條唯一原文，其中 147 條新譯、13 條由既有翻譯記憶重用（Offline、Online、Name、Default、Connection Error、Loading、Success、Ping、Rank、Score、Deaths、Kills、LOADING）。
- 內容涵蓋線上好友狀態、連線錯誤、下載／傳輸進度、暫停與儲存、對戰訊息、踢除原因、存取控制、伺服器與玩家資訊欄位。
- 所有格式碼均保留：`%s`、`%i`、`%3.1f%%`、`` `o ``、`` `k ``。例：
  - `ReceiveSize=大小 %iK，完成 %3.1f%%`
  - `DeathString=`o 失蹤了`
- 14 筆 Warning：10 筆 ASCII 品牌／技術詞（URL、CPU、F10、IP、iK、LAN）、1 筆寬度、3 筆全域短標籤 TM（Select／Shockwave／Alert）。無 Error。

## 三、T5（Subtitles.int）

- 95 條唯一原文，94 條新譯；標題 `TRANSFORMERS: Fall of Cybertron` 沿用既有譯名。
- 語氣處理：
  - **鋼鎖**：Chapter11Outro02 用粗獷、簡短口吻（「有可能……」）。
  - **飛標**：Chapter11Outro01、03 依確認結果為說話者，用直接、略帶調侃的語氣。
  - **震盪波**：Chapter10Outro06 用冷靜、理性、偏學術語氣（「以他目前的受損狀態……變形型態將會永久固定」）。
  - **戰鬥／無線電**：Chapter1、Chapter8、Chapter13 保持簡潔急促。
  - **Metroplex**：Chapter12 保持莊重、儀式性語氣；`Till all are one` 依對照表譯「直到萬眾一心」。
- 依 Q026～Q034 確認結果完成 **11 條最終微調**：第 25、27、28、33、44、46、47、59、80、81、83 行；已同步更新 `b025.jsonl`、`tm.jsonl` 與 `int_zhTW\Subtitles.int`。
- 10 筆 Warning：5 筆寬度、2 筆術語誤報（句子中的 `Metroplex heeds the call...` 對上章節名、物理 `vortex` 對上角色 Vortex）、3 筆全域短標籤 TM。無 Error。

## 四、Q026～Q034 已定案

| 編號 | Section / Key | 確認說話者／結果 |
|---|---|---|
| Q026 | Chapter3Outro01 | 柯博文（Optimus Prime） |
| Q027 | Chapter3Outro05-07 | 25 鐵皮（Ironhide）；26 柯博文；27 鐵皮 |
| Q028 | Chapter5Outro08 | 爵士（Jazz） |
| Q029 | Chapter8Outro03 | 突擊（Onslaught） |
| Q030 | Chapter10Intro01 | 突擊（Onslaught） |
| Q031 | Chapter11Outro01-03 | 80 飛鏢（Swoop）；81 鋼鎖（Grimlock）；82 飛鏢（Swoop） |
| Q032 | Chapter12Outro01、03 | 83、85 飛輪（Ratchet） |
| Q033 | Chapter13Outro01-03 | 94 密卡登；95 柯博文；96 密卡登 |
| Q034 | Chapter3Outro08 | `megacycle` 定案譯「大週期」 |

> 對照表 Swoop 的定稿仍為「飛標」；questions 備註依來函記為「飛鏢」並標註差異。若之後要全域改名，再另案處理。

## 五、規則與對照表更新

- **Prime 稱呼分流**已寫入 `rules.md`：頭銜（如 `the last Prime`）與多人配置等級維持「至尊」；劇情對話直接稱呼柯博文時譯「柯博文」，軍階／正式語境用「領袖」，不直呼「至尊」。
- 已在 `glossary.tsv` 的 `Optimus Prime`、`Prime Mode` 備註欄補上同一分流說明。
- `megacycle` 已補入 `glossary.tsv`（其他，定稿「大週期」），對照表現為 **381 條**。
- T5 第 83 行已由「至尊」改為「柯博文，鋼鎖發現的太空傳送門正變得不穩定！」

## 六、產出與資產

| 路徑 | 說明 |
|---|---|
| `int_zhTW\Engine.int`、`Subtitles.int` | 已套用（行數、CRLF、編碼不變） |
| `loc\batches\b024.jsonl`、`b025.jsonl` | T4／T5 批次套用檔 |
| `loc\t4\`、`loc\t5\` | 輸入、待譯、譯文與術語抽取紀錄 |
| `loc\t3\master.jsonl` | 共用翻譯記憶，現為 2,986 條 |
| `loc\glossary.tsv` | 381 條術語（含 `megacycle` 與 Prime 分流備註） |
| `loc\tm.jsonl` | 381 條術語 + 2,890 條單元翻譯記憶 |
| `loc\progress.tsv` | 已追加 b024、b025（累計 4,066 條） |
| `loc\questions.tsv` | 34 條；Q026～Q034 全部已定案並補齊說話者備註 |
| `loc\verify_T4.log`、`verify_T5.log`、`verify_T1_T5.log` | 分檔與 T1–T5 合併驗證紀錄 |
| `loc\tier_prep.py`、`tier_commit.py` | 可重用的分層批次流程（共用主翻譯記憶） |

## 七、剩餘範圍

T1～T5 已完成 **4,066 / 7,621** 條；僅剩 **T6：Switchboard.int 3,555 條**（尚未開始）。另 `GFxUI.int` 為 0 條、`int_test\` 依規則延後。
