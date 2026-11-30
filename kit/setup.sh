#!/bin/bash
# One-time setup in a fresh cloud workspace. Run from the kit folder.
set -e
cd "$(dirname "$0")"
npm i --silent
rm -rf shared/katex && mkdir -p shared/katex && cp -r node_modules/katex/dist/katex.min.css node_modules/katex/dist/fonts shared/katex/
python3 -c "import playwright, fontTools, brotli" 2>/dev/null || pip install --break-system-packages -q playwright fonttools brotli
ls /usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc >/dev/null && echo "Noto CJK OK"
which ffmpeg >/dev/null && echo "ffmpeg OK"
mkdir -p fonts "${REEL_OUT:-$HOME/reels}"
[ -f .env ] || printf "MM_KEY=\nMM_VOICE=Cantonese_ProfessionalHost（M)\nMM_BASE=https://api.minimax.io\n" > .env
chmod 600 .env
echo "setup done"
