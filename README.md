# 《變形金剛：賽博坦殞落》PC 版繁體中文補丁
**Transformers: Fall of Cybertron — Traditional Chinese Localization Patch**

## 📥 玩家下載與安裝方式

1. **下載補丁**：點擊本頁面右側欄位的 **[Releases](https://github.com/gbad7214/TF-Fall-of-Cybertron-TC/releases)**，下載最新版本的 `TFOC_TC_Patch_v1.0.zip` 並解壓縮。
2. **覆蓋檔案**（覆蓋前請先備份原版同名檔案）：
   - 將 **`Startup_int.xxx`** 放入：`<遊戲根目錄>\TransGame\CookedPC\`
   - 將 **`Coalesced.int`** 放入：`<遊戲根目錄>\TransGame\Localization\Cooked\PC\`

> **什麼是遊戲根目錄？** 打開後直接看得到 `TransGame` 資料夾的那一層（例如 `...\Transformers Fall of Cybertron\`）。若遊戲內找不到上述資料夾結構，請先確認遊戲版本是否正確。

## ⚠️ 免責聲明
本補丁僅包含繁體中文翻譯文本與重製字型檔，**不包含任何遊戲本體與官方原始程式**，請自行準備原版遊戲。本專案僅供語言學習與技術交流，遊戲版權歸原開發商與發行商所有。

---

# TFOC 繁中專案（Transformers: Fall of Cybertron 繁中化）

## 專案結構

```
D:\DFU\TFOC_繁中專案\
├─ 02_最終定稿文本_INT\        從 能玩的最重要兩個\Coalesced.int 解包的最終繁中定稿（30 檔，12 檔已翻）
├─ 03_翻譯與打包工具區\
│   ├─ tools\                  intloc.py 等翻譯／校驗工具
│   ├─ pack_work\              字集、封裝驗證腳本、pack_tree / unpack_tree
│   └─ loc\                    翻譯工作區（batches、t3–t6 譯文、glossary、規則、報告）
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

## 🏆 聯合製作名單

| 成員 | 擔當職務 |
| :--- | :--- |
| **我** | 專案總監、使喚 AI、檔案沒放好搞炸了 |
| **Claude** | 拆解封包邏輯、寫程式勞工、腳本重構 |
| **ChatGPT** | 語氣潤飾、術語校對、名詞查詢 |
| **Gemini** | 動嘴 QA 監工、寫咒語使喚大肥魚、抓翻譯蟲 |
| **DeepSeek Harness（大肥魚）** | 頭號翻譯苦力、全檔安檢、搶救炸開的檔案 |
