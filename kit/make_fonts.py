"""Subset Noto CJK HK fonts to the characters used in this project (run on Linux with Noto CJK installed)."""
import glob, os, subprocess, string
from pathlib import Path
ROOT = Path(__file__).resolve().parent
ALL = Path(os.environ.get('REEL_OUT', str(Path.home() / 'reels')))
chars = set(string.printable)
for f in glob.glob(str(ALL / '*/scenes/*.html')) + glob.glob(str(ROOT / 'shared/*.js')) + glob.glob(str(ALL / '*/narration.json')) + glob.glob(str(ROOT / 'specs/*.py')):
    chars |= set(Path(f).read_text(encoding='utf-8'))
chars |= set('，。！？：；、「」『』《》（）【】＝→◆①②③④×…—・／＋ΔθλπΩμ±≈≠≤≥√²³⁻¹½')
txt = ROOT / 'build' / 'chars.txt'; txt.parent.mkdir(exist_ok=True)
txt.write_text(''.join(sorted(c for c in chars if c.isprintable())), encoding='utf-8')
D = '/usr/share/fonts/opentype/noto/'
for src, idx, out in [('NotoSansCJK-Black.ttc', 4, 'hk-sans-black'), ('NotoSansCJK-Bold.ttc', 4, 'hk-sans-bold'),
                      ('NotoSerifCJK-Black.ttc', 4, 'hk-serif-black')]:
    subprocess.run(['pyftsubset', D + src, f'--font-number={idx}', f'--text-file={txt}', '--flavor=woff2',
                    '--layout-features=*', f'--output-file={ROOT}/fonts/{out}.woff2'], check=True)
print(len(chars), 'chars')
