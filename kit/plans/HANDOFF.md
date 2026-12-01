# 銜接方案：DSE 物理「一條片睇明」100 條

> 新對話第一步：讀呢份檔案同 `kit/plans/scripts_F1-F10.md`，再載入 `dse-physics-reel` skill。

## 1. 已完成
| 項目 | 狀態 | 位置 |
|---|---|---|
| `dse-physics-reel` skill | 已寫好（課題地圖、8 款格式、旁白規則、流程） | claude.ai 技能 |
| 製作工具 kit | 已測試可用：KaTeX 公式、數據圖、光線圖、電路、拋體／波動畫、MiniMax 配音 | GitHub `wongsir1011/dse-reels` → `kit/` |
| F3《v-t 圖》試作片 | 已完成，已加封面（約 103 秒） | spec：`kit/specs/vt_graph.py`；影片要用 spec 重新生成 |
| 出片次序 | 跟課程章節：力和運動 F1–F18 → 熱和氣體 → 波動 → 電和磁 → 放射 → 四個選修 | skill 嘅「100 條課題地圖」 |
| 第 1–10 條劇本（F1–F10） | 用戶已確認 | `kit/plans/scripts_F1-F10.md` |
| 第 1–10 條影片（F1–F10） | **已出片並交付（2026-12-01）**，長度 80–101 秒 | spec：`kit/specs/f01_*.py`–`f10_*.py`、`vt_graph.py` |
| 物理網站 | 已建：GitHub `wongsir1011/dse-physics`（720×1280 壓縮版，每條約 3 MB） | 生成：`python3 kit/site/build_site.py`（改 LIST 加新片） |
| kit 新增 | `D()` 自由向量／力圖（physics.js `diagram`）、`bus`、`truck`、DYN `vthrow`（loop 參數）、`track` | `kit/shared/physics.js`、`kit/gen.py` |

## 2. 新對話要做
1. `add_repo wongsir1011/dse-reels`（access=push，因為要推 spec 返上去）。
2. 只拉 kit（唔好拉成個 repo，有 180 MB 文言影片）：
   ```bash
   git clone -q --depth 1 --filter=blob:none --sparse https://github.com/wongsir1011/dse-reels ~/dse-reels
   cd ~/dse-reels && git sparse-checkout set kit && cd kit && ./setup.sh
   export REEL_OUT=~/reels
   ```
3. 請用戶重新提供 MiniMax API key（國際版），寫入 `kit/.env` 嘅 `MM_KEY=`，`chmod 600`。唔好 print、唔好 commit（.gitignore 已排除 .env）。
4. 用戶確認 `scripts_F1-F10.md`（或者提出修改）後，逐條寫 spec 去 `kit/specs/`（參考 `vt_graph.py`），生成 → `make_fonts.py` → 估時 → `qa.py` 睇版面 → `build.py` 配音出片 → `check.py video` 抽格 → 交付。
5. 每做完一條：影片以課題名命名（例如 `標量與向量.mp4`），連同 `cover.jpg`（IG 封面）一齊 SendUserFile；spec 推返上 GitHub（`git -c push.negotiate=true push`）。

## 3. 規格（用戶已確認）
- 2027 HKDSE 物理現行課程（唔用 2026 年 6 月諮詢稿）
- 1080×1920、90–110 秒（例題可到 120 秒）、仿 3D 黏土風
- MiniMax `Cantonese_ProfessionalHost（M)`、語速 1.05
- 中英術語夾雜（第一次出現先講英文）；單位旁白用中文讀法
- 格式按課題揀（8 款），唔使千篇一律三幕
- 批量做法：一批劇本先寫好，一次過俾用戶確認，之後連續製作
- 用戶偏好：簡潔直接、誠實評估、大改動先問、細節自己處理；用「番」唔用「返」

## 4. 下一步／未決
- 下一批：F11–F18 劇本已寫好（`kit/plans/scripts_F11-F18.md`），**等用戶確認**；確認後先做片。
- 網站：新片出咗之後 clone `dse-physics`，喺 `kit/site/build_site.py` 嘅 LIST 加一行，跑完 commit + push。GitHub Pages 要用戶喺 repo Settings → Pages 開（main / root）。
- 實測：estimate 時長 × 約 1.08 ≈ 真實時長；想 90 秒以上，estimate 要 ≥ 84 秒（F7、F8 約 80 秒，偏短）。
- 文言網站 `wongsir1011.github.io/dse-reels/` 嘅 GitHub Pages 用戶有冇開咗，未確認。

## 5. 已知坑
- `G()` 頭三個參數係位置（gx, gy, gw）；`x=`／`y=` 係數據範圍。
- 改咗字幕或標籤文字後要再跑 `make_fonts.py`。
- 背景程式喺回覆完結後幾分鐘會被停：長時間工作要喺同一輪內用前景指令等候（每次最多 10 分鐘）。
- MiniMax 讀錯字：用 spec 嘅 `say_map` 或 cue 嘅 `say` 改同音字，畫面字幕照顯示原字。
- Gemini TTS 每日只得 100 次，唔好用。
