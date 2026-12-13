# 《變形金剛：賽博坦殞落》PC 版繁體中文補丁
**Transformers: Fall of Cybertron — Traditional Chinese Localization Patch**

> **施工中提醒**：目前仍是早期版本，主線破關與日常遊玩沒問題，但部分台詞語氣還在持續潤飾中，若有奇怪的地方歡迎[直接回報](https://github.com/gbad7214/TF-Fall-of-Cybertron-TC/issues)，我會讓大肥魚連夜加班修完。

## 📥 玩家下載與安裝方式

1. **下載補丁**：點擊本頁面右側欄位的 **[Releases](https://github.com/gbad7214/TF-Fall-of-Cybertron-TC/releases)**，依需求下載其中一個版本的壓縮包並解壓縮（**二擇一即可**）：
   - **1080p 版**（`TFOC_TC_Patch_v1.1_1080p.zip`）：對話字幕字高 24 / 頭頂標記字高 19。
   - **2K 版**（`TFOC_TC_Patch_v1.1_2K.zip`）：對話字幕字高 28 / 頭頂標記字高 22（字幕字體較大）。
2. **覆蓋檔案**（覆蓋前請先備份原版同名檔案）：
   - 將 **`Startup_int.xxx`** 放入：`<遊戲根目錄>\TransGame\CookedPC\`
   - 將 **`Coalesced.int`** 放入：`<遊戲根目錄>\TransGame\Localization\Cooked\PC\`

> [!NOTE]
> **什麼是遊戲根目錄？** 打開後直接看得到 `TransGame` 資料夾的那一層（例如 `...\Transformers Fall of Cybertron\`）。若遊戲內找不到上述資料夾結構，請先確認遊戲版本是否正確。

> [!WARNING]
> **目前已知狀況（待後續更新補齊）**：關卡讀取畫面（Loading Screen）使用的是獨立內嵌的 Scaleform 向量字型（`LoadScreen_GFX`），目前尚未替換為繁中字形，因此讀取畫面的關卡名與提示暫時保留英文原文，避免顯示成方塊字。

## ⚠️ 免責聲明
本補丁僅包含繁體中文翻譯文本與重製字型檔，**不包含任何遊戲本體與官方原始程式**，請自行準備原版遊戲。本專案僅供語言學習與技術交流，遊戲版權歸原開發商與發行商所有。

---

## 📊 補丁規格與現況

| 項目 | 規格說明 |
| :--- | :--- |
| **完整文本漢化** | 共收錄 **7,621 條** 遊戲內可翻譯文本，涵蓋主線劇情字幕、系統介面（UI）、武器與技能說明、多人與逃亡模式（Escalation）詞條 |
| **繁體點陣字庫** | `Startup_int.xxx` 替換為 **Noto Sans TC** 點陣字庫（收錄 **2,313 字**），調整字幕與角色頭頂標記字高（提供 1080p / 2K 兩種尺寸）；讀取畫面獨立字型待後續補齊 |
| **統一術語標準** | 建立 **412 筆** 角色、陣營、武器與技能專有名詞對照表（`角色與術語對照表_定稿.tsv`），貼近台灣變形金剛社群習慣譯名 |

## 📖 重點譯名對照（節錄）

| 原文 | 繁中定稿譯名 | 原文 | 繁中定稿譯名 |
| :--- | :--- | :--- | :--- |
| **Optimus Prime** | 柯博文 | **Megatron** | 密卡登 |
| **Bumblebee** | 大黃蜂 | **Starscream** | 天王星 |
| **Shockwave** | 震盪波 | **Soundwave** | 音波 |
| **Brawl** | 轟天雷 | **Onslaught** | 突擊 |
| **Metroplex** | 猛大帥 | **Grimlock** | 鋼鎖 |
| **Sideswipe** | 斯偉伯 | **Swoop** | 飛鏢 |
| **Warpath** | 戰戟 | **Cliffjumper** | 跳崖者 |
| **Jazz** | 爵士 | **Teletraan 1** | 顯像一號 |

## 🛠️ 儲存庫內含工具

本專案同時公開漢化過程中使用的 Python 文本處理與防呆驗證工具：
- `02_最終定稿文本_INT\`：解包後的 12 份繁體中文定稿 `.int` 本地化文本檔。
- `03_翻譯與打包工具區\tools\intloc.py`：`.int` 文本解包、封裝與長度／格式自動校驗腳本。
- `03_翻譯與打包工具區\pack_work\`：UDK 點陣字集抽取（`gen_charset.py`）、缺字掃描（`scan_charset.py`）與封包驗證工具。
- `字集防呆比對工具.pyw`：為日後文本微調與錯字修正準備的 GUI 缺字防呆小工具，不用敲指令即可比對修改後的句子是否超出 `Startup_int.xxx` 內嵌字集。

## 💬 問題回報與建議
若在遊玩過程中發現錯字、語意不順、譯名不一致或缺字情況，歡迎前往本專案的 **[Issues](https://github.com/gbad7214/TF-Fall-of-Cybertron-TC/issues)** 回報（建議附上所在章節／畫面與原文／現譯對照）。後續會視情況整理修正並更新補丁，由專案維護者統一修改與發布新版本，你想拉分支改也可以。

## 🏆 聯合製作名單 🧠🤡🔧🔥💥🗣️

| 成員 | 擔當職務 |
| :--- | :--- |
| **我** | 專案總監、使喚 AI、檔案沒放好搞炸了 |
| **Claude** | 拆解封包邏輯、寫程式勞工、腳本重構 |
| **ChatGPT** | 語氣潤飾、術語校對、名詞查詢 |
| **Gemini** | 動嘴 QA 監工、寫咒語使喚大肥魚、抓翻譯蟲 |
| **DeepSeek Harness（大肥魚）** | 頭號翻譯苦力、全檔安檢、搶救炸開的檔案 |

### 使用工具
* **UDK (Unreal Development Kit)**：點陣字型貼圖生成
* **UPK Explorer**：`.xxx` 封包解包、字庫與貼圖物件重組
