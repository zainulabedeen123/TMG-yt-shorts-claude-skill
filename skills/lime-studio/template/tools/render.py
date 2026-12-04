"""Frame-exact renderer: Playwright + installed Chrome -> ffmpeg.
  python render.py engine/index.html out.mp4 [--dur 55.2] [--stills 2.2,7.8 --outdir stills]"""
import asyncio, argparse, subprocess, pathlib, sys
from playwright.async_api import async_playwright

ap = argparse.ArgumentParser()
ap.add_argument("html"); ap.add_argument("out")
ap.add_argument("--dur", type=float, default=55.2)
ap.add_argument("--fps", type=int, default=30)
ap.add_argument("--stills"); ap.add_argument("--outdir", default="stills")
a = ap.parse_args()

async def main():
    url = pathlib.Path(a.html).resolve().as_uri()
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="chrome", args=["--allow-file-access-from-files", "--disable-web-security"])
        pg = await b.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.on("console", lambda m: m.type == "error" and errs.append(m.text))
        await pg.goto(url); await pg.evaluate("L.init()")
        if errs: print("PAGE ERRORS:", errs, file=sys.stderr)
        if a.stills:
            od = pathlib.Path(a.outdir); od.mkdir(exist_ok=True)
            for t in [float(x) for x in a.stills.split(",")]:
                await pg.evaluate(f"L.seek({t})")
                await pg.screenshot(path=str(od / f"t{t:05.2f}.jpg"), type="jpeg", quality=88)
            print("stills ->", od, errs[:5]); await b.close(); return
        n = int(round(a.dur * a.fps))
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(a.fps), "-c:v", "mjpeg", "-i", "-",
                               "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "-r", str(a.fps), a.out], stdin=subprocess.PIPE)
        for i in range(n):
            await pg.evaluate(f"L.seek({i / a.fps})")
            ff.stdin.write(await pg.screenshot(type="jpeg", quality=95))
            if i % 150 == 0: print(f"{i}/{n}", flush=True)
        ff.stdin.close(); ff.wait(); await b.close()
        print("done", a.out, errs[:5])
asyncio.run(main())
