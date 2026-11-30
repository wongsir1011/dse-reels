# 一條片睇明 · Reel kit

9:16 教學短片產生器（HTML 動畫 → Playwright 逐格截圖 → ffmpeg），MiniMax 粵語配音。
由 `dse-physics-reel` skill 使用；`dse-classics-reel` 嘅 quote 格式亦相容。

```
./setup.sh                         # 一次性：katex、字型檢查、.env
export REEL_OUT=~/reels
python3 gen.py specs/vt_graph.py   # 生成項目
python3 make_fonts.py              # 字型子集（每次改字幕或新項目後）
cd ~/reels/vt_graph && python3 build.py --estimate --no-render && python3 ~/…/kit/qa.py .
python3 build.py                   # MiniMax 配音 + 出片
```
