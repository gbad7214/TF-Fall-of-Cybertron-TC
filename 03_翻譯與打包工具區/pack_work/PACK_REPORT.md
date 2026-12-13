# 封裝作業報告（Coalesced.int 繁中化，步驟 1–5）

日期：2026-12-07　·　工作目錄：`work\pack_work\`

## 步驟 1　解包與空轉驗證

| 項目 | 結果 |
|---|---|
| 解包來源 | `work\pack_work\Coalesced.int`（758,299 bytes） |
| 解包目的 | `work\pack_work\unpacked\` |
| 標頭 | 60（= 30 個檔案 × 2 個字串） |
| 條目數 | 30 |
| 目錄層級 | `%ROOTDIR%TransGame\Localization\INT\`（20）、`%ROOTDIR%HM_Engine\Localization\INT\`（1）、`%ROOTDIR%Engine\Localization\INT\`（9） |
| `_manifest.json` | 已產生（打包必需） |

空轉測試：未改動任何檔案 → `pack_tree.py` 重新打包 30 檔 → 再解包比對，**30/30 內容一致（僅 LF→CRLF 正規化）**，結構、檔名、順序、路徑全數正確。

> 空轉時發現並修正 `pack_tree.py` 一個判定缺陷：`has_wide` 原本把 `surrogateescape`
> 產生的孤立代理字元（`\udcXX`，代表原 ANSI 檔的 0x80–0xFF 位元組）視為寬字元，
> 導致 4 個未翻譯的 ANSI 檔被誤轉 UTF-16。改為排除代理字元後，未翻譯檔維持 ANSI。

## 步驟 2　Descriptions.int

解包後 `TransGame\Localization\INT\Descriptions.int`（2,911 bytes / 61 行）內容為：

```
[Objects]
TnAnimTurnInPlace=Turn In Place (TN)
TnWeaponEffectPlayMuzzleFX=Muzzle FX
TnDamageAttachedPawnDestructionEffectFactory=Damage Attached Pawn
...
```

- 全部是 UE3 動畫節點／武器效果／破壞觸發器類別的**物件描述（開發工具中繼資料）**，
  供編輯器 Content Browser 顯示，**不含任何遊戲內顯示文字**（無對話、無 UI、無任務文字）。
- 判定：**保留原樣，不翻譯**（維持與原始封包相同內容）。
- 同名的 `Engine\Localization\INT\Descriptions.int`（8,158 bytes）與
  `HM_Engine\Localization\INT\Descriptions.int`（2,502 bytes）亦同屬開發中繼資料，一併保留。
- `int_zhTW\Descriptions.int` 與原始檔內容相同（僅換行 CRLF 化），未列入 12 檔定稿清單。

## 步驟 3　覆蓋 12 個定稿譯檔

依 `loc\T6_final_report.md` 的 12 檔清單（T1–T6、7,621 條）覆蓋至
`unpacked\%ROOTDIR%TransGame\Localization\INT\`：

| 檔案 | bytes | 檔案 | bytes |
|---|---:|---|---:|
| UIText.int | 39,683 | Subtitles.int | 6,849 |
| UIText_PC.int | 173 | Switchboard.int | 242,306 |
| Launch.int | 627 | Engine.int | 8,052 |
| TransGame.int | 181,930 | TransContent.int | 4,327 |
| TransGame_PC.int | 2,092 | DLCMaps__TransGame.int | 786 |
| GFxUI.int | 309 | OnlineSubsystemDemonware.int | 107 |

- 12 檔全部對應 **TransGame\Localization\INT\** 層級（已用行數比對確認：GFxUI 12 行／
  OnlineSubsystemDemonware 4 行皆與 TransGame 版本相符，非 Engine 版本）。
- 覆蓋後 12/12 MD5 與 `int_zhTW\` 一致。
- `Engine\Localization\INT\` 的同名檔案（Engine.int 13,535、GFxUI.int 216、
  Launch.int 645、OnlineSubsystemDemonware.int 28 等）為 PC 引擎層獨立字串，
  不屬本次 12 檔範圍，維持原樣（未翻譯）。

## 步驟 4　字元級安檢

掃描 13 檔（12 檔 + Descriptions.int），共 2,146 個不重複字元（含 TAB）：

| 類別 | 數量 |
|---|---:|
| 漢字 | 2,041 |
| 全形標點 | 14（、。《》「」！（），／：；？） |
| 特殊符號 | 3（·U+00B7、—U+2014、…U+2026）＋ TAB U+0009 |
| 基本 ASCII | 87 |

簡體字判定（OpenCC `s2t` 逐字轉換，另以 85 個已知簡體字驗證偵測覆蓋率 100%）：

- `s2t` 會改寫的候選字 12 個：托 征 群 凶 秘 峰 游 岩 痴 伙 准 吃
- 需語境判定的歧義字 4 個：干 台 里 划
- 逐筆回原文行核對結果：**全部為台灣繁體正確用法**，非簡體字。
  （烏托邦／密卡托納斯、征服、社群／蟲群／群星、凶猛／凶險、秘密、高峰、
  游擊兵／游泳、岩漿、白痴、傢伙、准許／獲准、吃；干擾、控制台／平台、
  萬里長城、划算）
- 文字亦一致使用台灣字形：裡、著、於、麼、為（未出現 裏／着／于／麽／爲），
  未出現「后」「发」「体」等簡體字。
- **簡體字：0 個，無需修正，`int_zhTW\` 無需同步。**
- U+FFFD：0；孤立代理字元：0。

順帶修正一處標點不一致（非簡體字，但屬字元級異常）：
`Switchboard.int` 第 263 行「奧利安**．**派克斯」×2 → 「奧利安**·**派克斯」
（同檔第 3293 行同一角色已用「·」，已同步 `int_zhTW\Switchboard.int`）。

字集清單：`work\pack_work\udk_charset_utf16.txt`
UTF-16 LE 含 BOM、CRLF、**2,145 個字元**（12,872 bytes），
與封裝後實際用字零差異（無多餘、無遺漏）。
註：TAB 為控制字元不列入字集；ASCII 未用到 `! & + : @ ^ | ~` 共 8 個，
若字型需顯示玩家自訂名稱，建議補齊整個 0x20–0x7E。

## 步驟 5　正式封裝

| 項目 | 結果 |
|---|---|
| 輸出 | `work\pack_work\Coalesced_zhTW.int` |
| 大小 | **682,011 bytes**（原始 758,299） |
| 條目 | 30 / 30 全部寫入，檔名與順序與原始封包完全一致 |
| 標頭 | 60 |
| Unicode 條目 | 11（TransGame、Subtitles 原即 Unicode；另 9 檔因含中文由 ANSI 轉存 Unicode） |
| ANSI 條目 | 19（未翻譯的 18 檔內容與原封包逐位元相同，僅 LF→CRLF） |
| 0xAE 位元組 | `Engine_PS3.int`、`UIText_PS3.int` 的「PlayStation®Network」原樣保留 |
| 空檔 | `HM_Engine.int` 維持 0 bytes |

驗證（`verify_final.py`）：解包新封包 → 12 檔與 `int_zhTW\` 逐位元相同、
18 檔與原封包逐位元相同（換行正規化後）、30/30 全文內容一致、
U+FFFD／代理字元 0、字集完全覆蓋 → **ALL OK**。
