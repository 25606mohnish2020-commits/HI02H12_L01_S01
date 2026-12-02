"""[chip-grey] (asked 2026-12-02) — a disabled speaker chip is SOLID grey and white on every page; a live one is its blue as before.
usage: python -I -X utf8 chip_grey_check.py <index.html> <outdir> [cover,T0,T0B,...]   (default: the cover + every page with a chip + L1/L2)
       (over HTTP: python -I -X utf8 http_run.py chip_grey_check.py <index.html> <outdir>)
cover: from the load until the play button is ready the chip is off (.sg-vo-off) = solid grey; once ready it is live (no grey filter,
   opacity 1, its blue in the pixels); a tap on it starts the welcome and, while that sounds, it is .vo-disabled = solid grey; after,
   blue again.
every page with the 🔊 chip (T0, T0B, T1, T1B, T1C: the card's chip; T2-G3: the scene's; G4, P1, P2: the header chip): mounted
   straight (as the dev nav would) and sampled in EVERY frame for SECS s: wherever the chip is .vo-disabled (and no animation of its
   own is running) its computed opacity is 1 and its filter grayscale(1) brightness(1.2); wherever it is live, no grey filter; a
   screenshot of it while disabled: the face a neutral grey (R = G = B within 6, 100..175), the rim and the speaker white; while live
   (when the page lets it go live inside SECS): the face blue.
L1 / L2: the bar's chip stays unseen (computed opacity 0 in every frame), as before.
Exit code 1 on any FAIL.
"""
import sys, pathlib, io
from playwright.sync_api import sync_playwright
from PIL import Image

html = pathlib.Path(sys.argv[1]).resolve() if not str(sys.argv[1]).startswith("http") else None
out = pathlib.Path(sys.argv[2]).resolve(); out.mkdir(parents=True, exist_ok=True)
ONLY = set(sys.argv[3].split(",")) if len(sys.argv) > 3 else None
URL = html.as_uri() if html else sys.argv[1]
SECS = 14
fails = []
def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (f" — {detail}" if detail != "" else ""))
    if not ok: fails.append(name)
want = lambda k: ONLY is None or k in ONLY

LEAVE = """() => { const sg = document.getElementById('startGate'); if (sg) sg.classList.add('hidden');
  document.body.classList.remove('is-start'); document.body.classList.add('loaded');
  const bl = document.getElementById('bootLoader'); if (bl) bl.remove(); }"""
GOTO = """(id) => { mountSlide(CARD.slides.findIndex(s => s.id === id)); return performance.now(); }"""
# the page's chip, every frame
SAMPLER = """(sel) => { window._g = []; const step = () => { const c = document.querySelector(sel);
  if (c) { const cs = getComputedStyle(c), r = c.getBoundingClientRect();
    window._g.push({ t: performance.now(), slide: CARD.slides[state.idx] ? CARD.slides[state.idx].id : null, dis: c.classList.contains('vo-disabled'),
      off: c.classList.contains('sg-vo-off'), op: +cs.opacity, flt: cs.filter, pe: cs.pointerEvents, anim: c.getAnimations().length,
      vis: r.width > 0 && r.height > 0 && cs.display !== 'none' && cs.visibility !== 'hidden' }); }
  window._gRaf = requestAnimationFrame(step); }; window._gRaf = requestAnimationFrame(step); }"""
STOP = "() => { cancelAnimationFrame(window._gRaf); return window._g; }"
BOX = """(sel) => { const c = document.querySelector(sel); if (!c) return null; const r = c.getBoundingClientRect(); return [r.left, r.top, r.width, r.height]; }"""

def shot(pg, sel, name):
    """the chip's pixels: face (left of the speaker, inside the disc), rim (the white ring at the left), speaker (its body)"""
    x, y, w, h = pg.evaluate(BOX, sel)
    im = Image.open(io.BytesIO(pg.screenshot(clip={"x": x, "y": y, "width": w, "height": h}))).convert("RGB")
    im.save(out / f"{name}.png")
    W, H = im.size; px = lambda fx, fy: im.getpixel((min(W - 1, int(fx * W)), min(H - 1, int(fy * H))))
    return {"face": px(14 / 62, 26 / 60), "rim": px(6 / 62, 26 / 60), "spk": px(24 / 62, 26 / 60)}
grey = lambda p: max(p) - min(p) <= 6 and 100 <= p[0] <= 175
white = lambda p: min(p) >= 235
blue = lambda p: p[2] >= p[0] + 80

def frames_ok(fr):
    """disabled + still -> solid grey; live -> no grey filter"""
    bad_dis = [(round(f["t"]), f["op"], f["flt"]) for f in fr if f["vis"] and f["dis"] and not f["anim"] and not (f["op"] == 1 and f["flt"].startswith("grayscale(1)"))]
    bad_live = [(round(f["t"]), f["op"], f["flt"]) for f in fr if f["vis"] and not f["dis"] and not f["off"] and "grayscale" in f["flt"]]
    return bad_dis, bad_live

with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", args=["--autoplay-policy=no-user-gesture-required", "--mute-audio", "--allow-file-access-from-files"])
    # ---------------------------------------------------------------- the cover
    if want("cover"):
        pg = b.new_page(viewport={"width": 1333, "height": 750}); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(URL); pg.wait_for_function("!!document.getElementById('sgVo')", timeout=20000)
        pg.evaluate(SAMPLER, "#sgVo")
        pg.wait_for_function("document.getElementById('sgVo').classList.contains('sg-vo-off') && getComputedStyle(document.getElementById('sgVo')).opacity === '1' && document.getElementById('sgVo').getBoundingClientRect().width > 0", timeout=20000, polling=20)
        pg.wait_for_timeout(300); s_off = shot(pg, "#sgVo", "cover_off")
        pg.wait_for_function("document.getElementById('sgBtn').classList.contains('ready') && !document.getElementById('sgVo').classList.contains('sg-vo-off') && !isPlaying", timeout=60000, polling=20)
        pg.wait_for_timeout(400); s_live = shot(pg, "#sgVo", "cover_live")
        pg.click("#sgVo"); pg.wait_for_function("isPlaying && document.getElementById('sgVo').classList.contains('vo-disabled')", timeout=5000, polling=20)
        pg.wait_for_timeout(500); s_dis = shot(pg, "#sgVo", "cover_disabled")
        pg.wait_for_function("!isPlaying && !document.getElementById('sgVo').classList.contains('vo-disabled')", timeout=30000, polling=50)
        pg.wait_for_timeout(300); s_back = shot(pg, "#sgVo", "cover_back")
        fr = pg.evaluate(STOP); bad_dis, bad_live = frames_ok(fr)
        bad_off = [(round(f["t"]), f["op"], f["flt"]) for f in fr if f["vis"] and f["off"] and not f["anim"] and not (f["op"] == 1 and f["flt"].startswith("grayscale(1)"))]
        check(f"cover: while off (before the play button is ready) and while its own line sounds the chip is solid grey in every still frame ({len(fr)} frames)",
              not bad_off and not bad_dis and any(f["off"] for f in fr) and any(f["dis"] and not f["off"] for f in fr), (bad_off[:4], bad_dis[:4]))
        check("cover: live, no grey filter in any frame", not bad_live, bad_live[:4])
        check("cover: pixels — off: grey face, white rim + speaker; live: blue face; tapped (its line sounding): grey + white; after: blue",
              grey(s_off["face"]) and white(s_off["rim"]) and white(s_off["spk"]) and blue(s_live["face"]) and white(s_live["rim"])
              and grey(s_dis["face"]) and white(s_dis["rim"]) and white(s_dis["spk"]) and blue(s_back["face"]), (s_off, s_live, s_dis, s_back))
        check("cover: no page error", not errs, errs[:3])
        pg.close()
    # ---------------------------------------------------------------- the pages
    pages = [(k, ".tut-audio") for k in ("T0", "T0B", "T1", "T1B", "T1C", "T2", "T3", "T4", "G1", "G2", "G3")] + [(k, "#audioChip") for k in ("G4", "P1", "P2")]
    for PAGE, SEL in pages:
        if not want(PAGE): continue
        pg = b.new_page(viewport={"width": 1333, "height": 750}); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(URL); pg.wait_for_timeout(1500); pg.evaluate(LEAVE); pg.evaluate("_ac()")
        t0 = pg.evaluate(GOTO, PAGE); pg.evaluate(SAMPLER, SEL)
        s_dis = s_live = None; t_end = t0 + SECS * 1000
        while pg.evaluate("performance.now()") < t_end and (s_dis is None or s_live is None):
            st = pg.evaluate(f"""(() => {{ const c = document.querySelector('{SEL}'); if (!c) return null; const cs = getComputedStyle(c), r = c.getBoundingClientRect();
              return [c.classList.contains('vo-disabled'), c.getAnimations().length, r.width > 0 && cs.display !== 'none' && cs.visibility !== 'hidden' && +cs.opacity > 0]; }})()""")
            if st and st[2] and not st[1]:
                if st[0] and s_dis is None: pg.wait_for_timeout(120); s_dis = shot(pg, SEL, f"{PAGE}_disabled")
                elif not st[0] and s_live is None: pg.wait_for_timeout(120); s_live = shot(pg, SEL, f"{PAGE}_live")
            pg.wait_for_timeout(150)
        rest = t_end - pg.evaluate("performance.now()")
        if rest > 0: pg.wait_for_timeout(rest)
        fr = [f for f in pg.evaluate(STOP) if f["slide"] == PAGE]; bad_dis, bad_live = frames_ok(fr)
        nd = sum(1 for f in fr if f["vis"] and f["dis"]); nl = sum(1 for f in fr if f["vis"] and not f["dis"])
        check(f"{PAGE}: every frame the chip is disabled it is solid grey (opacity 1, grayscale(1) brightness(1.2)); live frames carry no grey ({nd} disabled / {nl} live frames)",
              nd > 30 and not bad_dis and not bad_live, (bad_dis[:4], bad_live[:4]))
        check(f"{PAGE}: pixels while disabled — the face neutral grey, the rim and the speaker white" + ("; while live — the face blue" if s_live else " (not live inside the window)"),
              s_dis is not None and grey(s_dis["face"]) and white(s_dis["rim"]) and white(s_dis["spk"]) and (s_live is None or (blue(s_live["face"]) and white(s_live["rim"]))),
              (s_dis, s_live))
        check(f"{PAGE}: no page error", not errs, errs[:3])
        pg.close()
    # ---------------------------------------------------------------- L1 / L2: the bar's chip stays unseen
    for PAGE in ("L1", "L2"):
        if not want(PAGE): continue
        pg = b.new_page(viewport={"width": 1333, "height": 750}); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(URL); pg.wait_for_timeout(1500); pg.evaluate(LEAVE); pg.evaluate("_ac()")
        t0 = pg.evaluate(GOTO, PAGE); pg.evaluate(SAMPLER, ".tut-audio"); pg.wait_for_timeout(6000)
        fr = [f for f in pg.evaluate(STOP) if f["slide"] == PAGE]
        shown = [(round(f["t"] - t0), f["op"]) for f in fr if f["vis"] and f["op"] > 0]
        check(f"{PAGE}: the bar's chip stays unseen (opacity 0 in all {len(fr)} frames), as before", len(fr) > 30 and not shown, shown[:4])
        check(f"{PAGE}: no page error", not errs, errs[:3])
        pg.close()
    b.close()
print(f"\n{'ALL PASS' if not fails else str(len(fails)) + ' FAIL'}")
sys.exit(1 if fails else 0)
