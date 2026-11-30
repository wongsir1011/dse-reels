"""Visual QA.
  python3 check.py scene 01_tuogu.html 2.0 7.5 12 19   → frames of one scene at times t (scene-relative)
  python3 check.py video final.mp4 1 12 24 36 48 60     → frames from a rendered video
Writes build/qa_*.png and a contact sheet build/qa_sheet.png (Read it to inspect)."""
import asyncio, os, subprocess, sys
from pathlib import Path
from PIL import Image
ROOT = Path(__file__).resolve().parent
OUT = ROOT / "build"; OUT.mkdir(exist_ok=True)

async def scene(file, times):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get("CHROME_PATH", "/usr/bin/google-chrome"))
        pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        pg.on("pageerror", lambda e: print("PAGE ERROR:", e))
        await pg.goto((ROOT / "scenes" / file).as_uri() + "?render=1")
        await pg.wait_for_function("window.__ready === true", timeout=20000)
        files = []
        for t in times:
            await pg.evaluate(f"renderAt({t})")
            f = OUT / f"qa_{t:06.2f}.png"; await pg.screenshot(path=str(f)); files.append(f)
        await b.close()
    return files

def video(file, times):
    files = []
    for t in times:
        f = OUT / f"qa_{t:06.2f}.png"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(t), "-i", str(ROOT / file), "-frames:v", "1", str(f)], check=True)
        files.append(f)
    return files

def sheet(files):
    ims = [Image.open(f).resize((270, 480)) for f in files]
    cols = min(8, len(ims)); rows = (len(ims) + cols - 1) // cols
    S = Image.new("RGB", (cols * 275, rows * 485), "white")
    for i, im in enumerate(ims): S.paste(im, ((i % cols) * 275, (i // cols) * 485))
    S.save(OUT / "qa_sheet.png"); print("→", OUT / "qa_sheet.png")

if __name__ == "__main__":
    for f in OUT.glob("qa_*.png"): f.unlink()
    mode, target, *ts = sys.argv[1:]
    ts = [float(x) for x in ts]
    sheet(asyncio.run(scene(target, ts)) if mode == "scene" else video(target, ts))
