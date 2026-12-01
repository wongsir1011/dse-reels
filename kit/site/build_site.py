#!/usr/bin/env python3
"""Compress finished reels into /home/claude/dse-physics/v and write index.html."""
import json, subprocess, sys
from pathlib import Path
SITE = Path('/home/claude/dse-physics'); V = SITE / 'v'; V.mkdir(parents=True, exist_ok=True)
REELS = Path('/root/reels')
YT_IDS = Path(__file__).resolve().parent.parent / 'youtube' / 'uploaded.json'   # upload_youtube.py 嘅輸出（只有影片 ID）
YT = {k: v['id'] for k, v in json.loads(YT_IDS.read_text(encoding='utf-8')).items()} if YT_IDS.exists() else {}
LIST = [  # n, slug, title, code, format, chapter
 (1, 'f01_scalar_vector', '標量與向量', 'F1', '比較對決', '力和運動'),
 (2, 'f02_st_graph', 's-t 圖', 'F2', '圖像判讀', '力和運動'),
 (3, 'vt_graph', 'v-t 圖', 'F3', '圖像判讀', '力和運動'),
 (4, 'f04_suvat', '勻加速運動方程', 'F4', '公式拆解', '力和運動'),
 (5, 'f05_vertical_throw', '自由落體與豎直拋射', 'F5', '60 秒例題', '力和運動'),
 (6, 'f06_inertia', '牛頓第一定律與慣性', 'F6', '生活解謎', '力和運動'),
 (7, 'f07_newton2', '牛頓第二定律', 'F7', '公式拆解', '力和運動'),
 (8, 'f08_newton3', '牛頓第三定律', 'F8', '常見錯誤', '力和運動'),
 (9, 'f09_incline', '力的分解與斜面', 'F9', '60 秒例題', '力和運動'),
 (10, 'f10_friction_fbd', '摩擦力與自由體圖', 'F10', '概念三幕', '力和運動'),
]
def dur(p): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(p)], capture_output=True, text=True).stdout)
vids = []
for n, slug, title, code, fmt, ch in LIST:
    src = REELS / slug / 'final.mp4'
    if not src.exists(): continue
    out = V / f'{n:02d}_{slug}.mp4'
    if not out.exists() or out.stat().st_mtime < src.stat().st_mtime:
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', str(src), '-vf', 'scale=720:1280:flags=lanczos', '-c:v', 'libx264', '-preset', 'veryfast',
                        '-crf', '27', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '96k', '-movflags', '+faststart', str(out)], check=True)
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', str(REELS / slug / 'cover.jpg'), '-vf', 'scale=540:960', '-q:v', '4', str(V / f'{n:02d}_{slug}.jpg')], check=True)
    vids.append(dict(n=n, file=f'{n:02d}_{slug}', title=title, code=code, fmt=fmt, ch=ch, yt=YT.get(code, ''), dur=round(dur(out)), mb=round(out.stat().st_size / 1e6, 1)))
tpl = (Path(__file__).parent / 'index.tpl.html').read_text(encoding='utf-8')
(SITE / 'index.html').write_text(tpl.replace('/*VIDS*/', json.dumps(vids, ensure_ascii=False)).replace('%COUNT%', str(len(vids))), encoding='utf-8')
(SITE / '.nojekyll').write_text('')
for v in vids: print(v)
