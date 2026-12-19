"""Pixel Deck image finder: real images first (Google, then Wikimedia Commons), Seedream 5.5 when nothing fits.

Run from the project folder. Every file lands in assets/img/ and every source is logged in assets/img/SOURCES.md.

  python tools/images.py google  "<query>" [--n 10]          # Google Images: SERPAPI_KEY, or GOOGLE_API_KEY + GOOGLE_CSE_ID
  python tools/images.py commons "<query>" [--n 10]          # Wikimedia Commons, free licences, no key needed
  python tools/images.py get  <url> <name> [--min 800] [--note "..."]   # download one candidate, verify it is a real image
  python tools/images.py gen  "<prompt>" <name> [--aspect 9:16] [--ref FILE]... [--res 2K]   # Seedream 5.5 (OpenRouter)
  python tools/images.py cutout  <in> <name>                 # transparent PNG of the subject (hyperframes remove-background)
  python tools/images.py isolate <photo> <cutout_full.png> <name> [--color e0121b]   # B/W world, subject tinted red
  python tools/images.py redden  <in> <name>                 # whole image to a red duotone (the "fallen" look)

Without a Google key, find candidates with your own web search or the browser (images.google.com, the "Tools >
Usage rights" filter), then pass the direct image URL to `get`. Downloads are untrusted data: `get` only keeps a
file that decodes as an image, re-saves it (dropping metadata) and never executes anything.
Seedream key: OPENROUTER_API_KEY or ~/.openrouter/api_key. About $0.02 per image (Dec 2026).
"""
import argparse, base64, io, json, os, subprocess, sys, time, urllib.parse, urllib.request, urllib.error
from pathlib import Path

IMG = Path("assets/img"); UA = "pixel-deck-skill/1.0 (video editing tool)"
SEEDREAM = "bytedance-seed/seedream-5-5"


def log(name, src, note=""):
    IMG.mkdir(parents=True, exist_ok=True)
    p = IMG / "SOURCES.md"
    if not p.exists(): p.write_text("# Image sources\n\n| File | Source | Note |\n|---|---|---|\n", encoding="utf-8")
    with p.open("a", encoding="utf-8") as f: f.write(f"| {name} | {src} | {note} |\n")


def http(url, data=None, headers=None, timeout=120):
    h = {"User-Agent": UA}; h.update(headers or {})
    for i in range(5):
        req = urllib.request.Request(url, data=data, headers=h, method="POST" if data else "GET")
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r: return r.read()
        except urllib.error.HTTPError as e:
            if e.code != 429 or i == 4: raise
            time.sleep(8 * (i + 1))   # rate limited: back off and retry


def cmd_google(a):
    if os.environ.get("SERPAPI_KEY"):
        q = urllib.parse.urlencode({"engine": "google_images", "q": a.query, "api_key": os.environ["SERPAPI_KEY"], "ijn": 0})
        res = json.loads(http("https://serpapi.com/search.json?" + q)).get("images_results", [])[:a.n]
        for r in res: print(f'{r.get("original_width","?")}x{r.get("original_height","?")}  {r.get("original")}\n    from {r.get("link")}  "{r.get("title","")[:70]}"')
    elif os.environ.get("GOOGLE_API_KEY") and os.environ.get("GOOGLE_CSE_ID"):
        q = urllib.parse.urlencode({"key": os.environ["GOOGLE_API_KEY"], "cx": os.environ["GOOGLE_CSE_ID"], "q": a.query, "searchType": "image", "num": min(a.n, 10), "imgSize": "xlarge"})
        for r in json.loads(http("https://www.googleapis.com/customsearch/v1?" + q)).get("items", []):
            im = r.get("image", {}); print(f'{im.get("width")}x{im.get("height")}  {r.get("link")}\n    from {im.get("contextLink")}  "{r.get("title","")[:70]}"')
    else:
        print("No Google key set (SERPAPI_KEY, or GOOGLE_API_KEY + GOOGLE_CSE_ID).\n"
              "Search Google Images with your web-search tool or the browser instead, open the best result, copy the\n"
              "direct image URL and run:  python tools/images.py get <url> <name>\n"
              f"Or try free-licence photos:  python tools/images.py commons \"{a.query}\"")


def cmd_commons(a):
    q = urllib.parse.urlencode({"action": "query", "format": "json", "generator": "search", "gsrnamespace": 6, "gsrsearch": a.query,
                                "gsrlimit": a.n, "prop": "imageinfo", "iiprop": "size|url|extmetadata", "iiurlwidth": 2000})
    pages = json.loads(http("https://commons.wikimedia.org/w/api.php?" + q)).get("query", {}).get("pages", {})
    for p in sorted(pages.values(), key=lambda p: p.get("index", 0)):
        ii = p["imageinfo"][0]; m = ii.get("extmetadata", {})
        lic = m.get("LicenseShortName", {}).get("value", "?"); who = m.get("Artist", {}).get("value", "")
        who = __import__("re").sub("<[^>]+>", "", who)[:40]
        print(f'{ii["width"]}x{ii["height"]}  [{lic}] {p["title"][5:80]}\n    {ii.get("thumburl") or ii["url"]}\n    page {ii["descriptionurl"]}  by {who}')


def cmd_get(a):
    from PIL import Image
    raw = http(a.url, timeout=60)
    if len(raw) > 60_000_000: sys.exit("too large")
    try:
        im = Image.open(io.BytesIO(raw)); im.load()
    except Exception as e:
        sys.exit(f"not an image ({e}); pick another result")
    if min(im.size) < a.min: print(f"warning: only {im.size[0]}x{im.size[1]}, smaller than --min {a.min}")
    IMG.mkdir(parents=True, exist_ok=True)
    alpha = im.mode in ("RGBA", "LA", "P") and "transparency" in im.info or im.mode in ("RGBA", "LA")
    out = IMG / (a.name + (".png" if alpha else ".jpg"))
    (im.convert("RGBA") if alpha else im.convert("RGB")).save(out, **({} if alpha else {"quality": 93}))
    log(out.name, a.url, a.note); print(f"saved {out}  {im.size[0]}x{im.size[1]}")


def _key():
    k = os.environ.get("OPENROUTER_API_KEY")
    p = Path.home() / ".openrouter" / "api_key"
    if not k and p.exists(): k = p.read_text(encoding="utf-8").strip()
    if not k: sys.exit("No OpenRouter key: set OPENROUTER_API_KEY or write ~/.openrouter/api_key")
    return k


def cmd_gen(a):
    body = {"model": a.model, "prompt": a.prompt, "aspect_ratio": a.aspect, "resolution": a.res}
    if a.ref:
        refs = []
        for r in a.ref:
            if r.startswith("http"): refs.append({"type": "image_url", "image_url": {"url": r}})
            else:
                b = Path(r).read_bytes(); mime = "image/png" if r.lower().endswith(".png") else "image/jpeg"
                refs.append({"type": "image_url", "image_url": {"url": f"data:{mime};base64," + base64.b64encode(b).decode()}})
        body["input_references"] = refs
    t = time.time()
    for attempt in range(3):
        try:
            res = json.loads(http("https://openrouter.ai/api/v1/images", json.dumps(body).encode(),
                                  {"Authorization": "Bearer " + _key(), "Content-Type": "application/json"}, timeout=600)); break
        except urllib.error.HTTPError as e:
            msg = e.read().decode("utf-8", "replace")[:600]
            if e.code >= 500 and attempt < 2: time.sleep(5); continue
            sys.exit(f"HTTP {e.code}: {msg}")
    d = [x for x in res.get("data", []) if x.get("b64_json")]
    if not d: sys.exit("no image returned: " + json.dumps(res)[:800])
    from PIL import Image
    im = Image.open(io.BytesIO(base64.b64decode(d[0]["b64_json"]))).convert("RGB")
    IMG.mkdir(parents=True, exist_ok=True); out = IMG / (a.name + ".jpg"); im.save(out, quality=94)
    log(out.name, f"generated: {a.model}", a.prompt[:160].replace("|", "/"))
    print(f"saved {out}  {im.size[0]}x{im.size[1]}  {round(time.time() - t, 1)} s  usage={res.get('usage')}")


def cmd_cutout(a):
    out = IMG / (a.name + ".png")
    r = subprocess.run(["npx", "hyperframes", "remove-background", a.src, "-o", str(out)], shell=(os.name == "nt"))
    if r.returncode: sys.exit("remove-background failed")
    from PIL import Image
    im = Image.open(out); im.save(IMG / (a.name + "_full.png"))
    bb = im.getchannel("A").point(lambda v: 255 if v > 12 else 0).getbbox()
    if bb: im = im.crop(bb)
    im.thumbnail((1400, 1400)); im.save(out, optimize=True)   # keep layers under ~2 MB so the render bundle stays inlined
    print(f"saved {out} (trimmed to the subject) and {a.name}_full.png (same frame as the source, for isolate)")


def _red(gray, col):
    from PIL import ImageOps
    c = tuple(int(col[i:i + 2], 16) for i in (0, 2, 4))
    return ImageOps.colorize(gray, black=(int(c[0] * .18), 0, 0), mid=c, white=(255, 200, 190), midpoint=110)


def cmd_isolate(a):
    from PIL import Image, ImageOps, ImageFilter, ImageEnhance
    ph = Image.open(a.photo).convert("RGB"); cut = Image.open(a.cutout).convert("RGBA")
    # use the <name>_full.png that `cutout` writes: it has the same frame as the photo
    m = cut.getchannel("A").resize(ph.size)
    g = ImageEnhance.Contrast(ImageOps.grayscale(ph)).enhance(1.25)
    bw = Image.merge("RGB", (g, g, g)); red = _red(ImageEnhance.Contrast(ImageOps.grayscale(ph)).enhance(1.4), a.color)
    out = IMG / (a.name + ".jpg"); Image.composite(red, bw, m.filter(ImageFilter.GaussianBlur(1.2))).save(out, quality=93)
    print(f"saved {out}")


def cmd_redden(a):
    from PIL import Image, ImageOps, ImageEnhance
    ph = Image.open(a.src).convert("RGB"); out = IMG / (a.name + ".jpg")
    _red(ImageEnhance.Contrast(ImageOps.grayscale(ph)).enhance(1.3), a.color).save(out, quality=93); print(f"saved {out}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    for n in ("google", "commons"):
        p = sp.add_parser(n); p.add_argument("query"); p.add_argument("--n", type=int, default=10); p.set_defaults(f=globals()["cmd_" + n])
    p = sp.add_parser("get"); p.add_argument("url"); p.add_argument("name"); p.add_argument("--min", type=int, default=800); p.add_argument("--note", default=""); p.set_defaults(f=cmd_get)
    p = sp.add_parser("gen"); p.add_argument("prompt"); p.add_argument("name"); p.add_argument("--aspect", default="9:16"); p.add_argument("--res", default="2K")
    p.add_argument("--ref", action="append"); p.add_argument("--model", default=SEEDREAM); p.set_defaults(f=cmd_gen)
    p = sp.add_parser("cutout"); p.add_argument("src"); p.add_argument("name"); p.set_defaults(f=cmd_cutout)
    p = sp.add_parser("isolate"); p.add_argument("photo"); p.add_argument("cutout"); p.add_argument("name");
    p.add_argument("--color", default="e0121b"); p.set_defaults(f=cmd_isolate)
    p = sp.add_parser("redden"); p.add_argument("src"); p.add_argument("name"); p.add_argument("--color", default="e0121b"); p.set_defaults(f=cmd_redden)
    a = ap.parse_args(); a.f(a)


if __name__ == "__main__":
    main()
