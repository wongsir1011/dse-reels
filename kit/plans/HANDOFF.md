# 銜接方案：DSE 物理「一條片睇明」100 條

> 新對話第一步：讀呢份檔案，再載入 `dse-physics-reel` skill。劇本：`scripts_F1-F10.md`、`scripts_F11-F18.md`、`scripts_H1-H8.md`、`scripts_W1-W8.md`、`scripts_W9-W15.md`、`scripts_E1-E10.md`、`scripts_E11-E20.md`、`scripts_R1-R7.md`。

## 1. 已完成
| 項目 | 狀態 | 位置 |
|---|---|---|
| `dse-physics-reel` skill | 已寫好（課題地圖、8 款格式、旁白規則、流程） | claude.ai 技能 |
| 製作工具 kit | 已測試可用：KaTeX 公式、數據圖、光線圖、電路、拋體／波動畫、MiniMax 配音 | GitHub `wongsir1011/dse-reels` → `kit/` |
| F3《v-t 圖》試作片 | 已完成，已加封面（約 103 秒） | spec：`kit/specs/vt_graph.py`；影片要用 spec 重新生成 |
| 出片次序 | 跟課程章節：力和運動 F1–F18 → 熱和氣體 → 波動 → 電和磁 → 放射 → 四個選修 | skill 嘅「100 條課題地圖」 |
| 第 1–10 條劇本（F1–F10） | 用戶已確認 | `kit/plans/scripts_F1-F10.md` |
| 第 1–10 條影片（F1–F10） | **已出片並交付（2026-12-01）**，長度 80–101 秒 | spec：`kit/specs/f01_*.py`–`f10_*.py`、`vt_graph.py` |
| 第 11–18 條影片（F11–F18） | **已出片並交付（2026-12-01）**，長度 89–103 秒 | spec：`kit/specs/f11_*.py`–`f18_*.py` |
| 第 19–26 條影片（H1–H8 熱和氣體） | **已出片並交付（2026-12-01）**，長度 94–108 秒 | spec：`kit/specs/h01_*.py`–`h08_*.py` |
| 第 27–34 條影片（W1–W8 波動） | **已出片並交付（2026-12-01）**，長度 85–105 秒 | spec：`kit/specs/w01_*.py`–`w08_*.py` |
| 第 35–41 條影片（W9–W15 波動） | **已出片並交付（2026-12-01）**，長度 95–112 秒 | spec：`kit/specs/w09_*.py`–`w15_*.py` |
| 第 42–51 條影片（E1–E10 電和磁） | **已出片並交付（2026-12-01）**，長度 84–102 秒 | spec：`kit/specs/e01_*.py`–`e10_*.py`；電路／電荷繪圖 helper 喺 `kit/elec.py`（gen.py 自動載入：loop、wire、cell、res、bulb、meter、diode、charge、arrow、text、TBL、THEAD） |
| 第 52–61 條影片（E11–E20 電和磁） | **已出片並交付（2026-12-01）**，長度 85–106 秒 | spec：`kit/specs/e11_*.py`–`e20_*.py`；elec.py 加 bfield、compass、magnet、coil、wire_dot、rings |
| 第 62–68 條影片（R1–R7 放射現象和核能） | **已出片並交付（2026-12-02）**，長度 97–105 秒；**必修 68 條全部完成** | spec：`kit/specs/r01_*.py`–`r07_*.py`；elec.py 加 nucleus、orbit、electron |
| 第 69–76 條影片（A1–A8 選修：天文和航天科學） | **已出片並交付（2026-12-02）**，長度 89–122 秒 | spec：`kit/specs/a01_*.py`–`a08_*.py`；劇本 `plans/scripts_A1-A8.md`；physics.js 加 kepler、retro、epicycle（epicycle 臂線已加 fill=none，否則出黑色三角） |
| 第 77–84 條影片（B1–B8 選修：原子世界） | **已出片並交付（2026-12-02）**，長度 80–105 秒 | spec：`kit/specs/b01_*.py`–`b08_*.py`；劇本 `plans/scripts_B1-B8.md`；physics.js 加 scatter（α 散射，庫侖力數值積分）、spiral（電子螺旋跌入核）、photo（光子打金屬彈出電子） |
| 第 85–92 條影片（N1–N8 選修：能量和能源的使用） | **已出片並交付（2026-12-02）** | spec：`kit/specs/n0*.py`；劇本 `plans/scripts_N1-N8.md`；電費 $1.5／度係示意 |
| 第 93–100 條影片（M1–M8 選修：醫學物理） | **已出片並交付（2026-12-02）**；**100 條全部完成** | spec：`kit/specs/m0*.py`；劇本 `plans/scripts_M1-M8.md`；M7 μ 數值係示意 |
| YouTube | F1–F10 已上載（公開，ID 喺 `kit/youtube/uploaded.json`）；F11–F18（`videos_F11-F18.json`）、H1–H8（`videos_H1-H8.json`）、W1–W8（`videos_W1-W8.json`）、W9–W15（`videos_W9-W15.json`）、E1–E10（`videos_E1-E10.json`）、E11–E20（`videos_E11-E20.json`）、R1–R7（`videos_R1-R7.json`）、A1–A8、B1–B8、N1–N8、M1–M8（`videos_*.json`）標題描述已備好，**用戶分日上載中**（頻道每日上載上限約 10 條，唔係 API 配額） | 腳本：`kit/youtube/upload_youtube.py`（用戶自己部電腦行）；`make_meta.py` 生成標題描述 |
| 物理網站 | https://wongsir1011.github.io/dse-physics/ ：撳封面用 YouTube 播（有 ID 先用），「直接播放」／「下載」用 720×1280 壓縮版（每條約 3 MB） | 生成：`python3 kit/site/build_site.py`（改 LIST；YouTube ID 自動讀 `kit/youtube/uploaded.json`） |
| kit 新增 | `D()` 自由向量／力圖（physics.js `diagram`）、`bus`、`truck`；DYN `vthrow`、`track`、`hthrow`（水平拋＋直跌對照）、`collide`（一維碰撞）、`circle`（圓周運動＋繩斷切線飛）、`orbit`（衛星軌道）、`particles`（粒子盒，vib=固體震動）、`pwave`（橫／縱波粒子）、`standing`（駐波）、`ripple`（水波槽：直波、衍射、雙源干涉、折射）、`tir`（折射／全內反射，入射角可掃）、`fibre`（光纖）、`flow`（電荷沿電路流動）、`gen`（線圈喺磁極間轉＋ε-t 圖；mode ac／dc／motor，flip 對調磁極，ghost 比較曲線）；lens art 加 `f2`（2F 點）、`ray3`、`fs`、`rw`；diagram 白色文字自動用深色描邊；字幕唔再喺英文詞或公式（n₁ sin θ₁、Δy）中間斷，唔再拆開「等於」，唔再單獨出「一，」「三，」 | `kit/shared/physics.js`、`kit/gen.py` |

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
- 用戶分日上載 F11–F18、H1–H8、W1–W8、W9–W15、E1–E10、E11–E20、R1–R7、A1–A8、B1–B8、N1–N8、M1–M8 去 YouTube，之後傳 `uploaded.json` 返嚟 → 更新 `kit/youtube/uploaded.json` → 跑 `build_site.py` → push 兩個 repo。
- 100 條課題地圖全部出晒。之後只係按用戶上載進度更新 `uploaded.json` 同網站。
- 注意：卡片／貼紙等純文字唔好用 `T_e` 呢類底線寫法（會直接顯示底線），用 Te、Pc 或 Unicode 下標；TEX 先用 `_`。
- W1–W8 出片時字幕可能有單獨「一」「三」閃出（舊 split_subs），未重出。
- `make_meta.py` 會自動將描述入面嘅 < > 換做全形（YouTube 唔准）。
- 每批新片：`make_meta.py` 加一個 BATCH 生成 YouTube 標題描述；`build_site.py` LIST 加行。
- 實測：estimate 時長 × 約 1.08–1.15（W 批約 1.1） ≈ 真實時長；想 90 秒以上，estimate 要 ≥ 84 秒。旁白約 290 字 ≈ 100 秒。
- F9、F10 字幕有兩處英文詞斷開（「m / g sin」、「free-body / diagram」），已上 YouTube，未重出；用戶話要先改。
- 文言網站 `wongsir1011.github.io/dse-reels/` 嘅 GitHub Pages 用戶有冇開咗，未確認。

## 5. 已知坑
- `G()` 頭三個參數係位置（gx, gy, gw）；`x=`／`y=` 係數據範圍。
- 改咗字幕或標籤文字後要再跑 `make_fonts.py`。
- 背景程式喺回覆完結後幾分鐘會被停：長時間工作要喺同一輪內用前景指令等候（每次最多 10 分鐘）。
- MiniMax 讀錯字：用 spec 嘅 `say_map` 或 cue 嘅 `say` 改同音字，畫面字幕照顯示原字。
- Gemini TTS 每日只得 100 次，唔好用。
- spec 入面唔好用 `A`、`D`、`G`、`S`、`TX`、`BX`、`TEX`、`PER`、`DYN` 做變數名（會蓋過 helper）。
- `build.py` 每個項目資料夾有一份副本（gen 時複製）；改咗 kit 嘅 build.py 要重新 gen 或手動複製。
