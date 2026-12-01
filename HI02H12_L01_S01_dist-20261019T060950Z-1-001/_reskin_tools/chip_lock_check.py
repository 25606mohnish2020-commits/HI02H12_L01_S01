"""[chip-lock] + [bird-back] (asked 2026-12-01) — the two asks, page by page, in Chrome.
usage: python -I -X utf8 chip_lock_check.py <index.html> <outdir> [COVER,T0,T0B,T1,T1B,T1C,T2,T3,T4,G1,G2,G3,G4,P1,P2,MISC]   (default: all)
       (over HTTP: python -I -X utf8 http_run.py chip_lock_check.py <index.html> <outdir>)
Every page with a speaker chip, with a sampler on every frame (body.chip-lock, the shield, isPlaying + the clip, the chip's state, the
title-bar bird's image) and a probe counting the presses that reach the document (capture phase: where the cover's stars and every
document-level tap listener sit):
COVER: after the welcome (button ready, breathing) the chip as the FIRST gesture (the line starts on its pointerdown) -> the lock from that
   press on, the play button / the bird / a sky star / the card take no tap (nothing reaches the document, no star pops, the cover stays),
   the shield over the page; off in the frame the line ends; then the chip again (the line on its click) the same; after it a star pops.
T0 / T2-T4 / G1-G3 / G4 / P1 / P2 (one line): once the page's own lines are over, a real click on the live chip plays its line (T0 the last
   beat, T2-T4 the explanation, G1-G3 the instruction, G4-P2 the instruction) with the lock on in EVERY frame of it; taps there (T2-T4 the
   pulsing tile, G1-G3 a wrong and the right tile, G4-P2 the right pill, T0 आगे's place) do nothing and reach nothing, the line plays on;
   the lock is off in the first frame after the line; then the page answers a tap as before.
T0B / T1 / T1B / T1C (the chip's replay is several lines with gaps): the lock (and the chip greyed) in EVERY frame from the click to the
   end of the replay's last line, gaps included; a click on the chip in a gap starts nothing; off in the first frame after the last line.
G4 / P1 / P2 [prompt-hold] (asked next): the page's FIRST instruction holds the page the same way — a tap on the right and on a wrong
   pill during it reaches nothing (not answered, no attempt), it plays once and whole, the hold off in the first frame after it.
G4 / P1 / P2 [bird-back]: the bird's opening face is sw_head_talking.webp; each wrong tap -> the try-again face while its feedback line
   sounds (the 3rd: the hint face, hint 3) -> the opening face again in the first frame after that line (all three wrong taps); then the
   guided right tap finishes the page.
MISC: the idle repeats never lock (G4's 5 s repeat: a tap during it still answers); a press whose replay starts no line holds nothing; the dev
   bar (?dev=1) works during a lock and the page change drops it; a kept hold with 8 s of silence lets go.
"""
import sys, pathlib
from playwright.sync_api import sync_playwright

html = pathlib.Path(sys.argv[1]).resolve(); out = pathlib.Path(sys.argv[2]).resolve(); out.mkdir(parents=True, exist_ok=True)
ONLY = set(sys.argv[3].split(",")) if len(sys.argv) > 3 else None
URL = html.as_uri() if not str(sys.argv[1]).startswith("http") else sys.argv[1]
fails = []
def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (f" — {detail}" if detail != "" else ""))
    if not ok: fails.append(name)
want = lambda k: ONLY is None or k in ONLY

LEAVE = """() => { const sg = document.getElementById('startGate'); if (sg) sg.classList.add('hidden');
  document.body.classList.remove('is-start'); document.body.classList.add('loaded');
  const bl = document.getElementById('bootLoader'); if (bl) bl.remove(); }"""
HOOK = """(() => { window._plays = []; const P = HTMLMediaElement.prototype.play;
  HTMLMediaElement.prototype.play = function(){ try{ window._plays.push({ src: decodeURIComponent(String(this.currentSrc || this.src || '').split('/').pop().split('?')[0]), t: performance.now() }); }catch(e){} return P.apply(this, arguments); };
  window._doc = { pd: 0, ck: 0 };
  document.addEventListener('pointerdown', e => { if (!(e.target.closest && e.target.closest('#devNav'))) window._doc.pd++; }, true);
  document.addEventListener('click', e => { if (!(e.target.closest && e.target.closest('#devNav'))) window._doc.ck++; }, true); })()"""
SAMPLER = """() => { window._s = []; const vis = c => { if (!c) return false; const r = c.getBoundingClientRect(); return r.width > 0 && getComputedStyle(c).display !== 'none'; };
  const step = () => { const chips = [...document.querySelectorAll('.tut-audio, #audioChip, #sgVo')].filter(vis), sh = document.getElementById('chipLockShield'), a = currentAudio;
    window._s.push({ t: performance.now(), slide: document.body.classList.contains('is-start') ? 'COVER' : (CARD.slides[state.idx] ? CARD.slides[state.idx].id : null),
      lock: document.body.classList.contains('chip-lock'), sh: sh ? getComputedStyle(sh).display : 'none', playing: isPlaying,
      src: a ? decodeURIComponent(String(a.src).split('/').pop().split('?')[0]) : null,
      dis: chips.length > 0 && chips.every(c => c.classList.contains('vo-disabled') || c.disabled),
      bird: (document.getElementById('swBuddyImg') || {}).getAttribute ? document.getElementById('swBuddyImg').getAttribute('src').split('/').pop().split('?')[0] : null });
    requestAnimationFrame(step); }; requestAnimationFrame(step); }"""
GOTO = """(id) => { mountSlide(CARD.slides.findIndex(s => s.id === id)); return performance.now(); }"""
CENTRE = """(sel) => { const e = document.querySelector(sel); if(!e) return null; const r = e.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; }"""
NOW = "performance.now()"

def fresh(b, query=""):
    pg = b.new_page(viewport={"width": 1333, "height": 750}); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.add_init_script(HOOK); pg.goto(URL + query); pg.wait_for_timeout(1500); pg.evaluate(LEAVE); pg.evaluate("_ac()")
    return pg, errs
def tap(pg, xy): pg.mouse.move(*xy); pg.mouse.down(); pg.wait_for_timeout(40); pg.mouse.up()
def plays_since(pg, t): return [p["src"] for p in pg.evaluate("window._plays") if p["t"] >= t]
def samples(pg, t, page=None): return [x for x in pg.evaluate("window._s") if x["t"] >= t and (page is None or x["slide"] == page)]
def snap(pg):
    return pg.evaluate("""(() => { const sh = document.getElementById('chipLockShield'), w = innerWidth / 2, h = innerHeight / 2, e = document.elementFromPoint(w, h);
      return { lock: document.body.classList.contains('chip-lock'), sh: sh ? getComputedStyle(sh).display : 'none', top: e ? (e.id || e.className) : null, doc: Object.assign({}, window._doc),
               playing: isPlaying, src: currentAudio ? decodeURIComponent(currentAudio.src.split('/').pop()) : null, paused: currentAudio ? currentAudio.paused : null }; })()""")

def judge_single(pg, PAGE, tc, clip):
    """the lock in every frame of the chip's line, off in the first frame after it"""
    s = samples(pg, tc, PAGE)
    i0 = next((i for i, x in enumerate(s) if x["playing"] and x["src"] == clip), None)
    if i0 is None: check(f"{PAGE}: the chip's line ({clip}) was sampled", False); return
    i1 = next((i for i in range(i0, len(s)) if not (s[i]["playing"] and s[i]["src"] == clip)), None)
    during, after = s[i0:i1], s[i1:i1 + 1] if i1 is not None else []
    check(f"{PAGE}: while the chip's line ({clip}) sounds the page is locked in EVERY frame ({len(during)}): body.chip-lock, the shield shown, the chip greyed",
          len(during) > 20 and all(x["lock"] and x["sh"] == "block" and x["dis"] for x in during),
          [(round(x["t"] - tc), x["lock"], x["sh"], x["dis"]) for x in during if not (x["lock"] and x["sh"] == "block" and x["dis"])][:5])
    check(f"{PAGE}: the lock is off in the first frame after the line (no hold past it)", bool(after) and not after[0]["lock"] and after[0]["sh"] == "none", after)

def judge_chain(pg, PAGE, tc, clips):
    s = samples(pg, tc, PAGE)
    i0 = next((i for i, x in enumerate(s) if x["playing"] and x["src"] == clips[0]), None)
    last = [i for i, x in enumerate(s) if x["playing"] and x["src"] == clips[-1]]
    if i0 is None or not last: check(f"{PAGE}: the replay's lines were sampled", False, (i0, len(last))); return
    i1 = last[-1] + 1; during = s[i0:i1]; gaps = [x for x in during if not x["playing"]]
    heard = []
    for x in during:
        if x["playing"] and (not heard or heard[-1] != x["src"]): heard.append(x["src"])
    check(f"{PAGE}: the chip's replay = {clips}", heard == clips, heard)
    check(f"{PAGE}: from its first line to the end of its last the page is locked in EVERY frame ({len(during)}), the {len(gaps)} frames of the gaps between the lines included, the chip greyed throughout",
          len(gaps) > 5 and all(x["lock"] and x["sh"] == "block" and x["dis"] for x in during),
          [(round(x["t"] - tc), x["playing"], x["lock"], x["dis"]) for x in during if not (x["lock"] and x["dis"])][:5])
    after = s[i1:i1 + 1]
    check(f"{PAGE}: the lock is off in the first frame after the last line", bool(after) and not after[0]["lock"] and after[0]["sh"] == "none", after)

with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", args=["--autoplay-policy=no-user-gesture-required", "--mute-audio", "--allow-file-access-from-files"])
    # ---------------------------------------------------------------- COVER
    if want("COVER"):
        pg = b.new_page(viewport={"width": 1333, "height": 750}); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.add_init_script(HOOK); pg.goto(URL); pg.evaluate(SAMPLER)
        pg.wait_for_function("document.getElementById('sgBtn').classList.contains('ready') && document.getElementById('sgBtn').classList.contains('sg-breathe') && !isPlaying", timeout=60000, polling=50)
        pg.wait_for_timeout(600)
        STAR = """() => { const els = [...document.querySelectorAll('.sg-sky i:not(.popped)')].filter(e => { const r = e.getBoundingClientRect(); return r.width >= 2 && +getComputedStyle(e).opacity > .3 && r.top > 20 && r.top < innerHeight - 20; });
          const e = els[0]; if (!e) return null; e.dataset.ck = '1'; const r = e.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; }"""
        tc = pg.evaluate(NOW); d0 = pg.evaluate("Object.assign({}, window._doc)")
        x, y = pg.evaluate(CENTRE, "#sgVo"); pg.mouse.move(x, y); pg.mouse.down(); pg.wait_for_timeout(60)
        mid = snap(pg); pg.mouse.up(); pg.wait_for_timeout(250)
        check("COVER: the chip as the first gesture (the welcome on its pointerdown): locked before the finger lifts (body.chip-lock, the shield)",
              mid["lock"] and mid["sh"] == "block" and mid["playing"] and "vo_landing" in (mid["src"] or ""), mid)
        star = pg.evaluate(STAR); d1 = pg.evaluate("Object.assign({}, window._doc)")
        tap(pg, pg.evaluate(CENTRE, "#sgBtn")); pg.wait_for_timeout(150)
        tap(pg, pg.evaluate(CENTRE, "#sgMascot")); pg.wait_for_timeout(150)
        if star: tap(pg, star); pg.wait_for_timeout(150)
        tap(pg, (60, 380)); pg.wait_for_timeout(150)
        m2 = snap(pg); popped = pg.evaluate("!!document.querySelector('.sg-sky i[data-ck].popped')") if star else None
        landing = [s for s in plays_since(pg, tc) if s.startswith("vo_landing")]
        check("COVER: during that line the play button, the bird, a sky star and the card take no tap: nothing reaches the document, no star pops, the cover stays, the line plays on (once)",
              m2["doc"] == d1 and m2["lock"] and pg.evaluate("document.body.classList.contains('is-start')") and m2["playing"] and not m2["paused"] and popped in (False, None) and len(landing) == 1,
              (d1, m2, star, popped, landing))
        check("COVER: the first press's own pointerup / click were swallowed too (only its pointerdown reached the document)", d1["pd"] == d0["pd"] + 1 and d1["ck"] == d0["ck"], (d0, d1))
        pg.wait_for_function("!isPlaying", timeout=20000, polling=20); pg.wait_for_timeout(200)
        judge_single(pg, "COVER", tc, next(s for s in landing))
        pg.wait_for_function("!document.getElementById('sgBtn').classList.contains('sg-wait')", timeout=3000, polling=20); pg.wait_for_timeout(400)
        tc = pg.evaluate(NOW); tap(pg, pg.evaluate(CENTRE, "#sgVo")); pg.wait_for_timeout(300)
        m3 = snap(pg); d2 = m3["doc"]; tap(pg, pg.evaluate(CENTRE, "#sgBtn")); pg.wait_for_timeout(150); m4 = snap(pg)
        check("COVER: the chip again (the line on its click): locked, the play button takes no tap", m3["lock"] and m3["playing"] and m4["doc"] == d2 and pg.evaluate("document.body.classList.contains('is-start')"), (m3, m4))
        pg.wait_for_function("!isPlaying", timeout=20000, polling=20); pg.wait_for_timeout(200)
        landing2 = [s for s in plays_since(pg, tc) if s.startswith("vo_landing")]
        judge_single(pg, "COVER", tc, landing2[0] if landing2 else "vo_landing.ogg")
        pg.wait_for_timeout(300); star2 = pg.evaluate(STAR)
        if star2:
            tap(pg, star2); pg.wait_for_timeout(250)
            check("COVER: after the line a sky star pops again (taps are back)", pg.evaluate("!!document.querySelector('.sg-sky i[data-ck].popped')"))
        pg.screenshot(path=str(out / "cover_after.png"))
        check("COVER: no page error", not errs, errs[:3]); pg.close()
    # ---------------------------------------------------------------- T0 (one line: the last beat)
    if want("T0"):
        pg, errs = fresh(b); d = pg.evaluate("CARD.slides.find(s => s.id === 'T0').data"); clip = d["beats"][-1]["audio"] + ".ogg"
        pg.evaluate(SAMPLER); pg.evaluate(GOTO, "T0")
        pg.wait_for_function("state.navRequested && !isPlaying && !state.demoRunning", timeout=120000, polling=50); pg.wait_for_timeout(500)
        check("T0: no lock in any frame of the page's own lines", not any(x["lock"] for x in samples(pg, 0, "T0")))
        nav = pg.evaluate(CENTRE, "#navBtn")
        tc = pg.evaluate(NOW); tap(pg, pg.evaluate(CENTRE, ".tut-audio"))
        pg.wait_for_function(f"isPlaying && currentAudio && currentAudio.src.includes('{clip}')", timeout=4000, polling=20); pg.wait_for_timeout(400)
        d1 = pg.evaluate("Object.assign({}, window._doc)"); tap(pg, nav); pg.wait_for_timeout(150); tap(pg, pg.evaluate(CENTRE, ".sfig-pic")); pg.wait_for_timeout(150); m = snap(pg)
        check("T0: during the chip's line taps (आगे's place, the picture) reach nothing, the page stays, the line plays on",
              m["doc"] == d1 and m["lock"] and m["playing"] and m["src"] == clip and pg.evaluate("CARD.slides[state.idx].id") == "T0", (d1, m))
        pg.wait_for_function("!isPlaying", timeout=30000, polling=20); pg.wait_for_timeout(300)
        judge_single(pg, "T0", tc, clip)
        pg.wait_for_function("state.navRequested && !isPlaying", timeout=5000, polling=20)
        tap(pg, pg.evaluate(CENTRE, "#navBtn")); pg.wait_for_timeout(400)
        check("T0: after it आगे works (the next page)", pg.evaluate("CARD.slides[state.idx].id") != "T0" or pg.evaluate("!!document.querySelector('.phase-gate.show')"))
        check("T0: no page error", not errs, errs[:3]); pg.close()
    # ---------------------------------------------------------------- T0B, T1, T1B, T1C (a replay of several lines)
    for PAGE in ("T0B", "T1", "T1B", "T1C"):
        if not want(PAGE): continue
        pg, errs = fresh(b); d = pg.evaluate(f"CARD.slides.find(s => s.id === '{PAGE}').data")
        if PAGE == "T0B": clips = [ln["audio"] + ".ogg" for ln in d["lines"]] + [d["explain_audio"] + ".ogg", d["moral_audio"] + ".ogg"]
        else: clips = [d["name"]["audio"] + ".ogg", d["when"]["audio"] + ".ogg", d["example"]["audio"] + ".ogg"]
        pg.evaluate(SAMPLER); pg.evaluate(GOTO, PAGE)
        pg.wait_for_function("state.navRequested && !isPlaying && !state.demoRunning", timeout=120000, polling=50); pg.wait_for_timeout(500)
        check(f"{PAGE}: no lock in any frame of the page's own reading", not any(x["lock"] for x in samples(pg, 0, PAGE)))
        tc = pg.evaluate(NOW); tap(pg, pg.evaluate(CENTRE, ".tut-audio"))
        # a click on the chip in the first gap between two lines
        pg.wait_for_function(f"isPlaying && currentAudio && currentAudio.src.includes('{clips[0]}')", timeout=4000, polling=10)
        pg.wait_for_function("!isPlaying", timeout=30000, polling=5); pg.wait_for_timeout(40)
        gap = snap(pg); d1 = gap["doc"]; tap(pg, pg.evaluate(CENTRE, ".tut-audio")); pg.wait_for_timeout(60); g2 = snap(pg)
        check(f"{PAGE}: in the gap after the replay's first line (nothing sounding) the page is still locked and a click on the chip reaches nothing",
              not gap["playing"] and gap["lock"] and gap["sh"] == "block" and g2["doc"] == d1, (gap, g2))
        pg.wait_for_function("state.navRequested && !isPlaying", timeout=60000, polling=20); pg.wait_for_timeout(300)
        judge_chain(pg, PAGE, tc, clips)
        pc = [x for x in plays_since(pg, tc) if x.startswith("vo_")]
        check(f"{PAGE}: the replay ran once (the gap's click started nothing)", pc == clips, pc)
        check(f"{PAGE}: no page error", not errs, errs[:3]); pg.close()
    # ---------------------------------------------------------------- T2, T3, T4 (the explanation; the pulsing tile)
    for PAGE in ("T2", "T3", "T4"):
        if not want(PAGE): continue
        pg, errs = fresh(b); d = pg.evaluate(f"CARD.slides.find(s => s.id === '{PAGE}').data"); clip = d["explain"]["audio"] + ".ogg"
        pg.evaluate(SAMPLER); pg.evaluate(GOTO, PAGE)
        pg.wait_for_function("!!document.querySelector('.dsc-tile.pulse.live') && !isPlaying && !document.querySelector('.tut-audio').classList.contains('vo-disabled')", timeout=60000, polling=20); pg.wait_for_timeout(300)
        check(f"{PAGE}: no lock in any frame of the page's own lines", not any(x["lock"] for x in samples(pg, 0, PAGE)))
        k = next(i for i, x in enumerate(pg.evaluate("[...document.querySelectorAll('.dsc-tile')].map(t => t.classList.contains('pulse'))")) if x)
        tile = pg.evaluate(CENTRE, f".dsc-tile.t{k + 1}")
        tc = pg.evaluate(NOW); tap(pg, pg.evaluate(CENTRE, ".tut-audio"))
        pg.wait_for_function(f"isPlaying && currentAudio && currentAudio.src.includes('{clip}')", timeout=4000, polling=20); pg.wait_for_timeout(500)
        d1 = pg.evaluate("Object.assign({}, window._doc)"); tap(pg, tile); pg.wait_for_timeout(300); m = snap(pg)
        st = pg.evaluate("[!!document.querySelector('.dsc-tile.done'), !!document.querySelector('.dsc-tile.on'), !!document.querySelector('.dsc-mark.in'), CARD.slides[state.idx].id]")
        pt = plays_since(pg, tc)
        check(f"{PAGE}: during the chip's explanation a tap on the lit, pulsing tile does NOTHING (no answer, no correct sound, the line plays on) — before, it cut the line and answered",
              m["doc"] == d1 and m["lock"] and m["playing"] and m["src"] == clip and not m["paused"] and st == [False, False, False, PAGE] and "sfx_correct_new.ogg" not in pt, (m, st, pt))
        pg.wait_for_function("!isPlaying", timeout=30000, polling=20); pg.wait_for_timeout(250)
        judge_single(pg, PAGE, tc, clip)
        tap(pg, tile); pg.wait_for_timeout(250)
        check(f"{PAGE}: after the line the tap on the tile answers as before (its border green)", pg.evaluate("!!document.querySelector('.dsc-tile.done')"))
        check(f"{PAGE}: no page error", not errs, errs[:3]); pg.close()
    # ---------------------------------------------------------------- G1, G2, G3 (the instruction; the tiles)
    for PAGE in ("G1", "G2", "G3"):
        if not want(PAGE): continue
        pg, errs = fresh(b); d = pg.evaluate(f"CARD.slides.find(s => s.id === '{PAGE}').data"); clip = d["intro_audio"] + ".ogg"
        right = next(i for i, o in enumerate(d["options"]) if o["mark"] == d["mark"]); wrong = [i for i in range(3) if i != right]
        pg.evaluate(SAMPLER); pg.evaluate(GOTO, PAGE)
        pg.wait_for_function("document.querySelectorAll('.dsc-tile.live').length === 3 && !isPlaying && !sfxBusy() && !document.querySelector('.tut-audio').classList.contains('vo-disabled')", timeout=60000, polling=20); pg.wait_for_timeout(200)
        tc = pg.evaluate(NOW); tap(pg, pg.evaluate(CENTRE, ".tut-audio"))
        pg.wait_for_function(f"isPlaying && currentAudio && currentAudio.src.includes('{clip}')", timeout=4000, polling=20); pg.wait_for_timeout(300)
        d1 = pg.evaluate("Object.assign({}, window._doc)")
        tap(pg, pg.evaluate(CENTRE, f".dsc-tile.t{wrong[0] + 1}")); pg.wait_for_timeout(200); tap(pg, pg.evaluate(CENTRE, f".dsc-tile.t{right + 1}")); pg.wait_for_timeout(200)
        m = snap(pg); st = pg.evaluate("[state.attempts || 0, !!document.querySelector('.dsc-tile.wiggle'), !!document.querySelector('.dsc-tile.on'), !!document.querySelector('.dsc-mark.in')]")
        check(f"{PAGE}: during the chip's instruction a wrong and the right tile tap reach nothing (no wiggle, no attempt, no mark), the line plays on",
              m["doc"] == d1 and m["lock"] and m["playing"] and m["src"] == clip and st == [0, False, False, False], (m, st))
        pg.wait_for_function("!isPlaying", timeout=20000, polling=20); pg.wait_for_timeout(250)
        judge_single(pg, PAGE, tc, clip)
        tap(pg, pg.evaluate(CENTRE, f".dsc-tile.t{wrong[1] + 1}")); pg.wait_for_timeout(150)
        check(f"{PAGE}: after it a wrong tap answers (the wiggle, 1 attempt)", pg.evaluate("[state.attempts || 0, !!document.querySelector('.dsc-tile.wiggle')]") == [1, True])
        check(f"{PAGE}: no page error", not errs, errs[:3]); pg.close()
    # ---------------------------------------------------------------- G4, P1, P2 (the instruction; the pills) + [bird-back]
    for PAGE in ("G4", "P1", "P2"):
        if not want(PAGE): continue
        pg, errs = fresh(b); sl = pg.evaluate(f"CARD.slides.find(s => s.id === '{PAGE}')"); d = sl["data"]; A = sl["audio"]; clip = A["prompt"] + ".ogg"
        pg.evaluate(SAMPLER); t0 = pg.evaluate(GOTO, PAGE)
        labels = pg.evaluate("[...document.querySelectorAll('#slideHost .so-pill')].map(p => p.textContent.trim())")
        opt = {o["label_hi"]: o for o in d["options"]}; right = next(i for i, l in enumerate(labels) if opt[l].get("correct")); wrong = [i for i in range(len(labels)) if i != right]
        cell = lambda i: pg.evaluate("(i) => { const r = document.querySelectorAll('#slideHost .opt-cell')[i].getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; }", i)
        # [prompt-hold] the first time the instruction sounds: nothing takes a tap (the right pill, a wrong pill), it plays on
        pg.wait_for_function(f"isPlaying && currentAudio && currentAudio.src.includes('{A['prompt']}') && currentAudio.currentTime > 0.5", timeout=10000, polling=20)
        d0 = pg.evaluate("Object.assign({}, window._doc)"); tap(pg, cell(right)); pg.wait_for_timeout(250); tap(pg, cell(wrong[0])); pg.wait_for_timeout(250); m0 = snap(pg)
        st0 = pg.evaluate("[!!document.querySelector('#slideHost .opt-cell.correct'), !!document.querySelector('#slideHost .opt-cell.crossed'), state.attempts || 0]")
        check(f"{PAGE}: [prompt-hold] while the page's first instruction ({clip}) sounds, a tap on the right pill and on a wrong one do nothing (reach nothing, not answered, no attempt), the line plays on — before, a tap cut it and answered",
              m0["doc"] == d0 and m0["lock"] and m0["sh"] == "block" and m0["playing"] and m0["src"] == clip and not m0["paused"] and st0 == [False, False, 0], (m0, st0))
        pg.wait_for_function(f"!isPlaying && currentAudio && currentAudio.src.includes('{A['prompt']}')", timeout=20000, polling=20); pg.wait_for_timeout(250)
        judge_single(pg, PAGE, t0, clip)
        pi = [x for x in plays_since(pg, t0) if x.startswith("vo_")]
        check(f"{PAGE}: [prompt-hold] the first instruction played once, whole (nothing cut it)", pi == [clip], pi)
        s0 = samples(pg, t0, PAGE); bird0 = s0[0]["bird"] if s0 else None
        check(f"{PAGE}: the bird's opening face is the still talking head (sw_head_talking.webp)", bird0 == "sw_head_talking.webp" and all(x["bird"] == bird0 for x in s0), (bird0, sorted({x['bird'] for x in s0})))
        tc = pg.evaluate(NOW); tap(pg, pg.evaluate(CENTRE, "#audioChip"))
        pg.wait_for_function(f"isPlaying && currentAudio && currentAudio.src.includes('{clip}')", timeout=4000, polling=20); pg.wait_for_timeout(400)
        d1 = pg.evaluate("Object.assign({}, window._doc)"); tap(pg, cell(right)); pg.wait_for_timeout(300); m = snap(pg)
        st = pg.evaluate("[!!document.querySelector('#slideHost .opt-cell.correct'), !!document.querySelector('#slideHost .opt-cell.crossed'), state.attempts || 0]")
        check(f"{PAGE}: during the chip's instruction a tap on the RIGHT pill does nothing (not answered, the line plays on) — before, it cut the line and answered",
              m["doc"] == d1 and m["lock"] and m["playing"] and m["src"] == clip and not m["paused"] and st == [False, False, 0], (m, st))
        pg.wait_for_function("!isPlaying", timeout=20000, polling=20); pg.wait_for_timeout(150)
        judge_single(pg, PAGE, tc, clip)
        # [bird-back] three wrong taps
        roles = [("try_again", "sw_head_tryagain_anim.webp"), ("hint2", "sw_head_tryagain_anim.webp"), ("hint3", "sw_head_hint_anim.webp")]
        for n, (role, face) in enumerate(roles):
            pg.wait_for_function("!isPlaying && !sfxBusy()", timeout=20000, polling=20); pg.wait_for_timeout(150)
            line = A[role] + ".ogg"; tw = pg.evaluate(NOW); tap(pg, cell(wrong[n % len(wrong)])); pg.wait_for_timeout(120)
            face_now = pg.evaluate("document.getElementById('swBuddyImg').getAttribute('src').split('/').pop().split('?')[0]")
            pg.wait_for_function(f"isPlaying && currentAudio && currentAudio.src.includes('{A[role]}')", timeout=5000, polling=10)
            pg.wait_for_function(f"!(isPlaying && currentAudio && currentAudio.src.includes('{A[role]}'))", timeout=30000, polling=10); pg.wait_for_timeout(250)
            s = samples(pg, tw, PAGE)
            during = [x for x in s if x["playing"] and x["src"] == line]; i1 = max(i for i, x in enumerate(s) if x["playing"] and x["src"] == line) + 1
            after = s[i1:i1 + 2]
            check(f"{PAGE}: wrong tap {n + 1}: the bird shows the try-again face at the tap and {face} through its feedback line ({line}, {len(during)} frames)",
                  face_now == "sw_head_tryagain_anim.webp" and len(during) > 10 and all(x["bird"] == face for x in during), (face_now, sorted({x['bird'] for x in during})))
            check(f"{PAGE}: wrong tap {n + 1}: as that line ends the bird is back to its opening face ({bird0}) — the first frame after it",
                  bool(after) and after[0]["bird"] == bird0 and s[-1]["bird"] == bird0, [(round(x['t'] - tw), x['bird']) for x in after])
            check(f"{PAGE}: wrong tap {n + 1}: no lock during the feedback (only a chip press locks)", not any(x["lock"] for x in s))
        pg.wait_for_function("!!document.querySelector('.reveal-hand') && !isPlaying", timeout=10000, polling=20); pg.wait_for_timeout(200)
        tap(pg, cell(right)); pg.wait_for_timeout(400)
        check(f"{PAGE}: then the guided right tap answers", pg.evaluate("!!document.querySelector('#slideHost .opt-cell.correct')"))
        pg.screenshot(path=str(out / f"{PAGE.lower()}_guided.png"))
        check(f"{PAGE}: no page error", not errs, errs[:3]); pg.close()
    # ---------------------------------------------------------------- MISC
    if want("MISC"):
        pg, errs = fresh(b, "?dev=1"); sl = pg.evaluate("CARD.slides.find(s => s.id === 'G4')"); A = sl["audio"]
        pg.evaluate(SAMPLER); t0 = pg.evaluate(GOTO, "G4")
        pg.wait_for_function(f"!isPlaying && currentAudio && currentAudio.src.includes('{A['prompt']}')", timeout=20000, polling=20)
        ti = pg.evaluate(NOW)
        pg.wait_for_function(f"isPlaying && currentAudio && currentAudio.src.includes('{A['prompt']}') && performance.now() - {ti} > 1000", timeout=12000, polling=20)
        pg.wait_for_timeout(500); labels = pg.evaluate("[...document.querySelectorAll('#slideHost .so-pill')].map(p => p.textContent.trim())")
        opt = {o["label_hi"]: o for o in sl["data"]["options"]}; wrong = next(i for i, l in enumerate(labels) if not opt[l].get("correct"))
        pg.evaluate("(i) => document.querySelectorAll('#slideHost .opt-cell')[i].dataset.w = '1'", wrong)
        tap(pg, pg.evaluate(CENTRE, "#slideHost .opt-cell[data-w]")); pg.wait_for_timeout(200)
        s = samples(pg, ti, "G4")
        check("MISC: G4's 5 s idle repeat of the instruction (not the first time) never locks, and a tap during it still answers (cut + counted, as before)",
              not any(x["lock"] for x in s) and pg.evaluate("state.attempts") == 1, (sum(x["lock"] for x in s), pg.evaluate("state.attempts")))
        # a press whose replay starts no line holds nothing
        pg.wait_for_function("!isPlaying && !sfxBusy() && !state.hintActive", timeout=20000, polling=20); pg.wait_for_timeout(200)
        pg.evaluate("""() => { window._lk = []; new MutationObserver(() => window._lk.push(document.body.classList.contains('chip-lock'))).observe(document.body, { attributes: true, attributeFilter: ['class'] }); }""")
        r = pg.evaluate("""() => new Promise(res => { state.locked = true; const n = (window._plays || []).length; document.getElementById('audioChip').onclick();
          const sync = document.body.classList.contains('chip-lock'); requestAnimationFrame(() => requestAnimationFrame(() => { state.locked = false;
          res({ sync, frame: document.body.classList.contains('chip-lock'), sh: getComputedStyle(document.getElementById('chipLockShield')).display, played: (window._plays || []).length - n, mo: window._lk.slice() }); })); })""")
        check("MISC: a chip press whose replay starts no line (G4 while locked) holds nothing: off in the same task, never painted", not r["sync"] and not r["frame"] and r["sh"] == "none" and r["played"] == 0, r)
        # the dev bar works during a lock; the page change drops it
        pg.wait_for_function("!isPlaying && !sfxBusy() && !state.hintActive", timeout=20000, polling=20); pg.wait_for_timeout(300)
        pg.wait_for_function("!document.getElementById('audioChip').classList.contains('vo-disabled')", timeout=10000, polling=20)
        tap(pg, pg.evaluate(CENTRE, "#audioChip")); pg.wait_for_function("document.body.classList.contains('chip-lock') && isPlaying", timeout=3000, polling=10)
        nxt = pg.evaluate("""() => { const b = [...document.querySelectorAll('#devNav .dev-nav-btn')].find(x => x.textContent === '▶'); const r = b.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; }""")
        tap(pg, nxt); pg.wait_for_timeout(400)
        jr = pg.evaluate("[CARD.slides[state.idx].id, document.body.classList.contains('chip-lock'), isPlaying, currentAudio ? currentAudio.src.split('/').pop() : null]")
        check("MISC: during a lock the dev bar (?dev=1) still works (▶ -> P1) and the page change drops G4's lock (P1 holds only for its own first instruction, [prompt-hold])",
              jr[0] == "P1" and (not jr[1] or (jr[2] and A["prompt"].replace("g4", "p1") in (jr[3] or ""))), jr)
        pg.wait_for_function("!isPlaying", timeout=20000, polling=20); pg.wait_for_timeout(100)
        check("MISC: ...and once P1's instruction is over P1 is free", not pg.evaluate("document.body.classList.contains('chip-lock')"))
        # a kept hold with 8 s of silence lets go
        pg.wait_for_function("!isPlaying", timeout=20000, polling=20)
        pg.evaluate("() => { state.locked = true; stopAudio(); chipLockOn(); window._rel = chipLockKeep(); chipLockStarted(); window._k0 = performance.now(); }")
        pg.wait_for_timeout(7000); at7 = pg.evaluate("document.body.classList.contains('chip-lock')")
        pg.wait_for_function("!document.body.classList.contains('chip-lock')", timeout=4000, polling=20); gone = pg.evaluate("performance.now() - window._k0")
        check("MISC: a kept hold that never reports its end (8 s of silence) lets go: still on at 7 s, off by ~8.25 s", at7 and 8000 <= gone <= 8800, (at7, round(gone)))
        check("MISC: no page error", not errs, errs[:3]); pg.close()
    b.close()
print(f"\n{'ALL PASS' if not fails else str(len(fails)) + ' FAIL'}")
sys.exit(1 if fails else 0)
