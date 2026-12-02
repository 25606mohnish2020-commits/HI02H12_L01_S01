"""[chip-wait] / [chip-explain] / [chip-hold] / [no-tap-sfx] / [stamp-hold] (asked 2026-11-27) — the five asks, page by page, in Chrome.
usage: python -I -X utf8 chip_wait_check.py <index.html> <outdir> [T2,T3,T4,G1,G2,G3,G1idle,G4,P1,P2,L2]   (default: all)
       (over HTTP: python -I -X utf8 http_run.py chip_wait_check.py <index.html> <outdir>)
T2 / T3 / T4 ([chip-wait] + [chip-explain]): mounted straight (as the dev nav would), a sampler on every frame: from the mount until the
   right tile pulses and is the child's, the 🔊 chip is .vo-disabled with pointer-events none in EVERY frame (also in the gaps between
   the page's lines, where the engine used to show it live); a real click on it there (during the blink, nothing sounding) hits nothing
   and starts nothing; once the tile pulses it is live (the frame it arms, or the next); a click on it plays the page's explanation
   (data.explain.audio) — not the sentence: no word of the sentence lit while it sounds — with the chip greyed while it sounds and live
   after; the tile lit and pulsing throughout; then a tap on the tile answers as before (its border green, the next page).
G1 / G2 / G3 ([chip-wait] + [chip-hold]): the chip greyed in every frame until the first tile is the child's, a click on it in the gap
   between the instruction and the sentence (nothing sounding) hits nothing; live after; a click on it says the instruction line
   (vo_g1_intro) and while it sounds a tap on a wrong tile and on the right one do NOTHING (no wiggle, no buzz, no attempt counted, no
   mark); after it a wrong tap wiggles with the buzz (1 attempt) and, when quiet, the right tap answers (the mark lands).
G1idle: the 7 s idle repeat of the same line is NOT held: a wrong tap during it answers at once (the wiggle, the buzz, 1 attempt).
G4 / P1 / P2 ([no-tap-sfx] + [no-tap-pop]): the card has no tap_sfx; the right tap: the picture does NOT pop (no .p2-pop, its computed
   transform none in every frame of the 1.6 s after the tap) and none of the giggle / book / pencils files is ever played (or shipped).
L2 ([stamp-hold]): during round 1's blink a stamp cannot be taken; during the guidance glide not either (the glide runs on); a wrong drop
   (the । stamp on the ? box): mid-wiggle and mid-glide-home the same stamp (and the other) cannot be taken, it reaches home; once home it
   can; a second wrong drop: hint 2's line starts as the stamp is home and while it sounds no stamp can be taken; after it the right stamp
   on the box solves the round; no page error.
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
  HTMLMediaElement.prototype.play = function(){ try{ window._plays.push({ src: decodeURIComponent(String(this.currentSrc || this.src || '').split('/').pop().split('?')[0]), t: performance.now() }); }catch(e){} return P.apply(this, arguments); }; })()"""
# every frame: the chip's state, the page's own flags
SAMPLER = """() => { window._s = []; const step = () => { const c = document.querySelector('.tut-audio'), host = document.getElementById('slideHost');
  const tiles = [...document.querySelectorAll('.dsc-tile')];
  window._s.push({ t: performance.now(), slide: CARD.slides[state.idx] ? CARD.slides[state.idx].id : null,
    dis: !!c && c.classList.contains('vo-disabled'), wait: !!c && c.classList.contains('chip-wait'), pe: c ? getComputedStyle(c).pointerEvents : null,
    op: c ? +getComputedStyle(c).opacity : null, flt: c ? getComputedStyle(c).filter : null, playing: isPlaying, src: currentAudio ? decodeURIComponent(currentAudio.src.split('/').pop()) : null,
    pulse: tiles.some(x => x.classList.contains('pulse') && x.classList.contains('live')), live: tiles.filter(x => x.classList.contains('live')).length,
    lit: tiles.map(x => x.classList.contains('lit')), hot: document.querySelectorAll('.dsc-sent .sfig-w.hot').length,
    wig: tiles.some(x => x.classList.contains('wiggle')), on: tiles.some(x => x.classList.contains('on') || x.classList.contains('done')), att: state.attempts || 0 });
  requestAnimationFrame(step); }; requestAnimationFrame(step); }"""
GOTO = """(id) => { mountSlide(CARD.slides.findIndex(s => s.id === id)); return performance.now(); }"""
CENTRE = """(sel) => { const e = document.querySelector(sel); if(!e) return null; const r = e.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; }"""
HIT = """(sel) => { const e = document.querySelector(sel), r = e.getBoundingClientRect(), h = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2); return !!h && (h === e || e.contains(h)); }"""

def fresh(b):
    pg = b.new_page(viewport={"width": 1333, "height": 750}); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.add_init_script(HOOK); pg.goto(URL); pg.wait_for_timeout(1500); pg.evaluate(LEAVE); pg.evaluate("_ac()")
    return pg, errs
def click_at(pg, xy): pg.mouse.move(*xy); pg.mouse.down(); pg.wait_for_timeout(40); pg.mouse.up()
def plays_since(pg, t): return [p["src"] for p in pg.evaluate("window._plays") if p["t"] >= t]

with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", args=["--autoplay-policy=no-user-gesture-required", "--mute-audio", "--allow-file-access-from-files"])
    # ---------------------------------------------------------------- T2 / T3 / T4
    for PAGE in ("T2", "T3", "T4"):
        if not want(PAGE): continue
        pg, errs = fresh(b); d = pg.evaluate(f"CARD.slides.find(s => s.id === '{PAGE}').data"); X = d["explain"]["audio"] + ".ogg"; S = d["sentence"]["audio"] + ".ogg"
        pg.evaluate(SAMPLER); t0 = pg.evaluate(GOTO, PAGE)
        # a real click on the chip during the blink (nothing sounding; the engine showed it live here before)
        pg.wait_for_function("!!document.querySelector('.dsc-slot.blink') && !isPlaying", timeout=30000, polling=20); pg.wait_for_timeout(200)
        cxy = pg.evaluate(CENTRE, ".tut-audio"); hit = pg.evaluate(HIT, ".tut-audio"); tb = pg.evaluate("performance.now()"); rep0 = pg.evaluate("state.audioReplays")
        click_at(pg, cxy); pg.wait_for_timeout(350); pb = plays_since(pg, tb)
        snap = pg.evaluate("(() => { const c = document.querySelector('.tut-audio'), cs = getComputedStyle(c); return [c.classList.contains('vo-disabled'), cs.pointerEvents, +cs.opacity, c.getAttribute('aria-disabled'), cs.filter]; })()")
        check(f"{PAGE}: mid-demo (the blink, no line sounding) the chip is greyed (.vo-disabled, solid grey + white: opacity 1, grayscale(1) — [chip-grey]; aria-disabled) and takes no tap: a click hits nothing, starts nothing",
              snap[0] and snap[1] == "none" and snap[2] == 1 and snap[4].startswith("grayscale(1)") and snap[3] == "true" and not hit and not any(s.startswith("vo_") for s in pb) and pg.evaluate("state.audioReplays") == rep0, (snap, hit, pb))
        pg.wait_for_function("!!document.querySelector('.dsc-tile.pulse.live')", timeout=40000, polling=20); pg.wait_for_timeout(250)
        s = pg.evaluate("window._s").copy(); s = [x for x in s if x["t"] >= t0 and x["slide"] == PAGE]
        ia = next(i for i, x in enumerate(s) if x["pulse"])
        pre = s[:ia]
        check(f"{PAGE}: from the mount to the tile's pulse the chip is greyed and untappable in EVERY frame ({len(pre)} frames; the lines: {sorted({x['src'] for x in pre if x['playing']})})",
              len(pre) > 60 and all(x["dis"] and x["pe"] == "none" for x in pre) and any(not x["playing"] for x in pre),
              [(round(x["t"] - t0), x["dis"], x["pe"]) for x in pre if not (x["dis"] and x["pe"] == "none")][:5])
        post = s[ia:ia + 2]
        check(f"{PAGE}: as the tile pulses (the page's lines over) the chip is live (no .vo-disabled, pointer-events auto, opacity 1, its blue: no grey filter) in that frame or the next",
              any(not x["dis"] and x["pe"] == "auto" and x["op"] == 1 and x["flt"] == "none" for x in post) and not s[-1]["dis"] and s[-1]["pe"] == "auto" and s[-1]["flt"] == "none", [(x["dis"], x["pe"], x["op"], x["flt"]) for x in post])
        check(f"{PAGE}: every greyed frame before it is solid grey and white ([chip-grey]: opacity 1 + grayscale(1), never the old faded blue)",
              all(x["op"] == 1 and (x["flt"] or "").startswith("grayscale(1)") for x in pre), [(round(x["t"] - t0), x["op"], x["flt"]) for x in pre if not (x["op"] == 1 and (x["flt"] or "").startswith("grayscale(1)"))][:5])
        # the chip's tap: the explanation, not the sentence
        tc = pg.evaluate("performance.now()"); click_at(pg, pg.evaluate(CENTRE, ".tut-audio"))
        pg.wait_for_function(f"isPlaying && currentAudio && currentAudio.src.includes('{d['explain']['audio']}')", timeout=4000, polling=20)
        pg.wait_for_function("!isPlaying", timeout=20000, polling=20); pg.wait_for_timeout(300)
        s2 = [x for x in pg.evaluate("window._s") if x["t"] >= tc and x["slide"] == PAGE]; pc = plays_since(pg, tc)
        during = [x for x in s2 if x["playing"]]
        check(f"{PAGE}: a click on the live chip plays the explanation ({X}) — not the sentence ({S}): no word of the sentence lit while it sounds ([chip-explain])",
              pc[:1] == [X] and S not in pc and during and all(x["src"] == X and x["hot"] == 0 for x in during), (pc, sorted({(x['src'], x['hot']) for x in during})))
        check(f"{PAGE}: while it sounds the chip is greyed and untappable; the right tile stays lit and pulsing; after it the chip is live again",
              all(x["dis"] and x["pe"] == "none" for x in during) and all(x["pulse"] and any(x["lit"]) for x in s2) and not s2[-1]["dis"] and s2[-1]["pe"] == "auto")
        pg.screenshot(path=str(out / f"{PAGE.lower()}_after_explain.png"))
        k = next(i for i, x in enumerate(pg.evaluate("[...document.querySelectorAll('.dsc-tile')].map(t => t.classList.contains('pulse'))")) if x)
        pg.click(f".dsc-tile.t{k + 1}", force=True); pg.wait_for_timeout(200)
        done = pg.evaluate("!!document.querySelector('.dsc-tile.done')"); nxt = {"T2": "T3", "T3": "T4", "T4": "G1"}[PAGE]
        pg.wait_for_function(f"CARD.slides[state.idx].id === '{nxt}' || !!document.querySelector('.phase-gate.show')", timeout=8000, polling=50)
        check(f"{PAGE}: the tap on the pulsing tile answers as before (its border green, then {nxt}{' through the gate' if PAGE == 'T4' else ''})", done)
        check(f"{PAGE}: no page error", not errs, errs[:3]); pg.close()
    # ---------------------------------------------------------------- G1 / G2 / G3
    for PAGE in ("G1", "G2", "G3"):
        if not want(PAGE): continue
        pg, errs = fresh(b); d = pg.evaluate(f"CARD.slides.find(s => s.id === '{PAGE}').data")
        opts = d["options"]; right = next(i for i, o in enumerate(opts) if o["mark"] == d["mark"]); wrong = [i for i in range(3) if i != right]
        pg.evaluate(SAMPLER); t0 = pg.evaluate(GOTO, PAGE)
        # the gap between the instruction and the sentence: the slot in, nothing sounding yet
        pg.wait_for_function("!!document.querySelector('.dsc-slot.in') && !isPlaying", timeout=30000, polling=10)
        hit = pg.evaluate(HIT, ".tut-audio"); tb = pg.evaluate("performance.now()"); click_at(pg, pg.evaluate(CENTRE, ".tut-audio")); pg.wait_for_timeout(250)
        pb = [x for x in plays_since(pg, tb) if x.startswith("vo_") and x != d["sentence"]["audio"] + ".ogg"]
        check(f"{PAGE}: between the instruction and the sentence (nothing sounding) the chip takes no tap: a click hits nothing, starts nothing", not hit and not pb, (hit, pb))
        pg.wait_for_function("document.querySelectorAll('.dsc-tile.live').length > 0", timeout=30000, polling=10)
        pg.wait_for_function("document.querySelectorAll('.dsc-tile.live').length === 3 && !isPlaying && !sfxBusy()", timeout=10000, polling=20); pg.wait_for_timeout(150)
        s = [x for x in pg.evaluate("window._s") if x["t"] >= t0 and x["slide"] == PAGE]; ia = next(i for i, x in enumerate(s) if x["live"] > 0)
        pre = s[:ia]
        check(f"{PAGE}: from the mount until the first tile is the child's (the instruction and the sentence over) the chip is greyed and untappable in EVERY frame ({len(pre)} frames)",
              len(pre) > 60 and all(x["dis"] and x["pe"] == "none" for x in pre) and any(not x["playing"] for x in pre),
              [(round(x["t"] - t0), x["dis"], x["pe"]) for x in pre if not (x["dis"] and x["pe"] == "none")][:5])
        check(f"{PAGE}: once the tiles are the child's the chip is live", not s[-1]["dis"] and s[-1]["pe"] == "auto" and s[-1]["op"] == 1, s[-1])
        # the chip's line: no tile answers while it sounds
        tc = pg.evaluate("performance.now()"); click_at(pg, pg.evaluate(CENTRE, ".tut-audio"))
        pg.wait_for_function(f"isPlaying && currentAudio && currentAudio.src.includes('{d['intro_audio']}')", timeout=4000, polling=20); pg.wait_for_timeout(300)
        att0 = pg.evaluate("state.attempts || 0")
        pg.click(f".dsc-tile.t{wrong[0] + 1}", force=True); pg.wait_for_timeout(250)
        pg.click(f".dsc-tile.t{right + 1}", force=True); pg.wait_for_timeout(250)
        mid = pg.evaluate("[isPlaying, currentAudio ? currentAudio.src.split('/').pop() : null, state.attempts || 0, !!document.querySelector('.dsc-tile.wiggle'), !!document.querySelector('.dsc-tile.on'), !!document.querySelector('.dsc-mark.in')]")
        pm = plays_since(pg, tc)
        check(f"{PAGE}: while the chip's line ({d['intro_audio']}) sounds a wrong tap and the right tap do NOTHING (no wiggle, no buzz, no attempt, no mark) and the line plays on ([chip-hold])",
              mid[0] and d["intro_audio"] in (mid[1] or "") and mid[2] == att0 and not mid[3] and not mid[4] and not mid[5] and "sfx_wrong_new.ogg" not in pm and "sfx_correct_new.ogg" not in pm, (mid, pm))
        s3 = [x for x in pg.evaluate("window._s") if x["t"] >= tc]
        check(f"{PAGE}: the chip greyed while its line sounds", all(x["dis"] for x in s3 if x["playing"]))
        pg.wait_for_function("!isPlaying && !sfxBusy()", timeout=15000, polling=20); pg.wait_for_timeout(200)
        tw = pg.evaluate("performance.now()"); pg.click(f".dsc-tile.t{wrong[1] + 1}", force=True); pg.wait_for_timeout(120)
        aft = pg.evaluate("[state.attempts || 0, !!document.querySelector('.dsc-tile.wiggle')]"); pw = plays_since(pg, tw)
        check(f"{PAGE}: once the line is over a wrong tap answers: the wiggle, the buzz, 1 attempt", aft == [att0 + 1, True] and "sfx_wrong_new.ogg" in pw, (aft, pw))
        pg.wait_for_function("!isPlaying && !sfxBusy()", timeout=20000, polling=20); pg.wait_for_timeout(200)
        pg.click(f".dsc-tile.t{right + 1}", force=True); pg.wait_for_timeout(150)
        check(f"{PAGE}: then the right tap answers (the mark in the slot, the tile pressed)", pg.evaluate("!!document.querySelector('.dsc-mark.in') && !!document.querySelector('.dsc-tile.on')"))
        check(f"{PAGE}: no page error", not errs, errs[:3]); pg.close()
    # ---------------------------------------------------------------- G1: the idle repeat is not held
    if want("G1idle"):
        pg, errs = fresh(b); d = pg.evaluate("CARD.slides.find(s => s.id === 'G1').data")
        right = next(i for i, o in enumerate(d["options"]) if o["mark"] == d["mark"]); wrong = [i for i in range(3) if i != right]
        pg.evaluate(GOTO, "G1")
        pg.wait_for_function("document.querySelectorAll('.dsc-tile.live').length === 3 && !isPlaying && !sfxBusy()", timeout=40000, polling=20)
        ti = pg.evaluate("performance.now()")
        pg.wait_for_function(f"isPlaying && currentAudio && currentAudio.src.includes('{d['intro_audio']}')", timeout=12000, polling=20)
        idle_at = pg.evaluate("performance.now()") - ti; pg.wait_for_timeout(300)
        tw = pg.evaluate("performance.now()"); pg.click(f".dsc-tile.t{wrong[0] + 1}", force=True); pg.wait_for_timeout(120)
        aft = pg.evaluate("[state.attempts || 0, !!document.querySelector('.dsc-tile.wiggle')]"); pw = plays_since(pg, tw)
        check(f"G1: the 7 s idle repeat of the instruction (heard {idle_at / 1000:.1f} s after the third tile; its count runs from the first) is NOT held: a wrong tap during it answers at once (wiggle, buzz, 1 attempt)",
              5500 <= idle_at <= 9000 and aft == [1, True] and "sfx_wrong_new.ogg" in pw, (round(idle_at), aft, pw))
        check("G1 (idle): no page error", not errs, errs[:3]); pg.close()
    # ---------------------------------------------------------------- G4 / P1 / P2
    for PAGE in ("G4", "P1", "P2"):
        if not want(PAGE): continue
        pg, errs = fresh(b); sl = pg.evaluate(f"CARD.slides.find(s => s.id === '{PAGE}')"); d = sl["data"]
        check(f"{PAGE}: the card has no tap sound any more ([no-tap-sfx])", "tap_sfx" not in d and "tap_sfx_from" not in d, {k: d.get(k) for k in ("tap_sfx", "tap_sfx_from")})
        pg.evaluate(GOTO, PAGE)
        pg.wait_for_function(f"!isPlaying && currentAudio && currentAudio.src.includes('{sl['audio']['prompt']}')", timeout=20000, polling=20); pg.wait_for_timeout(400)
        labels = pg.evaluate("[...document.querySelectorAll('#slideHost .so-pill')].map(p => p.textContent.trim())")
        opt = {o["label_hi"]: o for o in d["options"]}; right = next(i for i, l in enumerate(labels) if opt[l].get("correct"))
        pg.evaluate("""() => { window._pop = 0; window._tf = []; const step = () => { if (document.querySelector('#slideHost .p2-pop')) window._pop = window._pop || performance.now();
          const e = document.querySelector('#slideHost .sq-card') || document.querySelector('#slideHost .story-q-thumb'); if (e) window._tf.push(getComputedStyle(e).transform); requestAnimationFrame(step); }; requestAnimationFrame(step); }""")
        tt = pg.evaluate("performance.now()"); pg.click(f"#slideHost .opt-cell >> nth={right}"); pg.wait_for_timeout(1600)
        pop = pg.evaluate("window._pop"); pr = plays_since(pg, tt); tfs = sorted(set(pg.evaluate("window._tf")))
        check(f"{PAGE}: the right tap: NO picture pop ([no-tap-pop]: no .p2-pop, the picture's transform none in every frame) and NO giggle / book / pencils sound — only the page's ding and lines after the 1 s hold",
              not pop and tfs == ["none"] and pg.evaluate("!!document.querySelector('#slideHost .opt-cell.correct')") and not any(k in x for x in pr for k in ("giggle", "p1_book", "pencils")), (pop, tfs[:3], pr))
        check(f"{PAGE}: no page error", not errs, errs[:3]); pg.close()
    gone = [f for f in ("sfx_g4_giggle", "sfx_p1_book", "sfx_p2_pencils") if list((html.parent / "assets" / "Audio").glob(f + ".*"))] if html.exists() else []
    if want("G4") or want("P1") or want("P2"):
        check("the three tap sounds no longer ship in the dist (quarantined)", not gone, gone)
    # ---------------------------------------------------------------- L2
    if want("L2"):
        pg, errs = fresh(b); D = pg.evaluate("CARD.slides.find(s => s.id === 'L2').data"); P = D["pace"]; R0 = D["rounds"][0]
        fp = lambda x, y: pg.evaluate("([x, y]) => { const b = document.getElementById('stage').getBoundingClientRect(), k = b.width / 1280; return [b.left + x * k, b.top + y * k]; }", [x, y])
        RECT = """(sel) => { const e = document.querySelector(sel); const b = document.getElementById('stage').getBoundingClientRect(), k = b.width / 1280, r = e.getBoundingClientRect();
          return [(r.left - b.left) / k + r.width / k / 2, (r.top - b.top) / k + r.height / k / 2]; }"""
        st = lambda k: pg.evaluate(f"(() => {{ const s = document.querySelector('.stp-stamp.s{k}'); return [s.classList.contains('drag'), s.classList.contains('lift'), getComputedStyle(s).transform]; }})()")
        def try_take(k, dx=20, dy=10):   # a small move that stays on the tray: a successful take is set down there in silence (no attempt)
            """press the stamp where it is now, move, read whether it is in hand, let go"""
            x, y = fp(*pg.evaluate(RECT, f".stp-stamp.s{k}")); pg.mouse.move(x, y); pg.mouse.down(); pg.wait_for_timeout(30)
            pg.mouse.move(x + dx, y + dy); pg.wait_for_timeout(30); took = pg.evaluate(f"document.querySelector('.stp-stamp.s{k}').classList.contains('drag')"); pg.mouse.up(); return took
        def drag(k, to, steps=10):
            x0, y0 = fp(*pg.evaluate(RECT, f".stp-stamp.s{k}")); x1, y1 = fp(*to); pg.mouse.move(x0, y0); pg.mouse.down(); pg.wait_for_timeout(60)
            took = pg.evaluate(f"document.querySelector('.stp-stamp.s{k}').classList.contains('drag')")
            for i in range(1, steps + 1): pg.mouse.move(x0 + (x1 - x0) * i / steps, y0 + (y1 - y0) * i / steps); pg.wait_for_timeout(16)
            pg.wait_for_timeout(40); pg.mouse.up(); return took
        pg.evaluate("""() => { window._pl = []; let cur = null;
          document.addEventListener('pointerdown', e => { const s = e.target.closest && e.target.closest('.stp-stamp'); cur = s ? { t: performance.now(), k: +s.className.match(/ s([0-9])/)[1], tf: getComputedStyle(s).transform } : null; }, true);
          document.addEventListener('pointerdown', () => { if (cur) { cur.took = !!document.querySelector('.stp-stamp.drag'); window._pl.push(cur); cur = null; } }, false); }""")
        def press(k):   # a quick press and release where the stamp is now (refused presses do nothing; the log says when and where)
            x, y = fp(*pg.evaluate(RECT, f".stp-stamp.s{k}")); pg.mouse.move(x, y); pg.mouse.down(); pg.mouse.up()
        sl = (R0.get("slots") or [R0["slot"]])[0]; box_c = (sl["x"] + sl["w"] / 2, sl["y"] + sl["h"] / 2); pick = R0["pick"]; other = 1 - pick
        pg.evaluate(GOTO, "L2")
        pg.wait_for_function("!!document.querySelector('.stp-slot.in.blink')", timeout=40000, polling=20); pg.wait_for_timeout(400)
        blink_took = [try_take(0), try_take(1)]; still_blink = pg.evaluate("!!document.querySelector('.stp-slot.blink')")
        check("L2: during the boxes' blink (an automatic animation) neither stamp can be taken", still_blink and blink_took == [False, False], (still_blink, blink_took))
        pg.wait_for_function(f"!!document.querySelector('.stp-stamp.s{pick}.lift')", timeout=8000, polling=20); pg.wait_for_timeout(500)
        tf0 = st(pick)[2]; g_took = [try_take(pick), try_take(other)]; pg.wait_for_timeout(200); tf1 = st(pick)[2]
        check("L2: during the guidance glide neither stamp can be taken, and the glide runs on (before, a grab stopped it)", g_took == [False, False] and tf0 != tf1 and pg.evaluate("document.querySelector('.stp-stamp.s%d').classList.contains('lift')" % pick), (g_took, tf0, tf1))
        pg.wait_for_function(f"!document.querySelector('.stp-stamp.s{pick}.lift') && !isPlaying", timeout=10000, polling=20); pg.wait_for_timeout(200)
        home = st(other)[2]
        took = drag(other, box_c); td = pg.evaluate("performance.now()")
        att = pg.evaluate("state.attempts || 0"); plays = plays_since(pg, td - 400)
        check("L2: the wrong stamp on the box is a wrong drop (the buzz, the wiggle, 1 attempt)", took and att == 1 and "sfx_wrong_new.ogg" in plays and pg.evaluate(f"document.querySelector('.stp-stamp.s{other}').classList.contains('stp-wrong')"), (took, att, plays))
        until = lambda ms: pg.wait_for_function(f"performance.now() - {td} >= {ms}", timeout=ms + 5000, polling=5)
        press(other); press(pick); until(P["wiggle"] - 150); press(other)               # mid-wiggle, where it fell
        until(P["wiggle"] + 120); press(other); press(pick); until(P["wiggle"] + 320); press(other)   # on its way home
        until(P["wiggle"] + P["reset"] + 120)
        pl = [x for x in pg.evaluate("window._pl") if x["t"] >= td]
        in_w = [x for x in pl if x["t"] - td < P["wiggle"] and x["k"] == other]
        in_g = [x for x in pl if P["wiggle"] <= x["t"] - td < P["wiggle"] + P["reset"] - 30 and x["k"] == other and x["tf"] not in ("none", home)]
        check(f"L2: mid-wiggle (where it fell) and on its way home (an automatic animation) the wrong stamp — and the other — cannot be taken ([stamp-hold], the bug asked about)",
              len(in_w) >= 2 and len(in_g) >= 1 and not any(x["took"] for x in pl), [(round(x["t"] - td), x["k"], x["took"], x["tf"][:28]) for x in pl])
        until(P["wiggle"] + P["reset"] + 120)
        st_home = st(other)
        check("L2: ...and it reaches its place in the tray", not st_home[0] and st_home[2] in ("none", home), st_home)
        took2 = try_take(other); pg.wait_for_timeout(300 + 250)
        check("L2: once home it is the child's again (taken from there)", took2)
        pg.wait_for_function("!isPlaying && !sfxBusy() && !document.querySelector('.stp-stamp.lift')", timeout=8000, polling=20); pg.wait_for_timeout(300)
        drag(other, box_c); td = pg.evaluate("performance.now()")
        pg.wait_for_function(f"isPlaying && currentAudio && currentAudio.src.includes('{R0['hint2_audio']}')", timeout=4000, polling=10)
        h_at = pg.evaluate("performance.now()") - td; pg.wait_for_timeout(250)
        h_took = [try_take(pick), try_take(other)]
        check(f"L2: a second wrong drop: hint 2's line ({R0['hint2_audio']}) starts as the stamp is home ({h_at:.0f} ms) and while it sounds no stamp can be taken",
              P["wiggle"] + P["reset"] - 50 <= h_at <= P["wiggle"] + P["reset"] + 400 and h_took == [False, False], (round(h_at), h_took))
        pg.wait_for_function("!isPlaying && !sfxBusy()", timeout=20000, polling=20); pg.wait_for_timeout(200)
        pg.wait_for_function("!isPlaying && !sfxBusy() && !document.querySelector('.stp-stamp.lift')", timeout=15000, polling=20); pg.wait_for_timeout(300)   # (the 7 s guidance can begin as hint 2's 7.6 s line ends: it holds the stamps too)
        took3 = drag(pick, box_c); pg.wait_for_timeout(P["gone_at"] + 200)
        check("L2: after the line the right stamp is taken and solves the round (the mark printed, the box gone)", took3 and pg.evaluate("!!document.querySelector('.stp-mark.in') && !!document.querySelector('.stp-slot.gone')"))
        pg.screenshot(path=str(out / "l2_solved.png"))
        check("L2: no page error", not errs, errs[:3]); pg.close()
    b.close()
print(f"\n{'ALL PASS' if not fails else str(len(fails)) + ' FAIL'}")
sys.exit(1 if fails else 0)
