# TFOC 繁中專案（Transformers: Fall of Cybertron 繁中化）

## 專案結構

```
D:\DFU\TFOC_繁中專案\
├─ 01_英文原版_INT\            從 EN原檔\Coalesced.int 解包的英文原版（30 檔，含 12 個定稿對應檔）
├─ 02_最終定稿文本_INT\        從 能玩的最重要兩個\Coalesced.int 解包的最終繁中定稿（30 檔，12 檔已翻）
├─ 03_翻譯與打包工具區\
│   ├─ tools\                  intloc.py 等翻譯／校驗工具
│   ├─ pack_work\              字集、封裝驗證腳本、pack_tree / unpack_tree
│   └─ loc\                    翻譯工作區（batches、t3–t6 譯文、glossary、規則、報告）
├─ 04_紀錄救援原始檔\
│   ├─ _raw\                   從對話紀錄抽出的原始指令與 edit 內容
│   └─ _salvage\               原始 session transcript（zstd 解壓後）與處理腳本
├─ 能玩的最重要兩個\            可直接覆蓋進遊戲的 Coalesced.int 與 Startup_int.xxx（原封不動）
├─ EN原檔\                     英文原始封包 Coalesced.int（你提供的來源）
├─ 角色與術語對照表_定稿.tsv    UTF-8 with BOM，Excel 可直接開
├─ 字集防呆比對工具.pyw         GUI 字集比對工具
└─ README.md
```

## 資料流

```
EN原檔\Coalesced.int ──unpack_tree_v2.py──▶ 01_英文原版_INT
能玩的最重要兩個\Coalesced.int ──unpack_tree_v2.py──▶ 02_最終定稿文本_INT
02_最終定稿文本_INT ──gen_charset.py──▶ 03_翻譯與打包工具區\pack_work\udk_charset_utf16_singleline.txt
01 + 02 ──tools\intloc.py scan──▶ 03_翻譯與打包工具區\loc\units.jsonl
02 ──pack_tree.py（解包目錄 + _manifest.json）──▶ Coalesced 封包
```

## 本次收尾成果

| 項目 | 結果 |
|---|---|
| 反解最終封包 | 30 檔全部解出，12 個定稿 .int 與封裝紀錄的大小完全一致（UIText 39,683／TransGame 181,930／Switchboard 242,306 …） |
| `loc/t3/b016_zh.jsonl` | 以 EN 原版逐條比對重建 **54 筆**（原紀錄 48 筆；多出的 6 筆是同一英文原文的重複條目，收錄後不影響套用） |
| `角色與術語對照表_定稿.tsv` | **412 筆**（角色 44、陣營 10、武器 31、技能 11、地點 23、UI術語 121、品牌 14、章節 13、模式 13、裝備 12、自動比對專名 120） |
| `udk_charset_utf16_singleline.txt` | **2,153 字**（漢字 2,041／全形標點 14／特殊符號 3／ASCII 95，UTF-16 LE + BOM 單行） |
| `intloc.py scan` | 7,621 條可翻譯單位、6,198 條唯一原文、2,160 次重複出現 |

## 術語表重點校正（以定稿文本為準）

| 原文 | 舊詞表 | 定稿 |
|---|---|---|
| Shockwave | 震波 | 震盪波 |
| Brawl | 吵鬧 | 轟天雷 |
| Metroplex | 大都會 | 猛大帥 |
| Sideswipe | 側擊 | 斯偉伯 |
| Swoop | 飛撲 | 飛鏢 |
| Warpath | 戰徑 | 戰戟 |
| Cliffjumper | 崖跳 | 跳崖者 |
| Onslaught | 猛攻 | 突擊 |
| Teletraan 1 | 電腦一號 | 顯像一號 |

## 路徑變更說明

`tools\intloc.py` 已改為自動推算專案根目錄：
- 來源（英文）＝`01_英文原版_INT\%ROOTDIR%TransGame\Localization\INT`
- 輸出（繁中）＝`02_最終定稿文本_INT\%ROOTDIR%TransGame\Localization\INT`
- 工作區（loc）＝`03_翻譯與打包工具區\loc`

`pack_work\gen_charset.py`、`scan_charset.py`、`verify_final.py`、`tools\_repair.py`、`tools\_fix_terms.py` 與 `字集防呆比對工具.pyw` 的寫死路徑也都同步更新，搬移後可直接執行。

另修正兩處原有缺陷：`intloc.py` 缺少 `import datetime`；`read_lines` 無法讀取 LF 換行、含 ANSI 位元組（如 `®` 的 0xAE）的英文原檔。

## 為什麼會有 04_紀錄救援原始檔

2026-12-13 17:27，DeepSeek Harness 自動更新時要把整個 `D:\DeepSeekHarness` 改名備份失敗
（installer log 連續 10 次 `Windows error: 5 存取被拒`），17:30 改為直接覆蓋安裝目錄，
放在 `D:\DeepSeekHarness\work` 的工作內容被刪除。這裡的 `loc`、`tools`、`pack_work`
是從 DSH session 對話紀錄反推還原的版本；`_raw`、`_salvage` 保存了當時的原始材料。
