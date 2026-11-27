"""[play-wait] / [no-translate] (2026-11-27) Verify the title page's two asks.
usage: python -I -X utf8 play_wait_check.py <index.html> <outdir>          (over HTTP: http_run.py play_wait_check.py <index.html> <outdir>)
[no-translate] the served index.html (its bytes, before any script): <html lang="hi" translate="no"> and <meta name="google"
   content="notranslate"> in the head; lang still "hi"; in the page: the same attribute / meta, read from the DOM.
[play-wait] 1333x750, autoplay allowed, muted:
 A. the cover as before: the welcome plays, then the play button comes (.ready) and breathes (sgBtnPulse 1.4 s infinite), gold
    (btn-play.svg), tappable (elementFromPoint at its centre = the button), not .sg-wait; the grey art already loaded (its ::after layer).
 B. a tap on the speaker chip: the welcome replays (vo_landing, isPlaying) and AT ONCE (the same task) the button holds (.sg-wait,
    disabled): computed animation none, background btn-play-waiting.svg, pointer-events none, no scale (transform = translateX(-50%) only,
    constant over 1 s), the painted disc grey and white (shot: no gold pixels, grey + white ones), not under the finger (elementFromPoint
    at its centre is not the button); a real tap there and a programmatic click() launch nothing: the cover stays, the line goes on.
 C. at the line's natural end (a.ended): the hold goes in the same mutation (within 60 ms of isPlaying going false): gold again,
    tappable, sgBtnPulse 1.4 s infinite ease-in-out restarted (its animation's currentTime < 400 ms right after), its scale moving
    1 -> 1.04 again; never held without a line before or after.
 D. the bird's tap (= the chip's) holds it the same way; stopAudio() (any end of the line) frees it at once.
 E. a tap on the play button opens the lesson as before (the gate, then page 1): no hold ever on it through the gate's lines.
 F. no page errors.
"""
import sys, pathlib, time, re, urllib.request
from playwright.sync_api import sync_playwright

html = pathlib.Path(sys.argv[1]).resolve(); out = pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
fails = []
def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (f" — {detail}" if detail != "" else ""))
    if not ok: fails.append(name)
def until(pg, js, ms, step=50):
    t = time.time()
    while (time.time() - t) * 1000 < ms:
        if pg.evaluate(js): return True
        pg.wait_for_timeout(step)
    return False

# a recorder: every change of the button's hold and of isPlaying (performance.now(), synchronously in observers)
REC = """() => { const b = document.getElementById('sgBtn'); window.__pw = [];
  const note = (why) => { const a = (typeof currentAudio !== 'undefined') ? currentAudio : null;
    window.__pw.push({ t: performance.now(), why, wait: b.classList.contains('sg-wait'), dis: b.disabled, playing: isPlaying,
      src: a ? a.src.split('/').pop().split('?')[0] : null, ended: a ? a.ended : null, start: document.body.classList.contains('is-start') }); };
  new MutationObserver(() => note('btn')).observe(b, { attributes: true, attributeFilter: ['class', 'disabled'] });
  new MutationObserver(() => note('body')).observe(document.body, { attributes: true, attributeFilter: ['class'] }); }"""
STATE = """() => { const b = document.getElementById('sgBtn'), c = getComputedStyle(b), r = b.getBoundingClientRect();
  const a = (typeof currentAudio !== 'undefined') ? currentAudio : null, cx = r.left + r.width / 2, cy = r.top + r.height / 2;
  const hit = document.elementFromPoint(cx, cy), an = b.getAnimations().find(x => x.animationName === 'sgBtnPulse');
  return { ready: b.classList.contains('ready'), breathe: b.classList.contains('sg-breathe'), wait: b.classList.contains('sg-wait'), dis: b.disabled,
    anim: [c.animationName, c.animationDuration, c.animationIterationCount, c.animationTimingFunction], bg: c.backgroundImage.split('/').pop().replace(/["')]/g, ''),
    pe: c.pointerEvents, tf: c.transform, hitBtn: hit === b, cx, cy, box: [r.left, r.top, r.width, r.height], pulseT: an ? an.currentTime : null,
    after: getComputedStyle(b, '::after').backgroundImage.split('/').pop().replace(/["')]/g, ''),
    playing: isPlaying, src: a ? a.src.split('/').pop().split('?')[0] : null, aTime: a ? a.currentTime : null, ended: a ? a.ended : null,
    cover: !document.getElementById('startGate').classList.contains('hidden'), start: document.body.classList.contains('is-start') }; }"""
# resource timing: which of the two arts the page has fetched (file:// pages get no entries in Chrome: then null)
ARTS_LOADED = """() => { if (location.protocol === 'file:') return null; const n = performance.getEntriesByType('resource').map(e => e.name);
  return [n.some(u => /btn-play\\.svg/.test(u)), n.some(u => /btn-play-waiting\\.svg/.test(u))]; }"""

def scale_of(tf):
    m = re.match(r"matrix\(([-\d.e]+), ([-\d.e]+)", tf or "")
    return float(m.group(1)) if m else None

def colours(png):
    """inside the disc's face only (the art's 116-unit canvas: the face r 39.5 at (58, 57); the shot has 6 px of margin round the box)"""
    from PIL import Image
    im = Image.open(png).convert("RGB"); w, h = im.size; bw = w - 12
    cx, cy, rr = 6 + bw * 58 / 116, 6 + bw * 57 / 116, bw * 36 / 116
    px = [im.getpixel((x, y)) for y in range(h) for x in range(w) if (x - cx) ** 2 + (y - cy) ** 2 <= rr * rr]
    gold = sum(1 for r, g, b in px if r > 200 and 140 < g < 225 and b < 90)
    navy = sum(1 for r, g, b in px if b > 100 and r < 60)
    grey = sum(1 for r, g, b in px if abs(r - g) < 12 and abs(g - b) < 14 and 110 < r < 245)
    return gold, grey, navy, len(px)

with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", args=["--autoplay-policy=no-user-gesture-required", "--mute-audio"])
    pg = b.new_page(viewport={"width": 1333, "height": 750}); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(html.as_uri())
    # ---- [no-translate] ----
    raw = pg.evaluate("() => fetch(location.href).then(r => r.text()).catch(() => null)")
    if raw is None: raw = html.read_text(encoding="utf-8")
    head = raw[:raw.find("</head>")]
    check("[no-translate] the served page: <html lang=\"hi\" translate=\"no\"> and <meta name=\"google\" content=\"notranslate\"> in its head",
          '<html lang="hi" translate="no">' in raw[:200] and '<meta name="google" content="notranslate">' in head, raw[:120].replace("\n", " "))
    dom = pg.evaluate("""() => [document.documentElement.getAttribute('lang'), document.documentElement.getAttribute('translate'), document.documentElement.translate,
                             (document.querySelector('meta[name=google]') || {}).content || null]""")
    check("[no-translate] in the page: lang hi, translate=no (the root's translate property false), the google notranslate meta", dom == ["hi", "no", False, "notranslate"], dom)
    pg.evaluate(REC)
    # ---- A ----
    ok = until(pg, "document.getElementById('sgBtn').classList.contains('sg-breathe')", 60000)
    pg.wait_for_timeout(600); s0 = pg.evaluate(STATE)
    check("A. the play button comes after the welcome and breathes as before: sgBtnPulse 1.4s infinite, gold (btn-play.svg), tappable, not held",
          ok and s0["ready"] and s0["anim"][:3] == ["sgBtnPulse", "1.4s", "infinite"] and s0["bg"] == "btn-play.svg" and s0["pe"] == "auto" and s0["hitBtn"] and not s0["wait"] and not s0["dis"],
          {k: s0[k] for k in ("anim", "bg", "pe", "hitBtn", "wait", "dis")})
    arts = pg.evaluate(ARTS_LOADED)
    check("A. ...the grey art is already in the page: its unseen ::after layer" + (" (over file:// Chrome records no resource timing: the layer only)" if arts is None else ", fetched with the gold one"),
          s0["after"] == "btn-play-waiting.svg" and (arts is None or (arts[0] and arts[1])), (s0["after"], arts))
    held_early = [r for r in pg.evaluate("window.__pw") if r["wait"]]
    check("A. ...never held through the first welcome", not held_early, held_early[:2])
    pg.screenshot(path=str(out / "pw_A_gold.png"), clip={"x": s0["box"][0] - 6, "y": s0["box"][1] - 6, "width": s0["box"][2] + 12, "height": s0["box"][3] + 12})
    def box_shot(name, s):
        pg.screenshot(path=str(out / name), clip={"x": s["box"][0] - 6, "y": s["box"][1] - 6, "width": s["box"][2] + 12, "height": s["box"][3] + 12})
    def held_checks(tag, s, still=True):
        check(f"{tag} ...the welcome replays (vo_landing sounding)", s["playing"] and s["src"] == "vo_landing.ogg", (s["playing"], s["src"]))
        check(f"{tag} ...and the play button holds: .sg-wait + disabled, grey and white (btn-play-waiting.svg), no animation, pointer-events none, not under the finger",
              s["wait"] and s["dis"] and s["bg"] == "btn-play-waiting.svg" and s["anim"][0] == "none" and s["pe"] == "none" and not s["hitBtn"],
              {k: s[k] for k in ("wait", "dis", "bg", "anim", "pe", "hitBtn")})
        if still:
            tfs = []
            for _ in range(10): tfs.append(pg.evaluate("getComputedStyle(document.getElementById('sgBtn')).transform")); pg.wait_for_timeout(100)
            sc = [scale_of(t) for t in tfs]
            check(f"{tag} ...standing still: scale exactly 1 (translateX(-50%) only) through 1 s", all(v is not None and abs(v - 1) < 1e-6 for v in sc) and len(set(tfs)) == 1, sorted(set(tfs)))
    def released_checks(tag, natural):
        if natural: ok = until(pg, "!isPlaying", 30000, 20)
        else: pg.evaluate("stopAudio()"); ok = True
        pg.wait_for_timeout(5); s = pg.evaluate(STATE); recs = pg.evaluate("window.__pw")
        off_play = next((r["t"] for r in recs if not r["playing"] and r["why"] == "body"), None)
        off_wait = next((r["t"] for r in recs if not r["wait"] and r["why"] == "btn" and r["t"] >= (off_play or 0)), None)
        if natural: check(f"{tag} the line ends by itself (the clip ended)", ok and s["ended"] is True and not s["playing"], (s["ended"], s["playing"]))
        check(f"{tag} ...the hold goes with the line (within 60 ms of it going off)", off_play is not None and off_wait is not None and 0 <= off_wait - off_play <= 60,
              (off_play and round(off_play), off_wait and round(off_wait)))
        check(f"{tag} ...gold again (btn-play.svg), tappable, not disabled, sgBtnPulse 1.4s infinite ease-in-out (the same rule) restarted",
              s["bg"] == "btn-play.svg" and s["pe"] == "auto" and s["hitBtn"] and not s["dis"] and not s["wait"]
              and s["anim"] == ["sgBtnPulse", "1.4s", "infinite", "ease-in-out"] and s["pulseT"] is not None and s["pulseT"] < 400,
              {k: s[k] for k in ("bg", "pe", "hitBtn", "dis", "anim", "pulseT")})
        return s
    def breathing(tag):
        sc2 = []
        for _ in range(16): sc2.append(scale_of(pg.evaluate("getComputedStyle(document.getElementById('sgBtn')).transform"))); pg.wait_for_timeout(100)
        check(f"{tag} ...and breathing again: its scale moves 1 -> 1.04", max(sc2) > 1.03 and min(sc2) < 1.01, (round(min(sc2), 4), round(max(sc2), 4)))
    pg.evaluate("window.__voClick = 0; window.__pdLine = null; document.getElementById('sgVo').addEventListener('click', () => window.__voClick++); window.addEventListener('pointerdown', () => { window.__pdLine = isPlaying; })")
    # ---- B: the chip as the cover's first gesture (the welcome autoplayed): the engine's once-only fallback replays it on pointerdown ----
    pg.evaluate("window.__pw = []")
    pg.click("#sgVo"); pg.wait_for_timeout(250); s1 = pg.evaluate(STATE)
    check("B. the chip tapped as the cover's first gesture: the line starts on its pointerdown (the engine's once-only fallback; a click may follow or not)", pg.evaluate("window.__pdLine") is True, pg.evaluate("[window.__pdLine, window.__voClick]"))
    held_checks("B.", s1)
    box_shot("pw_B_grey.png", s1)
    g0 = colours(out / "pw_A_gold.png"); g1 = colours(out / "pw_B_grey.png")
    check("B. ...painted grey: inside the disc no gold and no navy left (the gold shot: gold face, navy triangle), all grey",
          g0[0] > 0.6 * g0[3] and g0[2] > 0.05 * g0[3] and g1[0] == 0 and g1[2] == 0 and g1[1] > 0.97 * g1[3], {"gold shot (gold, grey, navy, n)": g0, "grey shot": g1})
    t_before = s1["aTime"]
    pg.mouse.click(s1["cx"], s1["cy"]); pg.wait_for_timeout(150)
    pg.evaluate("document.getElementById('sgBtn').click()"); pg.wait_for_timeout(350); s2 = pg.evaluate(STATE)
    check("B. ...a tap on it (and a click() from code) launches nothing: the cover stays, the line goes on, still held",
          s2["cover"] and s2["start"] and s2["playing"] and s2["src"] == "vo_landing.ogg" and s2["aTime"] > t_before and s2["wait"],
          ({k: s2[k] for k in ("cover", "start", "playing", "src", "aTime", "wait")}, pg.evaluate("window.__pw.map(r => [Math.round(r.t), r.why, r.wait, r.playing, r.src])")))
    s3 = released_checks("C.", natural=True)
    breathing("C.")
    recs = pg.evaluate("window.__pw")
    bad = [(round(r["t"]), r["why"]) for r in recs if r["wait"] and not r["playing"]]
    check("C. ...never held without its line (every recorded moment of the hold has the line on)", any(r["wait"] for r in recs) and not bad, bad[:3])
    box_shot("pw_C_gold_again.png", s3)
    # ---- B2: the chip again (now its click starts the line) ----
    pg.wait_for_timeout(300); pg.evaluate("window.__pw = []; window.__voClick = 0; window.__pdLine = null")
    pg.click("#sgVo"); pg.wait_for_timeout(250); s4 = pg.evaluate(STATE)
    check("B2. the chip tapped again: the line starts on its click (nothing at its pointerdown)", pg.evaluate("window.__pdLine") is False and pg.evaluate("window.__voClick") == 1, pg.evaluate("[window.__pdLine, window.__voClick]"))
    held_checks("B2.", s4, still=False)
    released_checks("B2.", natural=True)
    breathing("B2.")
    # ---- H: a press on the chip that plays nothing (the finger slides off before lifting): no hold ----
    pg.wait_for_timeout(300); pg.evaluate("window.__pw = []")
    r = pg.evaluate("(() => { const r = document.getElementById('sgVo').getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; })()")
    pg.mouse.move(r[0], r[1]); pg.mouse.down(); pg.mouse.move(r[0] + 260, r[1] - 330, steps=6); pg.mouse.up(); pg.wait_for_timeout(1800)
    sH = pg.evaluate(STATE); recs = pg.evaluate("window.__pw")
    check("H. a press on the chip that slides off (no line starts): no hold at all, the button breathing on",
          not sH["playing"] and not any(r["wait"] for r in recs) and not sH["wait"] and sH["anim"][0] == "sgBtnPulse" and sH["bg"] == "btn-play.svg", (sH["playing"], [r for r in recs if r["wait"]][:1]))
    # ---- D: the bird (= the chip) ----
    pg.wait_for_timeout(400); pg.evaluate("window.__pw = []")
    pg.click("#sgMascot", force=True); pg.wait_for_timeout(250); s5 = pg.evaluate(STATE)
    held_checks("D. a tap on the bird:", s5, still=False)
    released_checks("D. stopAudio() (any end of the line):", natural=False)
    # ---- E ----
    pg.wait_for_timeout(500); pg.evaluate("window.__pw = []")
    pg.click("#sgBtn", force=True)   # force: it breathes, so Playwright never calls it "stable" (smoke.py taps it the same way)
    ok = until(pg, "document.getElementById('startGate').classList.contains('hidden') && !document.body.classList.contains('is-start')", 20000)
    recs = pg.evaluate("window.__pw")
    check("E. a tap on the play button opens the lesson as before (the gate, then page 1)", ok and pg.evaluate("!!document.querySelector('#slideHost [data-slide], #slideHost > *')"), ok)
    check("E. ...the button never held through the gate's lines", not any(r["wait"] for r in recs), [r for r in recs if r["wait"]][:2])
    check("F. no page errors", not errs, errs[:3])
    b.close()
    # ---- G: a phone's way (autoplay blocked): the first tap (on the sky) plays the welcome, the button comes, then the chip ----
    b = p.chromium.launch(channel="chrome", args=["--mute-audio"])
    pg = b.new_page(viewport={"width": 1333, "height": 750}); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(html.as_uri()); pg.wait_for_timeout(3500); pg.evaluate(REC)
    pg.mouse.click(40, 40)
    ok = until(pg, "document.getElementById('sgBtn').classList.contains('sg-breathe')", 60000)
    pg.wait_for_timeout(600); pg.evaluate("window.__pw = []; window.__voClick = 0; document.getElementById('sgVo').addEventListener('click', () => window.__voClick++)")
    pg.click("#sgVo"); pg.wait_for_timeout(250); s6 = pg.evaluate(STATE)
    check("G. autoplay blocked: the first tap plays the welcome, the button comes and breathes; then the chip's click replays it", ok and pg.evaluate("window.__voClick") == 1, (ok, pg.evaluate("window.__voClick")))
    held_checks("G.", s6, still=False)
    released_checks("G.", natural=True)
    breathing("G.")
    check("G. no page errors", not errs, errs[:3])
    b.close()
print(f"\n{'ALL PASS' if not fails else str(len(fails)) + ' FAIL: ' + ', '.join(fails)}")
sys.exit(1 if fails else 0)
