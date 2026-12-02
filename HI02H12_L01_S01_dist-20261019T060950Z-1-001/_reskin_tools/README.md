# Re-skin tooling — HI02H05_L03_S01 on the Ek-aur-Anek chrome

`HI02H12_L01_S01_dist/` was rebuilt on 2026-10-19 so its landing, header, buttons, dev nav,
phase-transition gate and end screen are the ones from
https://github.com/siddharthsharma-ctrl/Ek-aur-Anek (`HI02H11_L03_S01_poem.html`).

How the build is put together
- Base = the reference's CSS, body markup and engine JS (`2026.07.28t-r4-unified`).
- Ported into it = this lesson's four modules (QTYPE_RECAP, BUILD_PUNCT, EVIDENCE_QA, SORT_QTYPE/SORT_WORDS),
  their `ev*` helpers and CSS, plus card.json and the lesson's own audio/images.
- The three PHASE_TRANSITION journey-map slides were dropped from the card: the reference flow uses the
  engine's peek gate (Swiftie + "चलिए, साथ में करें!" + `vo_pt_*`) between rounds instead.
- The originals of `index.html`, `style.css`, `app.js` are in `../_before_reskin/`. Assets were only added,
  never overwritten, so restoring those three files restores the old game.

Title page (added 2026-10-19)
- The landing is the Figma "Title Page" frame (FLN-by-MJ, node 386:17):
  https://www.figma.com/design/R6YdoMpD5l2tL0rcT8pXiE/FLN-by-MJ?node-id=386-17
  It is built in the frame's own 1280x720 px and scaled once (1333/1280) onto the stage, so every element
  keeps the frame's placement and size. Assets are in `title_assets/` (copied into `assets/UI/title_*`);
  `title_assets_figma_render_1280x720.png` is Figma's own render, used as the visual target.
- The play button and the 🔊 chip are not in the frame; they keep their engine size and behaviour.
- The drifting star layer is switched off on the title page only (the frame's background already has its
  stars); it still runs on the end screen.
- Swiftie rests on the frame's "Hello" still and waves (new_landing_swiftee_anim.webp, frame 0 = that still)
  only while the landing greeting is sounding, then returns to the still the moment it stops.
- `python -I title_check.py ../HI02H12_L01_S01_dist/index.html title_assets_figma_render_1280x720.png out`
  checks every element's box against the frame, pixel-diffs against the Figma render, and logs Swiftie vs VO.

Story page (added 2026-10-20)
- Flow: title page -> शुरू करें -> the tutorial peek gate (pink "चलिए, शुरू करें!" + Swiftie peeking) -> the
  story page -> T1 (the three-marks recap) and on, unchanged.
- The story page is the Figma frame "html_Guided_instructions" (FLN-by-MJ, node 435:5):
  https://www.figma.com/design/R6YdoMpD5l2tL0rcT8pXiE/FLN-by-MJ?node-id=435-5
  build.py inserts it as slide T0 (type STORY_LISTEN, phase tutorial) and adds the module + the [story-fig] CSS.
  The tutorial card takes the frame's card geometry; inside it everything is in the frame's own px, scaled
  1333/1280 like the title page. Note: the picture's 4px grey stroke is OUTSIDE its 430x224 frame in Figma
  (the code export draws it inside); the frame's text starts with a space, which is kept (line 1 sits half a
  space right). Text = Noto Sans Devanagari SemiBold 24px, bundled as two woff2 subsets.
- Two beats on the one layout (added 2026-10-21): line 1 = frame 435:5, then line 2 = frame 476:198
  (https://www.figma.com/design/R6YdoMpD5l2tL0rcT8pXiE/FLN-by-MJ?node-id=476-198) — only the picture (and its
  crop) and the text block differ. One second (PACE.tail) after line 1's VO ends, its text fades out and
  picture 2 fades up over picture 1 from a slight zoom (0.65 s); line 2's VO starts once it has landed.
  आगे appears (pulsing, as on every page) only when line 2's VO has ended. The 🔊 chip is ignored during the
  turn and afterwards replays line 2.
- आगे on this page never shows the engine's greyed-out pill (2026-10-21): it is hidden while any story VO
  sounds — including a 🔊 replay — and appears live + pulsing when line 2's VO ends. Each line has its own
  watchdog (last word start + 10 s): a clip that never reports its end is stopped, so even then आगे opens live.
  story_check.py logs the pill frame by frame and simulates that stall.
- Card size, Swiftie and the 🔊 chip follow the reference game's T1/T2 (2026-10-21,
  https://hi-02-h04-l01-s01-dun.vercel.app/, measured on its 1333x750 stage): card 100,96 1133x562, Swiftie
  76,472 190x190 (its start_mascot.webp is the same Hello art as title_swiftie_hello.png), chip 202,606 58x58.
  The picture, text box and grid did NOT move (.sfig-in keeps the frame's place; only the clip grew). The card
  keeps the frame's look (12px #5A8FEE border, 40px x 1333/1280 corners, shadow) — only its box changed.
- Each line's text appears word by word: card data.beats[i].word_times holds each word's start in that
  line's clip, read against the clip's own currentTime.
- Assets are in `story_assets/` (copied into assets/UI, assets/Images, assets/Audio by build.py);
  `story_figma_render_1280x720.png` / `story2_figma_render_1280x720.png` are Figma's own renders of the two
  frames, used as the visual targets.
- The VO clips `vo_story_s1.ogg` / `vo_story_s2.ogg` are SYNTHESISED (edge-tts hi-IN-SwaraNeural, rate -15% to
  match the game's pace) — placeholders until the VO team records them. `python -I -X utf8 story_vo.py s1|s2`
  regenerates ONE line + its timings (needs edge-tts >= 7.3; 7.2.x gets HTTP 403). For a human recording: drop
  it in as `story_assets/vo_story_<line>.ogg`, run `python -I -X utf8 align_story_vo.py <line> --write`
  (faster-whisper word timestamps), then rebuild.
- `python -I -X utf8 story_check.py ../HI02H12_L01_S01_dist/index.html story_figma_render_1280x720.png
  story2_figma_render_1280x720.png out` checks the flow, both lines' word-vs-VO sync, the turn, when आगे
  appears, and at the end of each beat every element's box + the pixel diff vs that frame's Figma render.
- `../_before_story/` holds the dist's index.html / style.css / app.js from before the story page;
  `../_before_story_beat2/` from before line 2 was added (the one-line story page);
  `../_before_story_nav/` from before the "never a greyed-out आगे" change;
  `../_before_story_ref_layout/` from before the card / Swiftie / chip took the reference game's geometry.

Read-again page T0B "आइए वाक्य सुनें।" (added 2026-10-21)
- Flow: ... -> story page T0 -> T0B -> T1 (unchanged). Figma frame 488:190
  (https://www.figma.com/design/R6YdoMpD5l2tL0rcT8pXiE/FLN-by-MJ?node-id=488-190), type STORY_RELISTEN.
- The title (Noto Sans Devanagari SemiBold 64px) appears the moment the intro VO `vo_story_r0`
  ("अब इन्हीं वाक्यों को फिर से सुनते हैं।") starts to sound — on the clip's own clock, not the earlier "playing"
  event. When that line ends the sentence box comes in (0.5 s), and once it has landed (0.65 s) `vo_story_r1`
  reads the punctuated sentences (SemiBold 28px) with T0's word-by-word reveal. आगे appears live + pulsing only
  when that VO ends; the 🔊 chip is ignored until the sentences start, then replays them.
- The card is this frame's own (node 488:367, 2026-10-21 second pass: "this exact figma layout and placement"):
  96,106 1088x508 x 1333/1280 = 100,110.39 1133x529 on the stage, 64px corners — so it is shorter than T0's
  reference-sized card. Its content (.sfig-in: title, sentence box, grid) sits exactly on the frame's padding box.
  Swiftie (76,472 190x190), the 🔊 chip (202,606 58x58) and आगे (567.5,522) stay at T0's screen positions, as asked,
  so Swiftie and the chip overhang this card's bottom-left edge a little more than on T0. The grid nodes 488:368 /
  488:369 land exactly where T0's 435:180 / 435:181 do.
- The sentence box and its text follow the frame as updated in Figma on 2026-10-21 afternoon (third pass: "the exact
  same dialoguebox ... and the updated text"): node 488:371 is, in the frame's fifth version (2026-10-21 evening),
  683x219 at 191,144 (centred on 532.5) with its 4px stroke OUTSIDE (render 691x227 at 187,140) and 20px corners
  (24px on the stroke's outer edge), and the title's centre moved to y 62.5, then to 65.5 in the sixth version
  (fourth version: box 636x234 at 214,129, title centre 59.5 — render archived as `*_v3_2026-10-21.png`, build in
  `../_before_relisten_box2/`; fifth: render `*_v4_2026-10-21.png`, build in `../_before_relisten_title/`); node 488:374 is
  631x280 centred on 532.5, bottom-aligned on y 369, four lines — the frame's fourth version (2026-10-21 evening)
  put "चिंटू" back at the start of the first sentence and widened the text block; the third version's render and
  clip are archived as `*_v2_2026-10-21.*`. The frame's first sentence has a space before its danda ("है ।”"):
  that danda is its own word span, timed with "है" (story_vo.py gives a punctuation-only token the previous word's
  time), so the page shows exactly the frame's text. The earlier box (552x205 at 256,134) and text are in the
  archived render `relisten_figma_render_1280x720_v1_2026-10-21.png` and clip `vo_story_r1_v1_2026-10-21.*`.
  Sentence line height is set to 37px: the font's normal is 1.304em and Figma rounds 28 x 1.304 to 37, Chrome to 36
  (the title's 83px is the same in both).
- T0 and T0B share helpers in app.js (sfigMount / sfigLine / sfigNarrate); T0's output was checked identical.
- Both clips are SYNTHESISED like T0's (`story_vo.py r0|r1`; `align_story_vo.py r0|r1`). For r1 the
  synthesiser's word starts are the right ones: whisper puts a few words that follow a long pause inside the
  silence (checked against the clip's energy).
- `python -I -X utf8 relisten_check.py ../HI02H12_L01_S01_dist/index.html relisten_figma_render_1280x720.png out`
  checks the timing (in-page, every frame), the card vs the frame and Swiftie/chip/आगे vs T0, the frame's
  geometry/line breaks/fonts, and pixel diffs vs Figma's render over the title + box and over the whole card (less
  Swiftie/chip/आगे; there it counts only SOLID diffs, since a 1-px anti-alias line along the border's edges is
  expected). `../_before_story_relisten/` holds the files from before T0B; `../_before_relisten_card/` from before
  T0B's card took the frame's box (it had T0's); `../_before_relisten_box/` (plus that version's vo_story_r1.ogg)
  from before the sentence box, text and VO followed the updated frame; `../_before_relisten_text3/` from before the
  text took the frame's fourth version ("चिंटू" back, wider text block).

Three-marks recap T1 "ये हैं तीन विराम चिह्न" (replaced 2026-10-24)
- Flow: ... -> T0B -> T1 -> T2 (unchanged). Figma frame 508:2
  (https://www.figma.com/design/R6YdoMpD5l2tL0rcT8pXiE/FLN-by-MJ?node-id=508-2), type MARKS_RECAP, in place of the
  ported QTYPE_RECAP cards (that module stays in app.js, unused; its clips vo_rc_* stay in assets/Audio, unreferenced).
- The card, grid, Swiftie (76,472 190x190) and 🔊 chip (202,606 58x58) are T0B's: the frame's card is the same box
  (96,106 1088x508, 64px corners, so the .sfig-round rules apply unchanged) and Swiftie + chip were asked to stay where
  the earlier pages have them (the frame's own Swiftie is 245px at 35,415). आगे is not in the frame and the rows fill the
  card down to the third example, so it is centred in the gap under the card (567.5,650 198x90 on the stage): T0's place
  for it (522, inside the card) would sit on "सवाल पूछने पर".
- Everything else is the frame's, in .sfig-in's frame px (= card px - 12): the title (node 508:184, Noto Sans Devanagari
  SemiBold 64px, centred on 544.5,64.5); the marks' boxes 93x90 at 166,127 / 256 / 385 with their 4px stroke OUTSIDE
  (render 101x98 at 162,123 ...) and 10px corners; the marks 64px centred on 209.5,174.5 / 212.5,304.5 / 212.5,438.5 —
  node 512:3 is "। " with a trailing space that Figma does NOT count when centring (the render's danda sits on the
  node's centre), so it is dropped; names / uses (520:260-262, 514:8, 517:24, 517:25) 28px #012F76 centred on x 372.5 /
  372.5 / 380.5 and 633.5, tops 148 / 275 / 414 and 148 / 278 / 414; the yellow boxes (514:12, 518:26, 519:28) #FFF1B6 at
  790,143 163x49 / 790,274 262x49 / 790,405 191x49, 8px corners, their 22px text 7 / 8 / 9 px from the top (8 / 9 / 10
  here, see fonts); node 514:10 " रीना स्कूल गई ।" keeps its leading space, which Figma counts (as on T0's first line).
- Fonts: the labels are "Baloo Bhai 2 SemiBold" in the frame — a font with NO Devanagari glyphs — so Figma renders them
  in its Noto Sans Devanagari fallback at SemiBold (of 400/500/600/700 only 600 reproduces the render's glyph widths,
  and pixel-matching the render over weight x word-spacing x nudge picks 600 too): they use the bundled 'Story Noto Sans
  Devanagari' 600. What Baloo Bhai 2 still sets: the LINE BOX (1.714em: 48px at 28px = the nodes' height, 38px at 22px;
  Noto's own "normal" puts the glyphs 6px / 4.5px too high) and the SPACES (its space is 2px narrower than Noto's at
  both sizes -> word-spacing:-2px; without it the uses come out 5-6px too wide). The examples' glyphs sit 1px lower in
  the render than Chrome's centring of the 38px box, hence tops 8 / 9 / 10. Result: every text's ink within 1px of the
  render, 14 solid differing pixels over the whole card.
- Timing: the title appears the moment the intro clip starts to sound (as T0B's); 0.7 s after it ends the nine beats
  follow — for each mark its name (the box + mark pop in as the clip starts), its use, its example (the yellow box pops
  in as the clip starts) — each text word by word on its clip's clock (sfigNarrate), 0.3 s between beats and 0.7 s
  before the next mark (~27 s in all). आगे only ever shows live, when the last example has been read; the 🔊 chip is
  ignored while the marks are being read (state.demoRunning) and afterwards reads the three marks again from the first
  (boxes staying, words re-arriving), with आगे hidden meanwhile.
- VO: ten SYNTHESISED clips (`python -I -X utf8 recap_vo.py recap all|<line>` with edge-tts >= 7.3 in a venv — the same voice
  and pace as the story pages; the synthesiser's ~1.1 s tail of silence is cut to 0.3 s) in recap_assets/ -> assets/Audio/
  vo_recap_*.ogg: intro "आइए समझते हैं कि कौन-से चिह्न का प्रयोग कब किया जाता है ।", then per mark the name ("पूर्ण विराम"),
  the use ("बात पूरी होने पर") and the example ("उदाहरण- रीना स्कूल गई ।" — SAYS "उदाहरण-", SHOWS the sentence; the shown
  words' times are the synthesiser's boundaries, a punctuation-only token "।" / "?" showing with the word before it).
  Placeholders until the VO team records them. The lesson already has human clips of the three names (vo_nm_purn /
  vo_nm_alp / vo_nm_prashn) — not used, so that the page keeps one voice until everything is recorded; to use them,
  point the three name parts at those ids in build.py and give them timings. For a human recording: drop it in as
  recap_assets/vo_recap_<line>.ogg, `python -I -X utf8 align_story_vo.py recap_<line> --write`, rebuild.
- `python -I -X utf8 recap_check.py ../HI02H12_L01_S01_dist/index.html recap_figma_render_1280x720.png out` checks the
  timing in-page every frame (title vs the intro, every beat's box and words vs its clip, the breaths, the two chip
  taps, आगे, the replay, आगे -> T2), the card / Swiftie / chip / आगे boxes, every element vs the frame, the fonts, each
  text's ink vs the Figma render and the pixel diffs. `recap_figma_render_1280x720.png` is Figma's own render of the
  frame. `../_before_recap_fig/` holds the dist's three files from before (T1 = the ported QTYPE_RECAP cards).

Run-on sentence demo T2 "सुनो यह वाक्य बिना रुके पढ़ा गया ।" (replaced 2026-10-24)
- Flow: ... -> T1 -> T2 -> T3 (unchanged; T3 / T4 are still the ported BUILD_PUNCT auto demos). Figma frame 519:32
  "G3 guided story question" (https://www.figma.com/design/R6YdoMpD5l2tL0rcT8pXiE/FLN-by-MJ?node-id=519-32), type
  PUNCT_DEMO, in place of the ported BUILD_PUNCT auto demo on this slide (its data — "रीना स्कूल गई वह खुश थी" with two
  dandas, vo_demo_q / vo_ro_d1 / vo_d1_explain / vo_ok_d1 / vo_d1_conclude — is no longer used; the clips stay in assets/Audio).
- The frame has NO card: its title bar, picture, sentence bar and mark tiles sit on the plain #F2F7FA stage. So the
  tutorial card loses its box (.sfig-full: no border, no background, the stage's padding 0) and .sfig-in is the whole
  1280x720 frame x 1333/1280. No standing Swiftie and no 🔊 chip on this page (2026-10-25, as asked — the first build
  kept T0's, which put two Swifties on screen and the wing over the first tile): the frame's only Swiftie is the head in
  its title bar. There is no आगे: the page advances by itself.
- Everything else is the frame's, in frame px: the title bar group 519:206 (36,26 1244x120, drop shadow 0 4px 2px
  25%): the pill 519:208 (3.897,18 1214.103x84, #CBE8FF, 4px white border INSIDE, stadium), its text 519:209 (32px,
  left-aligned at 139.55,18 in the pill, Baloo Bhai 2's 55px line box and -2px spaces; its trailing space not counted)
  and the Swiftie head 519:211 (116.513x120, #61D0FE, 5px #FDF9E9 ring inside, stadium, clipping the frame's 165px
  "Happy" bitmap at -16,5 — bundled as assets/UI/demo1_head.webp; it is not one of the engine's head poses); the picture
  box 521:285 (197,211 144x139, 2.386px #D5D8DF border inside, 14.316px corners) with "image 228" (80.052x120 at 227,221
  — a different girl from the lesson's img_school, bundled as assets/Images/img_demo1_girl.webp); the sentence bar
  519:218 (365,211 719x139, the same box, clipping), its text 519:223 (64px, a 479-wide centred box at 100,18 in the
  bar, Baloo Bhai 2's 110px line box, -4px spaces) and the empty slot 520:231 (59x100 at 583,20 in the bar, #FFF1B6,
  8px corners, 2px dashed rgba(86,86,86,.85) inside — an SVG stroke, dashes 10 on / 5 off as measured on the render,
  since a CSS dashed border's dashes cannot be set); the tiles (group 521:287): a #D9D9D9 base 227x169 at 197 / 527 /
  857, 443 (13.31px corners) under a white face 223x161 at +2,+2 (2.386px #D5D8DF border inside, 14.316px corners),
  the mark (64px Noto SemiBold, centred on 308.5,501.5 / 640.5,492.5 / 970.5,502.5 — 520:263's trailing space not
  counted) and the name (28px, centred on 310.5 / 640.5 / 970.5, tops 543 / 544 / 544, 48px line box, -2px spaces).
  All strokes on this frame are INSIDE their boxes (checked on the render). Pixel diff vs the render: 0.29% of the
  frame differs (glyph anti-aliasing), no solid differences.
- Timing: the title bar appears the moment the intro clip ("आइए कुछ वाक्यों के उदाहरण से समझते हैं ।") starts to sound;
  0.5 s after it ends the picture, the bar (with its empty slot) and the tiles come in, and once landed (0.65 s) the
  sentence "रीना स्कूल जा रही है" is read without a pause, its words arriving one by one with the clip; the moment that
  clip ends the slot blinks for 3.5 s (data.blink_ms) — three slow blinks of 1.17 s (2026-10-25; it was seven of 0.5 s);
  then "पूर्ण विराम" sounds while its tile is tapped for the child (the face presses down and comes back, its colours
  unchanged — no blue ring, 2026-10-25) and the other two go dim (the engine's faded look); 0.4 s after that line the
  mark lands in the slot, its INK on the slot's centre: Noto's danda sits 2.89px right of and 4.49px above its own
  line box's centre, so the module measures that offset from the font (canvas measureText) and shifts the mark by it,
  and the highlight's grow scales about the same point (the first build centred the line box, leaving the danda 2.5px
  right and 4.5px high); 0.7 s later the sentence is read again, "रीना स्कूल जा रही है, पूर्णविराम।", every tile dim,
  each word highlighted (yellow) as it is read and then the mark (blue ring, the mark grows); 1.5 s after that clip
  (data.hold_ms) the slot's box goes — the mark stays in the sentence — and 0.6 s later the page advances to T3 by
  itself. Each clip has the watchdog of the other Figma pages.
- VO: four SYNTHESISED clips (`python -I -X utf8 recap_vo.py demo1 all|<line>`, the same voice, tails trimmed) in
  demo1_assets/ -> assets/Audio/vo_demo1_*.ogg: intro, sent ("रीना स्कूल जा रही है", 5 word times), purn ("पूर्ण विराम";
  the lesson's human vo_nm_purn says the same and could replace it — see T1's note on keeping one voice), full
  ("रीना स्कूल जा रही है, पूर्णविराम।": 5 word times + the mark's). Placeholders until recorded; for a human recording:
  drop it in as demo1_assets/vo_demo1_<line>.ogg, `align_story_vo.py demo1_<line> --write`, rebuild.
- `python -I -X utf8 demo_check.py ../HI02H12_L01_S01_dist/index.html demo1_figma_render_1280x720.png out T2` checks the
  whole timeline in-page every frame (bar vs the intro, the boxes, the words vs the clip, the blink's length, pace and
  silence, the tap — colours unchanged — and the dimming, the mark, the second reading's highlights vs the clip, the box
  going, the self-advance to T3, no आगे), no Swiftie / chip, every element vs the frame, the fonts, each text's ink vs
  the render, the pixel diffs, and the danda's ink centred in the slot when landed and when highlighted.
  `../_before_demo_fixes/` holds the dist's three files from before the 2026-10-25 fixes. `demo1_figma_render_1280x720.png` is Figma's own render of the frame.
  `../_before_demo_fig/` holds the dist's three files from before (T2 = the ported BUILD_PUNCT auto demo).
- Later 2026-10-27, T2 re-pointed at the Figma frame 656:2 ([demo1-pinki]; asked: "replace the text and the image asset on that
  page with this exact as shown in this figma reference and apply the exact same animations and the same effects, make the new
  VOs accordingly; rest exactly the same"). The user's 1280x720 render of 656:2 (now demo1_figma_render_1280x720.png; the 519:32
  render kept as demo1_figma_render_1280x720_v1_2026-10-24.png) is 519:32's to the pixel — title bar, tiles, slot, boxes — except
  two things (2.02 % of the frame): the sentence, "पिंकी स्कूल जा रही है" (its ink 461..944 on the render; the browser shapes it
  the same width within 2 px, but in the old box every word sat 3.5 px right of the render's — the frame's text box is 3.5 px
  further left, so data.layout.sent_x = 96.5 in the bar, the same centred 479 width), and the picture, the girl in uniform
  walking (ink 229..308 x 214..344). The Figma connector had no authorization in this session, so the picture is CUT FROM THE
  RENDER at 1x — the only source to hand — at its ink's box plus a 1 px white margin on the left, right and bottom (the top is
  flush with the picture box's border), 82x132 px on the box's own white, stored lossless as img_demo1_girl.webp (the 519:32
  girl, 320x480 with transparency, is in `../_before_demo1_pinki/demo1_assets/`); build.py gives T2 data.layout.img =
  [228, 214, 82, 132] (frame px, the module's T3 hook) in place of the CSS's 227,221 80.052x120 box. On a stage wider than
  1280 px that picture is upscaled — re-cut it from Figma's own asset (export "image" at 2x+) once the connector is authorized,
  the same way T3's / T4's were. recap_vo.py: demo1's sent / full lines are the new sentence ("पिंकी स्कूल जा रही है" /
  "पिंकी स्कूल जा रही है, पूर्णविराम।"), re-made (edge-tts 7.3.1 — 7.2.8 was installed and is refused with HTTP 403; upgraded);
  the intro and "पूर्ण विराम" clips are untouched, as is everything G1 / T3 / T4 share with T2 (the head bitmap, vo_demo1_purn,
  the intro). demo_check.py's T2 entry: the new picture box and first word. Nothing else in the file changed (index.html's
  T2 data and the three demo1 assets only). demo_check.py T2 against the new render: all pass — the picture box within 0.44 px,
  the sentence's ink within 0.5 px of the render's (size within 1), 0 solid pixel differences over the whole frame; T3 and
  T4 all pass; smoke 47/47; gate_check all pass. `../_before_demo1_pinki/` holds the dist's three files, build.py,
  recap_vo.py, demo_check.py, the 519:32 render and the old demo1_assets/.

Run-on sentence demo T3 "तुम्हारा नाम क्या है" (replaced 2026-10-25)
- Flow: ... -> T2 -> T3 -> T4 (unchanged; T4 is still the ported BUILD_PUNCT auto demo). Figma frame 521:288 "5 T3"
  (https://www.figma.com/design/R6YdoMpD5l2tL0rcT8pXiE/FLN-by-MJ?node-id=521-288), PUNCT_DEMO like T2, in place of the
  ported auto demo on this slide (its data — "तुम्हारा क्या नाम है" with vo_demo_q / vo_ro_d2 / vo_d2_explain / vo_ok_d2 /
  vo_d2_conclude / vo_mk_prashn — is no longer used; the clips stay in assets/Audio).
- The frame is T2's to the pixel except three things (the two renders differ only inside x 225..936, y 215..341):
  the sentence 521:300 "तुम्हारा नाम क्या है" (its 479-wide text box at 120,18 in the bar, not 100), the picture "image
  229" 523:318 (a boy, 130x128 at 204,215 — bundled as assets/Images/img_demo2_boy.webp) and the correct mark, "?".
  The title bar (text and its Swiftie head — byte-for-byte T2's bitmap, so demo1_head.webp is reused), the picture
  box, the sentence bar, the slot and the three tiles are T2's. The module takes the two differing boxes from
  data.layout (sent_x; img [x, y, w, h], frame px); T2's data has no layout, so T2 keeps the CSS's 519:32 boxes and
  is unchanged. Everything from T2's 2026-10-25 fixes holds here too: no standing Swiftie or 🔊 chip, three slow
  blinks, no blue on the tapped tile, the mark's INK centred in the slot (the "?" is measured the same way as the danda:
  its ink sits 7.5px above its line box's centre).
- Flow = T2's, step for step: the title bar on the intro line; the picture, bar and tiles; "तुम्हारा नाम क्या है" read
  without a pause, word by word; the slot blinks 3.5 s; "प्रश्नवाचक चिह्न" sounds as its tile (the third) is tapped and the
  other two dim; the "?" lands in the slot; the sentence is read again with the mark named, each word and then the "?"
  highlighted as they are read; 1.5 s later the slot's box goes and the page moves on to T4 by itself (no आगे).
- VO: four SYNTHESISED clips (`python -I -X utf8 recap_vo.py demo2 all|<line>`, T2's voice, tails trimmed) in
  demo2_assets/ -> assets/Audio/vo_demo2_*.ogg: intro = the title bar's own line, "सुनो, यह वाक्य बिना रुके पढ़ा गया ।"
  (T2's intro, "आइए कुछ वाक्यों के उदाहरण से समझते हैं", opens the examples, so it is not repeated here; the lesson's
  human vo_demo_q says this same line and could replace it); sent "तुम्हारा नाम क्या है" (4 word times); prashn
  "प्रश्नवाचक चिह्न" (the human vo_nm_prashn says the same); full "तुम्हारा नाम क्या है? प्रश्नवाचक चिह्न।" (4 word times + the
  mark's 2). The "?" in the second reading makes the synthesiser pause ~1 s before naming the mark; its pitch on
  "क्या है?" is the same falling contour as the run-on's (normal for a Hindi क्या-question) — a human recording can
  give it more question colour. Placeholders until recorded (`align_story_vo.py demo2_<line> --write` after a recording).
- `python -I -X utf8 demo_check.py ../HI02H12_L01_S01_dist/index.html demo2_figma_render_1280x720.png out T3` runs T2's
  checks against this frame (its picture and sentence boxes, the third tile tapped, the "?" centred, the self-advance to
  T4). `demo2_figma_render_1280x720.png` is Figma's own render of the frame. `../_before_demo2_fig/` holds the dist's
  three files from before (T3 = the ported BUILD_PUNCT auto demo).
- Later 2026-10-27, T3's picture replaced ([demo2-girl]; asked: "replace the image with this image, rest keep everything exactly
  the same"): the user's PNG, a girl in a pink dress waving, 90x135 with transparency (its ink 84x130), stored lossless with its
  alpha (exact) as demo2_assets/img_demo2_girl.webp -> assets/Images/, a new asset id (img_demo2_girl) in T3's data; the boy's
  file stays in the dist unused. Placed at its NATIVE size, its ink centred in the picture box's interior (2 px above and below):
  data.layout.img = [223, 214, 90, 135] frame px (the frame's "image 229" box was 204,215 130x128 — the boy filled the box's
  height; the girl is portrait, so the box takes her shape). At 1x it is upscaled on stages wider than 1280 px, like T2's. The
  render demo2_figma_render_1280x720.png (the visual target) now carries the girl in the boy's place — the interior painted
  white, the PNG composited at 223,214 — and the 521:288 render is kept as demo2_figma_render_1280x720_v1_2026-10-25.png.
  demo_check.py's T3 entry: the new picture box. Text, clips, timings, flow untouched. demo_check.py T3: all pass (the picture
  box within 0.44 px, the sentence within 0.5 px, 2 solid pixel differences); smoke 47/47. `../_before_demo2_girl/` holds the
  dist's three files, build.py, demo_check.py, the 521:288 render and the old demo2_assets/.

Run-on sentence demo T4 "मेरे पास आम केला सेब और संतरा है ।" (replaced 2026-10-25)
- Flow: ... -> T3 -> T4 -> the engine's peek gate ("चलिए, साथ में करें!") -> G1 (unchanged: the old T4 crossed the same gate
  into the guided round). Figma frame 523:320 "6 T4" (https://www.figma.com/design/R6YdoMpD5l2tL0rcT8pXiE/FLN-by-MJ?node-id=523-320),
  PUNCT_DEMO like T2 / T3, in place of the ported auto demo on this slide (its data — "मेरे पास आम केला और सेब हैं" with
  vo_ro_d3 / vo_d3_explain / vo_ok_d3 / vo_d3_conclude / vo_mk_alp — is no longer used; the clips stay in assets/Audio).
- The frame keeps T2's title bar (its head bitmap again byte-for-byte demo1_head.webp) and tiles, and changes the rest:
  the picture box 523:334 moves to 144,211 and "image 230" (fruit, 144x96 at 144,229, drawn over the box; bundled as
  assets/Images/img_demo3_fruits.webp); the sentence bar 523:331 is 312,211 824x139; the sentence 523:332 is 50px in an
  893-wide centred box at -34,33 of the bar, "मेरे पास आम    केला    सेब और संतरा है ।" — a run of FOUR spaces after
  "आम" and after "केला", where the two 33x38 slots 523:333 / 524:352 sit (286,76 and 417,76 of the bar; #FFF1B6, 8px
  corners, 2px dashed stroke inside), and the sentence already ends with its danda. Their dashes are not T2's 10/5:
  Figma centres two dashes on each side — measured on the render, [margin, dash, gap, dash, margin] = 5,10,8,10,5 on
  the 38px sides and 4.5,9.5,5,9.5,4.5 on the 33px sides — so these slots draw one dashed line per side with those
  runs (the corners stay open, as in the render) over a solid rounded ring that only shows while the slot is lit.
  With that the slots are part of the pixel diff (T2/T3 leave their big slot's ring out): 0 solid differences.
- The 50px text, matched word by word against the render: Baloo Bhai 2's spaces are 3px narrower than Noto's at this
  size (word-spacing -3px), its line box puts the glyphs where an 84px one does, and the space before the closing
  danda is 4.5px narrower again (sentence.nudge pulls the danda in) — then every word's ink is within 1px of the render.
- Module: data.slots (each slot's box + dash runs), sentence.gaps / gap_spaces (the runs of spaces), sentence.nudge,
  mark_size (the comma at the sentence's 50px), mark_stagger_ms, full.targets and layout.{pic_x, bar, sent} are all
  optional; T2 and T3 have none of them and run exactly as before (checked).
- Flow = T2's, step for step, with two slots: the title bar on the intro line; the picture, bar and tiles; the sentence
  read without a pause, word by word; BOTH slots blink 3.5 s with the very same animation, started and stopped in the
  same frame; "अल्प विराम" sounds as its tile (the middle one) is tapped and the other two dim; a comma lands in each
  slot, left then right 0.3 s apart, its ink centred; the sentence is read again naming each comma where it sits —
  "मेरे पास आम, अल्पविराम, केला, अल्पविराम, सेब और संतरा है।" — each word lit as it is read and each slot lit while its
  "अल्पविराम" is spoken (full.targets: w0 w1 w2 s0 w3 s1 w4 w5 w6 w7); 1.5 s later both slots' boxes go (the commas stay)
  and the page moves on by itself (no आगे) through the round gate to G1.
- The gate after T4 (2026-10-25): the engine's round gate, unchanged — the blur, the peeking Swiftie
  (assets/UI/peeking.webp, its silent peek ~4.2 s), then "चलिए, साथ में करें!" in pink as vo_pt_guided sounds
  ("बहुत बढ़िया! अब हम साथ मिलकर शुरू करते हैं। चलिए, साथ में करें!"), then G1 when the VO ends. The engine shows each
  round's gate once per load, so a second run of T4 in the same load (the dev nav's list) used to go straight to G1;
  PUNCT_DEMO now clears the next round from `_gatedPhases` when its page ends at a round boundary (only T4 does), so
  T4's end crosses the gate every time. A child's run is unchanged (T4 ends once). smoke.py checks the gate after T4
  in the real flow (peek, then VO + title, then G1; no other gate since T1) and on two T4 runs from the dev nav.
  The dev nav's ▶ and its list still jump straight to a page (no gate), as before. `../_before_t4_gate/` = before.
- VO: four SYNTHESISED clips (`python -I -X utf8 recap_vo.py demo3 all|<line>`, T2's voice, tails trimmed) in
  demo3_assets/: intro = the title bar's line (as T3's), sent "मेरे पास आम केला सेब और संतरा है ।" (8 word times, the
  danda shown with "है"), alp "अल्प विराम" (the lesson's human vo_nm_alp says the same), full as above (10 times).
  Naming each comma in place is a choice: the alternative is T2's literal pattern, the sentence read with its pauses
  and "अल्पविराम" once at the end (both slots lit then) — a VO / one-line data change. Placeholders until recorded.
- `python -I -X utf8 demo_check.py ../HI02H12_L01_S01_dist/index.html demo3_figma_render_1280x720.png out T4` — T2's
  checks plus: two slots, blinking in lockstep with one animation; both marks landing in order and centred; each slot
  lit while its comma is named; the gate into G1. `demo3_figma_render_1280x720.png` is Figma's own render of the frame.
  `../_before_demo3_fig/` holds the dist's three files from before (T4 = the ported BUILD_PUNCT auto demo).

First sentence the child punctuates, G1 "राजू गेंद से खेल रहा था" (replaced 2026-10-25)
- Flow: ... -> T4 -> the round gate ("चलिए, साथ में करें!", unchanged) -> G1 -> G2 (unchanged). Figma frame 525:354 "7 G1"
  (https://www.figma.com/design/R6YdoMpD5l2tL0rcT8pXiE/FLN-by-MJ?node-id=525-354), type PUNCT_PICK = the PUNCT_DEMO module's
  tap mode (an alias in SlideModules; answerable, "mcq"), in place of the ported BUILD_PUNCT builder on this slide (its data —
  "राजू खेल रहा था उसकी गेंद खो गई" with two dandas, vo_build_q / vo_ro_g1 / vo_ok_g1 / vo_bp_* — is no longer used; the clips
  stay in assets/Audio). G2 onwards are still the ported builders.
- As asked: the title bar and its text appear exactly as on T4 (the bar comes in as its VO starts to sound), with this
  frame's line "वाक्य सुनिए और सही चिह्न लगाइए ।" as text and VO; the question and the options appear exactly as on T3 (the
  picture, the sentence bar with its empty slot and the three tiles come in, the sentence is read without a pause, word by
  word, then the slot's three slow blinks). From the moment the sentence has been read the tiles are the CHILD's: a wrong
  one wiggles — the engine's own wrong-answer shake (wgNo, one --fx-beat = 0.4 s) with its soft buzz — its colours
  unchanged, and stays tappable (no grey-out, no hint VO); the right one (पूर्ण विराम) is pressed, the other two dim, its
  mark lands in the yellow slot at once (ink-centred, as on T2) as its name sounds, with the engine's correct chime +
  confetti; 1 s (PACE.tail) after the name the page moves on to G2 by itself. No आगे, no standing Swiftie, no 🔊 chip.
- The frame is drawn on the whole stage like T2-T4, so mountSlide mounts PUNCT_PICK in the teaching frame (the engine
  header hidden) although its phase stays "guided" — the round gate, telemetry (question_started / question_answered /
  answer_wrong / punct_build_done with the wrong-tap count) and the engine's idle reminder still treat it as guided. The
  reminder (once per slide, after ~7 s of quiet with the tiles live) re-reads the sentence, each word highlighted as it
  is read; a tap cuts it short.
- The frame is T3's except: the title bar's text (its head is byte-for-byte demo1_head.webp again); the picture "image
  231" (a boy with a football, 124x124 at 207,219 — bundled as assets/Images/img_g1_boy_ball.webp); the sentence 525:366
  (64px, a 522-wide centred box at 60,18 in the bar — layout.sent); and two tiles: the first base 525:371 is 1px taller
  (197,442 227x170) and the middle tile 525:374 / 525:375 is 4px wider (base 525,443 231x169, face 527,445 227x161) —
  layout.tiles moves those boxes and keeps each mark and name on its frame centre. Followed the frame there (the ask was
  "the exact same layout as shown in this figma reference"); dropping layout.tiles from G1's data gives T3's tiles exactly.
  Pixel diff vs the render: 0.25% of the frame differs (glyph anti-aliasing), no solid differences; every box within
  0.5 px.
- VO: two SYNTHESISED clips (`python -I -X utf8 recap_vo.py g1 all|<line>`, T2's voice) in g1_assets/ -> assets/Audio/
  vo_g1_*.ogg: intro "वाक्य सुनिए और सही चिह्न लगाइए ।" and sent "राजू गेंद से खेल रहा था" (6 word times). The name on the right
  tap is T2's vo_demo1_purn ("पूर्ण विराम"). Placeholders until recorded (`align_story_vo.py g1_<line> --write` after a
  recording).
- `python -I -X utf8 pick_check.py ../HI02H12_L01_S01_dist/index.html g1_figma_render_1280x720.png out G1` checks the timeline
  in-page every frame (bar vs the intro, the boxes, the words vs the clip, the blink, the tiles going live and no earlier),
  the wrong taps (wiggle, colours, attempts, no mark), the right tap (press, dim, mark at once, the name, G2 a beat later, no
  gate, no आगे), the signals, the idle reminder, no header / Swiftie / chip, every box vs the frame, the fonts, each text's
  ink vs the render, the pixel diff, and the danda's ink centred in the slot. `g1_figma_render_1280x720.png` is Figma's own
  render. demo_check.py T4 now expects G1 to be this page after the gate; smoke.py taps it (two wrong tiles, then the
  right one) and drives the BUILD_PUNCT builder on G2 instead; the older checks' "no story styling past the Figma pages"
  step now mounts G2 (G3 since G2 became a Figma page). `../_before_g1_fig/` holds the dist's three files and build.py
  from before (G1 = the ported builder).
- Later 2026-10-27, G1 re-pointed at the Figma frame 656:66 ([g1-pinki]; asked: "replace the text and the image asset on that
  page with this exact as shown in this figma reference and apply the exact same animations and the same effects, make the new
  VOs accordingly; rest exactly the same"). The user's 1280x720 render of 656:66 (now g1_figma_render_1280x720.png; the 525:354
  render kept as g1_figma_render_1280x720_v1_2026-10-25.png) against the old one: the title bar, the tiles' bases and the third
  tile identical; the sentence "पिंकी गेंद से खेल रही थी" (ink 416..969, 553 wide — wider than the old 522 text box, and a
  line that overflows its box is START-aligned, not centred (the first build put it 17 px right): data.layout.sent is now 560
  wide at x 47.5 in the bar, its centre 692.5 on the render's ink, 64px as before), the slot 29 px further right (977..1035 = x 612 in the
  bar: data.layout.slot, the module's G2 hook), the picture — the girl with the ball (ink 208..330 x 214..343), CUT FROM THE
  RENDER at 1x (the Figma connector still unauthorized) at that box plus a 1 px white margin left / right / bottom (the top
  flush with the box's border), 125x131 lossless as g1_assets/img_g1_girl_ball.webp, a new asset id (img_g1_girl_ball; the
  boy's file stays in the dist unused), data.layout.img = [207, 214, 125, 131] — and the first tile's white face, whose top edge
  is 1 px higher on this frame (face [199, 444, 223, 162]; its bottom and sides, and the base, as before). recap_vo.py: g1's
  sent line is the new sentence, re-made (6 word times); the instruction clip and the name on the right tap (vo_demo1_purn) are
  untouched, and so is G2, which plays G1's instruction. pick_check.py's G1 entry: the new picture box, slot, sentence centre,
  first word, first face, ink region and the slot's own region. Flow, timings, wrong-tap wiggles, the engine's idle reminder: as
  before. pick_check.py G1 against the new render: all pass — the picture, slot and tile boxes within 0.5 px, the sentence's
  ink centre on the render's (0.0 px; size within 2), 0 solid pixel differences over the whole frame; smoke 47/47; gate_check
  all pass. `../_before_g1_pinki/` holds the dist's three files, build.py, recap_vo.py, pick_check.py, the 525:354 render and
  the old g1_assets/.

Second sentence the child punctuates, G2 "तुम कहाँ जा रहे हो" (replaced 2026-10-25)
- Flow: ... -> G1 -> G2 -> G3 (unchanged). Figma frame 600:197 "8 G2"
  (https://www.figma.com/design/R6YdoMpD5l2tL0rcT8pXiE/FLN-by-MJ?node-id=600-197), PUNCT_PICK like G1, in place of the ported
  BUILD_PUNCT builder on this slide (the same sentence and mark; its vo_ro_g2 / vo_ok_g2 clips stay in assets/Audio, unused).
  The प्रश्नवाचक चिह्न tile is the right one; flow, taps, wiggle, idle reminder and self-advance exactly as G1.
- The frame's title bar is T4's to the pixel (the render's band is identical to T3's / T4's) — its TEXT too, "सुनो यह वाक्य
  बिना रुके पढ़ा गया ।" — while the line it plays is G1's instruction "वाक्य सुनिए और सही चिह्न लगाइए ।" (vo_g1_intro, played
  again). Both as asked ("title bar and its text … exactly as Page 6 T4, along with the VO वाक्य सुनिए …"), so on this page
  the bar and its VO say different things (as on T2); to show G1's line instead, set G2's band_hi to gl["intro"]["shown"].
- The frame is T3's except the middle row: the sentence 600:209 (64px, T3's 479-wide box at 120,18 — layout.sent_x), the
  picture "image 239" 601:227 (a boy with a school bag, 102x136 at 218,213, drawn over its box; bundled as
  assets/Images/img_g2_boy_bag.webp) and the empty slot 600:210, 10px left of T3's (573,20 in the bar — layout.slot, new).
  The tiles are T3's exactly (G1's 1-4px tweaks are not in this frame). Pixel diff vs the render: 0.28% of the frame
  differs (glyph anti-aliasing), no solid differences; every box within 0.5 px; the "?" ink-centred in the slot.
- VO: one SYNTHESISED clip, the sentence (`python -I -X utf8 recap_vo.py g2 sent`, g2_assets/vo_g2_sent.ogg, 5 word times);
  the name on the right tap is T3's vo_demo2_prashn ("प्रश्नवाचक चिह्न"). Placeholder until recorded.
- `python -I -X utf8 pick_check.py ../HI02H12_L01_S01_dist/index.html g2_figma_render_1280x720.png out G2` (G1's checks on
  this frame; G3 next). smoke.py taps G2 too (a wrong tile, then "?") and drives the BUILD_PUNCT builder on G4 instead (two
  marks, through the round gate to P1); the older checks' "no story styling past the Figma pages" step now mounts G3.
  `../_before_g2_fig/` holds the dist's three files and build.py from before (G2 = the ported builder).
- Later 2026-10-27, G2's picture replaced ([g2-girl]; asked: "replace the image with this image, rest keep everything exactly the
  same"): the user's PNG, a girl in a pink dress with a yellow bag, 88x132 with transparency (its ink 84x127), stored lossless
  with its alpha (exact) as g2_assets/img_g2_girl_bag.webp -> assets/Images/, a new asset id (img_g2_girl_bag) in G2's data; the
  boy's file stays in the dist unused. Placed at its NATIVE size, its ink centred in the picture box's interior (3 px above,
  4 below): data.layout.img = [223, 216, 88, 132] frame px (the frame's box was 218,213 102x136). At 1x it is upscaled on stages
  wider than 1280 px, like T2's. The render g2_figma_render_1280x720.png (the visual target) now carries the girl in the boy's
  place — the interior painted white, the PNG composited at 223,216 — and the 600:197 render is kept as
  g2_figma_render_1280x720_v1_2026-10-25.png. pick_check.py's G2 entry: the new picture box. Text, clips, timings, flow
  untouched. pick_check.py G2: all pass (the picture box within 0.44 px, the sentence within 0.5 px, 2 solid pixel
  differences); smoke 47/47. `../_before_g2_girl/` holds the dist's three files, build.py, pick_check.py, the 600:197 render
  and the old g2_assets/.

Third sentence the child punctuates, G3 "बाग में गुलाब, गेंदा और चमेली के फूल हैं ।" (replaced 2026-10-25)
- Flow: ... -> G2 -> G3 -> G4 (unchanged). Figma frame 528:424 "9 G3"
  (https://www.figma.com/design/R6YdoMpD5l2tL0rcT8pXiE/FLN-by-MJ?node-id=528-424), PUNCT_PICK like G1 / G2, in place of the
  ported EVIDENCE_QA pick on this slide ("आज सोमवार है कल मंगलवार होगा" — choose the right reading; its vo_pick_* / vo_ro_g3 /
  vo_o_g3_* clips stay in assets/Audio, unused; P2 / P3 are still that activity). The अल्प विराम tile is the right one;
  flow, taps, wiggle, idle reminder and self-advance exactly as G1.
- The title bar is G1's to the pixel (text = the instruction it plays, vo_g1_intro); the tiles are T3's / T4's. The middle
  row is laid out like T4's: the picture box at 144 with "image 233" (flowers, 140x140 at 146,211, drawn over the box;
  assets/Images/img_g3_flowers.webp), the sentence bar 312 824, the sentence 528:437 50px in an 893-wide centred box at
  -28,33 of the bar with a run of four spaces after "गुलाब" (sentence.gaps) where the one 33x38 slot 528:422 sits (278,70 in
  the bar; pixel-identical to T4's first slot, so T4's dash runs). The sentence already ends with its danda; as on T4 the
  space before it is 4.5px narrower in the render (sentence.nudge on span 9) — measured word by word, every word's ink then
  within 1 px. Pixel diff vs the render, the slot's dashes included: 0.25% (anti-aliasing), no solid differences; the comma
  ink-centred in the slot.
- Idle reminder (all three pages): a punctuation-only word shares the start of the word before it, so the two now light
  together ("हैं ।") — before, the highlight jumped from "फूल" straight to the danda.
- VO: one SYNTHESISED clip, the sentence read without a pause (`python -I -X utf8 recap_vo.py g3 sent`, 10 word times, the
  danda with "हैं"); the name on the right tap is T4's vo_demo3_alp ("अल्प विराम"). Placeholder until recorded.
- `python -I -X utf8 pick_check.py ../HI02H12_L01_S01_dist/index.html g3_figma_render_1280x720.png out G3` (G4 next).
  smoke.py taps G3 too (a wrong tile, then ",") and checks the EVIDENCE_QA pick on P2 instead; the older checks' "no story
  styling past the Figma pages" step now mounts G4. `../_before_g3_fig/` holds the dist's three files and build.py from
  before (G3 = the ported reading pick).

G4 "सही विराम चिह्न वाला वाक्य चुनिए ।" = the reference game's Page 11 (replaced 2026-10-25)
- As asked: "the exact same layout and the design of the page as of the Page 11 P4" of https://hi-02-h04-l01-s01-dun.vercel.app/
  (its page 11 in the dev nav's list = P4, a guided STORY_QUESTION "चित्र के लिए सही वाक्य चुनिए।": a picture above three sentence
  pills) with the user's picture (a girl flying a kite), the title "सही विराम चिह्न वाला वाक्य चुनिए ।" and three sentences that
  differ only in where the danda sits: "लड़की पतंग उड़ा रही है ।" (right), "लड़की । पतंग उड़ा रही है", "लड़की पतंग उड़ा । रही है".
  Type SENT_PICK (a module of its own, app.js [sent-fig]), in place of the ported BUILD_PUNCT builder ("बाग़ में गुलाब गेंदा और चमेली
  खिले हैं"); its clips stay in assets/Audio, unused. Flow: ... -> G3 -> G4 -> P1 (the round gate "अब आपकी बारी!" used to open
  here, at the guided -> practice boundary; since the gate change below it follows P2).
- The look, read from the live P4 (CSSOM + computed styles, pixel-diffed): the engine header in P4's look (its own variables set to
  P4's values — the band #DCEEFF with a 3px #B7DCFB edge and 75 / 10 padding, Swiftie's head 118px in a 140px header row — plus the
  🔊 chip at 94.5,80 with no SVG shadow and greyed while a line speaks, the title 32px ExtraBold #0B3D8C, P4's paler #F6FBFF stage,
  Swiftie's animated faces kept inside the round frame as P4 does); the picture bare at 315px high, centred, its grey frame IN the
  bitmap like P4's (g4_picture.py: P4's frame fitted on its own bitmap — outer radius 86, ring 15, inner 69 at 1058px high; the
  user's picture keeps its 4:3 shape at P4's height, 420px wide, since P4's rule is height 315 / width auto and cropping it to P4's
  bird's 1.48 shape would have cut the kite's tip or the girl's shoes); one row of three white 344x78 pills (28px ExtraBold, 3px
  #DADADA, 18px corners) with the 114.5px side padding that makes the row 1104 wide; no आगे, no hint bulb. With P4's own picture,
  title and sentences in P4's order, this page and the live P4 differ by 0 pixels at rest (and only in the 🔊 chip's animated waves
  while a line plays).
- The flow, P4's (its notes [P6-WRONG-QUIET] / [P6-REVIEW] / [P6-PROMPT-IDLE] / [P5-CORRECT-SFX] / [G1-P4-REVEAL-QUIET], checked live):
  the instruction on entry, again after every 5 s of quiet (no tap, nothing speaking, no read-out) with the picture's small silent
  pop-and-hold, and from the chip; a tap on a pill cuts any line. A wrong pill: the kit's wiggle + soft buzz (not read out), taps wait
  1 s, then the 1st: the try-again line (the pill dead until it ends); the 2nd: all three pills read one by one in row order, 0.5 s
  apart, each lifted while its line speaks; the 3rd: the reveal (the two wrong pills greyed and dead, the right one ringed green, the
  96px hand bobbing under it; a tap on the hand or just beside the pill counts). The right pill: the green ring and the picture's pop
  at once, 1 s with taps held (P4 plays its picture's own sound effect here — this picture has none, so the second is silent), then
  the kit's correct-select, the ding, the confetti and the happy Swiftie with the pill's own line, and 0.7 s later the page moves on;
  after the reveal (the guided tap): the same 1 s, then the ding + confetti alone, and it moves on (recorded as a revealed answer).
  A pill's words light up one at a time (orange, a slight pop) while its own line speaks; a lone danda lights during the pause it
  makes. The engine's one-off idle reminder is off on this page (it has its own repeat), and its vo-lock no longer swallows a tap on
  a pill while a line speaks (P4 lets that tap cut the line).
- VO: five SYNTHESISED clips (`python -I -X utf8 recap_vo.py g4 all|<line>`, the same voice) in g4_assets/: prompt (the title),
  try ("वाक्यों को ध्यान से पढ़िए और सही विराम चिह्न वाले वाक्य पर टैप करिए।" — P4's "चित्र को ध्यान से देखिए और उससे मिलते हुए वाक्य पर टैप करिए।"
  made for this page; a choice), and o1-o3, each sentence read with its own punctuation: the synthesiser pauses ~1 s at a danda,
  so the three readings are heard differently. build.py turns each clip's word timings into the pill's word-sync table (each word's
  start, then the last one's end; a lone danda from the end of the word before it). Placeholders until recorded.
- `python -I -X utf8 g4_check.py ../HI02H12_L01_S01_dist/index.html out [--ref g4_assets/ref_p4_bird_gry.png]` checks the whole flow
  in-page every frame (the right pill, the three wrong ones + the guided tap, the idle repeat, every word lit inside its clip window)
  and, with --ref (needs the network), the pixel match against the live P4 using P4's own picture (ref_p4_bird_gry.png, read from
  that page). smoke.py taps G4 (a wrong pill, then the right one, through the gate to P1) and drives the BUILD_PUNCT builder on P1
  instead. `../_before_g4_ref/` holds the dist's three files and build.py from before (G4 = the ported builder).

P1 "सही विराम चिह्न वाला वाक्य चुनिए ।" = the reference game's Page 11 again (replaced 2026-10-25)
- As asked: the same P4 layout and design as G4, with the user's picture (two boys looking at a picture book), the title
  "सही विराम चिह्न वाला वाक्य चुनिए ।" and three sentences that differ only in where the question mark sits: "क्या यह आपकी किताब है?"
  (right), "क्या? यह आपकी किताब है", "क्या यह आपकी? किताब है" — written as given, the "?" against its word. Type SENT_PICK (G4's very
  module: same look, same flow, same checks), in place of the ported BUILD_PUNCT builder ("क्या तुमने खाना खाया"); its clips stay in
  assets/Audio, unused. Still the first practice page: G4 -> P1 -> P2 (no gate before or after P1 — see the gate change below).
- What carries over from the builder: the practice phase, its eis, and data.mastery — P1 still counts in the end's mastery score
  (one attempt per page, a hit on a first try, as the builder counted it); G4 has no such flag and is not counted. The signal is
  now evidence_qa_first_try (the pick's), not punct_build_done (P4 and P5 still send that one).
- The picture: g4_picture.py over p1_assets/p1_book_source.png -> img_p1_book_gry.webp (P4's grey frame in the bitmap, 4:3 at
  P4's height, as G4's).
- VO: the title and the try-again line are G4's own clips (vo_g4_prompt, vo_g4_try: the same words), played again; three new
  SYNTHESISED clips (`python -I -X utf8 recap_vo.py p1 all|<line>`) in p1_assets/: o1-o3, each read with its own "?" — the
  synthesiser lifts and pauses ~1 s there, so "क्या? यह ..." and "क्या यह आपकी? किताब है" are heard broken where theirs sits; a word
  carrying its "?" stays lit through that pause. Placeholders until recorded.
- `python -I -X utf8 g4_check.py ../HI02H12_L01_S01_dist/index.html out --page P1 [--ref g4_assets/ref_p4_bird_gry.png]` — G4's
  checks on P1 (straight on to P2, mastery counted), and the same pixel match against the live P4. smoke.py taps P1 too (a wrong
  pill, then the right one, on to P2) and drives the BUILD_PUNCT builder on P4 instead (a wrong gap, then "," and "।").
  `../_before_p1_ref/` holds the dist's three files and build.py from before (P1 = the ported builder).

P2 "सही विराम चिह्न वाला वाक्य चुनिए ।" = the reference game's Page 11 once more (replaced 2026-10-25)
- As asked: the same P4 layout and design, with the user's picture (a girl holding coloured pencils in a stationery shop), the
  same title, and three sentences that differ only in their marks: "मेरे पास लाल । नीली । हरी और पीली पेंसिल हैं ।", "मेरे पास लाल नीली
  हरी और पीली पेंसिल हैं ।" and "मेरे पास लाल, नीली, हरी और पीली पेंसिल हैं ।" — the right one (the commas) is the third one listed.
  SENT_PICK again (build.py practice_pick(), shared with P1), in place of the ported EVIDENCE_QA pick ("राम खाना खाकर सोया"); its
  clips stay in assets/Audio, unused. P1 -> P2 -> the round gate -> L1, the letter page -> the end screen (pages 13-16
  removed, the gate opened before the end screen, then L1 added: see below). Practice phase, eis and data.mastery carried over.
- Two lines: these sentences measure 460-495px at P4's 28px ExtraBold, and P4's pill is a fixed 344px with nowrap (its own
  sentences all fit; three pills + two 36px gaps already fill the 1104px row, so the pills cannot widen). Copied literally, the
  text would spill out over the next pill. So when a sentence does not fit, SENT_PICK puts every pill of the page on two lines,
  all broken after the same word — the one that keeps the widest line narrowest; a lone "।" stays with its word — so the three
  still line up word for word ("मेरे पास लाल । नीली ।" / "मेरे पास लाल नीली" / "मेरे पास लाल, नीली," over "हरी और पीली पेंसिल हैं ।").
  The pills keep P4's width, font, colours and places and are centred on P4's row line (93px tall instead of 78); the picture
  does not move. Pages whose sentences fit one line (G4, P1) are untouched (their 0 px matches still hold).
- The picture: g4_picture.py over p2_assets/p2_pencils_source.png -> img_p2_pencils_gry.webp.
- VO: title + try-again = G4's clips again; three new SYNTHESISED clips (`python -I -X utf8 recap_vo.py p2 all|<line>`) in
  p2_assets/, each read as written: ~1 s at each "।" (heard as the sentence ending there), straight through with no mark, and a
  short pause at each comma. Lone dandas light in the pauses they make. Placeholders until recorded.
- `python -I -X utf8 g4_check.py ../HI02H12_L01_S01_dist/index.html out --page P2 [--ref g4_assets/ref_p4_bird_gry.png]` — the
  same checks (straight on to P3), the two-line rule (one height, centred on y 570.5, the same break word, no line opening with a
  mark, nothing spilling), and the 0 px match against the live P4 with P4's own short sentences. smoke.py taps P2 too and drives
  the EVIDENCE_QA pick on P3 instead. `../_before_p2_ref/` holds the dist's three files and build.py from before (P2 = the
  ported pick).

The transition screens: the reference's lines, caption moments and scrim ([gate-ref-vo], 2026-10-29)
- Asked: "take the reference https://hi-02-h04-l01-s01-dun.vercel.app/ and apply the exact same transition animation screens with
  pink hindi texts along with the exact same VOs of the transition screens ... where ever used; rest keep everything exactly the
  same". Here the gates are: start -> T0 ("चलिए, शुरू करें!"), T4 -> G1 ("चलिए, साथ में करें!"), P2 -> L1 ("अब आपकी बारी!").
- Probed both pages side by side (the scratchpad's gate_probe.py: each gate opened directly, every 40 ms the gate's classes, the
  bird's box / animation / transform, the headline's box / text / computed look, the scrim, the clip and its time, every play();
  gate1_probe.py: the real first gate from the play button). The live reference = the local copy under Suresh's File byte for
  byte. Already the same: the texts, the bird (peeking_talk_up.webp, md5-identical), its size, lift and first-gate sink, the
  headline's font / colour / stroke / place / wipe, the 4 s hold, the gate script itself.
- Changed (build.py [gate-ref-vo] + the [dun-chrome] gate lines):
  1. the LINES: the reference's own vo_pt_tutorial / _guided / _practice (its .wav files, re-encoded to this engine's Opus-48k
     .ogg like vo_well_done; same decoded length, 0 lag, correlation .999, same loudness; dun_assets/Audio/vo_pt_*.ogg + .wav),
     with the reference card's texts. Before: the user's recording of vo_pt_tutorial (4.94 s) and TTS for the other two —
     `../_before_gate_ref_vo/Audio/` keeps them, and voiceovers/vo_pt_tutorial.wav is untouched. build.py copies the reference's
     clips on every build, so re-running vo_rec.py cannot bring the old line back;
  2. the CAPTION moments: the reference's 3660 / 3940 / 1120 ms into those clips (the gate script's line is now the reference's
     verbatim; [vo-rec]'s tutorial cue patch is gone);
  3. the SCRIM: rgba(57,55,55,.6) on every gate (the reference's TOTA-CONSIST-S05 rule; [dun-chrome] had copied its earlier
     PHASEGATE-ADD .35, which the reference itself overrides);
  4. the FIRST gate's blur: the reference's 10px backdrop blur plus the landing itself blurred 10px (was the engine's [28b] 15.8px
     backdrop with no filter).
  The dist differs from before in app.js (the caption line), style.css (the scrim + the start-gate blur), index.html (the
  tutorial clip's text) and the three clips. Not copied: the reference headline's max-width:86vw, which only matters below
  ~734 px of screen width, where it pushes the reference's own headline off-centre.
- Checked: the probe again — same clips, captions at 3725 / 3985 / 1148 ms (the reference: 3692 / 3971 / 1179 ms; both are
  timers from the gate's opening), the scrim / blur / bird / headline computed the same at every sample; the three headlines
  written out over a flat field are 0 px different from the reference's (title_pix.py); the first gate's field colour is the
  reference's to the pixel (85,113,131). gate_check.py (now also asserts the scrim, the 10px blur and the 2.32 s clip) ALL PASS;
  smoke.py 47/47 (run alone; run beside three other browser checks it once timed out at G4 -> P1, a page change with no gate). `../_before_gate_ref_vo/` holds build.py, gate_check.py, smoke.py, the dist's three files and the old clips.

No music bed on the letter page; it returns with the stamp page ([l1-quiet], 2026-10-29)
- Asked (page 13 L1): the background music should not play on this page; once the user taps the envelope and the transition is
  over, it should start again as it does now; everything else unchanged.
- Was: the bed ([BGM-DUCK]) runs under every page from the first to the last before the celebration, by index (FIRST 0 .. LAST =
  slides - 2), ducked under the letter page's narration, chime and piano loop; the page's own fadeBackgroundMusic() calls are
  no-ops since the bed owns its level.
- Built: the bed block's onSlide also reads the slide's no_bgm flag (wanted = in range AND not no_bgm), and L1's card entry carries
  no_bgm: true. So the bed fades out over 0.6 s (OUT_MS) as L1 mounts and is paused; the letter page plays with its own sounds
  alone; and when the envelope's dive and veil are over and L2 mounts, the bed starts again exactly as on its first page (its
  0.6 s fade-in, ducked under L2's line if one speaks) from where it paused. Nothing else moved: the dist differs from before
  in app.js (one line of the bed block) and index.html (the one flag); style.css byte-identical; the page's piano, chime,
  narration and the dive are untouched.
- Checked: letter_check.py — the bed not wanted, target 0 and paused at L1's mount; wanted, playing and its target up 0.8 s into
  L2; and, coming from P2 with the bed up, falling at 0.3 s and paused at 0 by 0.9 s after L1's mount: letter_check.py 42/42 (the scratchpad's chk29 log: 39 before + the three bed checks; its first run's fade block waited for a level the duck under P2's line never reaches, fixed to wait for the element to play); G4 / P1 / P2 27/27 each and smoke.py 47/47 on the same build (chk28).
  `../_before_l1_quiet/` holds build.py, letter_check.py, README.md and the dist's three files from before.

P2's right tap: the reference's picture pop with the pencils' sound ([p2-pencils], 2026-10-28)
- Asked (page 12 P2): the same as for G4 and P1 — the reference's page-5 (G2) image animation, synced with the user's sound
  "freesound_community-pencils-shake-throw-33800.mp3" (Downloads); everything else unchanged.
- The file: 17.3 s, mono 44.1 kHz, kept as given (bytes unchanged) at _reskin_tools/p2_assets/sfx_p2_pencils.mp3 and shipped as
  assets/Audio/sfx_p2_pencils.mp3. It is digital silence until 0.52 s (then the shaking, peaks near 0 dBFS). The reference's
  rule plays a tap sound for the 1 s hold only, so from 0 the tap would be followed by half a second of nothing: P2's data
  also says data.tap_sfx_from = 0.51 and the [g4-giggle] hook gained one line (a file with a lead-in starts at the given
  second — currentTime set before play(), the browser's default start position), so the shake lands with the pop and that
  first second of it plays, faded over the hold's last 150 ms and paused with it; the ding + confetti follow as before. G4
  and P1 start their files at 0 as before. The dist differs from before in app.js (the one line), index.html (two data
  fields) and the new audio file; style.css byte-identical. Say if a different second of the recording is wanted.
- Checked: g4_check.py's media trace now records the start position too (P2: 0.51 s; G4 / P1: 0): G4 27/27, P1 27/27, P2 27/27 and smoke.py 47/47 (chk28).
  `../_before_p2_pencils/` holds build.py, g4_check.py, README.md and the dist's three files from before.

P1's right tap: the reference's picture pop with the book's sound ([p1-book], 2026-10-28)
- Asked (page 11 P1): the same as for G4 — the reference's page-5 (G2) image animation, synced with the user's sound
  "soumages-book-opening-345808.mp3" (Downloads); everything else unchanged.
- Built: the file is kept as given (bytes unchanged, 1.10 s, stereo 44.1 kHz mp3) at _reskin_tools/p1_assets/sfx_p1_book.mp3,
  shipped by build.py's P1 asset copy as assets/Audio/sfx_p1_book.mp3, and P1's data names it (data.tap_sfx) — the module's
  [g4-giggle] hook does the rest: at the right tap the picture pops (the reference's p2BirdPop1s, unchanged) and the sound plays
  with it at .63, faded over the last 150 ms of the 1 s hold and paused with it; the ding + confetti follow as before. No new
  code; P2 stays without a tap sound. The dist differs from before in index.html (the one data field) and the new audio file;
  app.js and style.css byte-identical.
- Checked: g4_check.py's media trace on P1 (the sound with the mark at .63, once; paused ~1 s after the tap at ~0, before the
  ding), and P2 still without one: G4 27/27, P1 27/27, P2 27/27 and smoke.py 47/47 (the scratchpad's chk28 logs, the build that also carries [p2-pencils] and [l1-quiet]).
  `../_before_p1_book/` holds build.py, README.md and the dist's three files from before.

G4's right tap: the reference's picture pop with the giggle ([g4-giggle], 2026-10-28)
- Asked (page 10 G4): take https://hi-02-h04-l01-s01-dun.vercel.app/ as the reference and give G4 the exact same image animation as
  its page 5 G2, synced with the user's sound "jule_joule-giggling-like-a-little-girl-322689.mp3" (Downloads); everything else
  unchanged.
- The reference (its single-file build, cloned earlier into an older scratchpad: #P5-CORRECT-SFX-JS, CORRECT_SFX_BY_SLIDE[4] =
  the boy drinking water): on G2's correct tap the recall picture pops — p2BirdPop1s, 1 s (to 1.045 at 0.2 s, 1.03 held to
  0.72 s, back by 1 s) — and the page's own sound (sfx_drinking_water.wav) plays with it, a fresh Audio at volume .63, faded
  over the last 150 ms of the 1 s hold and paused with it; the green mark at the tap, the ding + confetti after the hold.
  Our G4 is the port of that game's P4 page and already pops its picture at the right tap with the very same keyframes and
  rule (compared value for value against the clone) — what it lacked was the page's own sound with the pop.
- Built: the giggle is kept as given (bytes unchanged, 1.06 s, mono 48 kHz mp3) at _reskin_tools/g4_assets/sfx_g4_giggle.mp3,
  shipped by build.py's G4 asset copy as assets/Audio/sfx_g4_giggle.mp3, and G4's data names it (data.tap_sfx). SENT_PICK's
  ok(): right where the picture gets .p2-pop, a page with data.tap_sfx plays it as the reference does — a fresh Audio at .63
  (sfxTrack'ed, so it counts as an effect for the tap hold), its volume ramped to 0 over the hold's last 150 ms in 16 ms steps
  and paused at 1 s, so it ends with the hold and the ding + confetti follow as before; muted = no sound. P1 and P2 have no
  tap_sfx and are unchanged. The dist differs from before in app.js (the hook), index.html (the one data field) and the new
  audio file; style.css byte-identical.
- Checked: g4_check.py now traces every media play / pause (an init script on HTMLMediaElement) — on G4 the giggle starts within
  60 ms of the green mark at .63, once on the page, and is paused ~1 s after the tap at volume ~0, before the ding; on P1 / P2
  no such sound: G4 27/27, P1 26/26, P2 26/26 (the scratchpad's chk27 logs); smoke.py 47/47.
  `../_before_g4_giggle/` holds build.py, g4_check.py, README.md and the dist's three files from before.

The demos' slot highlight in orange, the pointing hand at the auto tap ([demo-hand], 2026-10-28)
- Asked (pages 4 T2, 5 T3, 6 T4): when the empty box is highlighted with the mark inside it, its stroke should be the words'
  orange, not blue; and when the right option is auto-tapped, the same hand nudge (the picks') should appear at it; everything
  else unchanged.
- Built: (1) .dmf-blank.hot's ring is #E86A00 (the read word's orange, [word-hot]) and its 6 px glow rgba(232,106,0,.22), in place
  of the blue #386AF6 / rgba(56,106,246,.22); T4's solid ring inherits the same stroke, the mark's 1.22 scale and the grow are
  as before (two CSS values). (2) The shared module's hand code became one helper, showHand() — the same <img class="reveal-hand
  dmf-hand"> (nudge_hand_new.svg, 96 px, the guided bob, centred under the tile 4 px below it) the picks place at the third wrong
  tap — and stage 4 (the mark's name: the right tile tapped for the child) calls it as the tile presses; stage 5 (the second
  reading, every tile dim) removes it. So the hand points at the tapped tile through the name, the mark's landing and
  "अब दोबारा देखिए", and leaves as the sentence is read again. The picks' behaviour is unchanged (the same helper). Nothing else
  moved: the dist differs from before in style.css (two values) and app.js (the helper and two calls); index.html byte-identical.
- Checked: demo_check.py samples the hand (place, size, bob) and the hot slot's stroke and glow every frame: demo_check T2 43/43, T3 42/42, T4 43/43 (the scratchpad's chk26 logs: the three new checks included); pick_check G1 55/55 and
  smoke.py 47/47 on the same build (chk25; the hand helper is shared with the picks).
  `../_before_demo_hand/` holds build.py, demo_check.py, README.md and the dist's three files from before.

The story's first beat ends on the cat's sound and the picture's little pop ([story-cat], 2026-10-28)
- Asked (page 1 T0): after the VO of the first sentence is over, the user's sound "stu9-cute-cat-352656.mp3" (Downloads) plays
  once, synced with the little picture pop G4's picture gives; everything else unchanged.
- Built: the file is kept as given (bytes unchanged, 0.89 s, mono 22 kHz mp3) at _reskin_tools/story_assets/sfx_story_cat.mp3 and
  shipped by build.py's story-asset copy as assets/Audio/sfx_story_cat.mp3; T0's data names it (data.beat1_sfx). STORY_LISTEN:
  the moment beat 1's narration ends (sfigNarrate's end, before the one-second pause) the module plays it through the kit
  player (playKitSfx, volume .8, so mute and the music bed's ducking apply as to every effect) and gives beat 1's picture the
  class .sfig-pop — G4's own pop (p2BirdPop1s: up to a 1.045 scale at 0.2 s, back by 1 s, the one CSS line) on the picture
  alone; the grey frame clips the zoom as the frame's bitmap edge does on G4. Once per visit (a `popped` flag): the 🔊 chip's
  replay of beat 1 does not repeat it; the pause, the turn to beat 2 and all later beats are as before. Nothing else moved:
  the dist differs from before in app.js (the module), style.css (the one rule), index.html (the one data field) and the
  new audio file.
- Measured (story_check.py's sampler, every 25 ms): the sound starts in the same sample as beat 1's line ends (0 ms) and the pop
  with it (0 ms); one start on the whole page (none at the 🔊 tap in the first turn, none in beats 2-4); the picture's scale
  peaks at G4's 1.045 within the pop's first 0.35 s.
- Checked: story_check.py gained the three [story-cat] checks; its beat-1 layout and pixel shots, taken in the one-second pause
  (now the pop's second), hold the pop off for the rest state: story_check.py 61/61 (the scratchpad's chk24 logs; 58 before + the three new); smoke.py 47/47.
  `../_before_story_cat/` holds build.py, story_check.py, README.md and the dist's three files from before.

With the pointing hand the other tiles are dead and nothing speaks ([hand-quiet], 2026-10-28)
- Asked (pages 7 G1, 8 G2, 9 G3): when the hand nudge appears the other options should be disabled, and no VO should come at that
  time, even after the user taps the option the hand points at; everything else unchanged.
- Was: the third wrong tap wiggled its tile, placed the hand under the right tile and, 0.5 s later, spoke hint 3 (G2's and G3's own
  lines; G1, having none, said hint 2 again); the other two tiles stayed live (a tap wiggled them and said hint 3 again); the idle
  re-read came after 7 s of quiet and the chip read the sentence; the guided tap played the praise (vo_ok, "शाबाश!") before
  the page moved on.
- Built (PUNCT_PICK, the hint ladder's third rung): the third wrong tap places the hand, makes the other two tiles dead and dim
  (onclick off + .off, the demos' faded look; .dmf-live .dmf-tile.off also takes no pointer events — the one CSS line) and
  speaks nothing; the tile just tapped finishes its wiggle. From then on nothing speaks on the page: no hint 3, no idle
  re-read and no chip (state.replayAudio returns while the hand is up), and the guided tap presses the tile, lands the
  mark with the ding + confetti and no praise line, then the page moves on 1.7 s later (+0.3 s per extra mark) — the
  sentence picks' own guided-tap shape (mark, ding + confetti, no line). The un-guided right tap (fewer than three wrong
  taps) is unchanged: the praise, one beat, the page moves on. Nothing else moved: the dist differs from before in app.js
  (the module) and style.css (the one rule); index.html byte-identical; T2-T4 and the sentence picks untouched.
- Measured (the scratchpad's hand_probe.py, 1280x720, G1 / G2 / G3): at the third wrong tap (+120 ms) the hand is up, the two
  other tiles are .off (the tapped one still wiggling), no line; 1.2 s later no clip has started; a tap on a dead tile counts
  nothing; the chip says nothing; after 9 s of waiting still no clip (the re-read would have come at 7 s); the guided tap
  presses its tile and lands the mark at once with no clip, and the page moves on 1806-1888 ms later (G1 -> G2, G2 -> G3,
  G3 -> G4); no page errors.
- Checked: pick_check.py's main flow (three wrong taps, then the right one) now expects the quiet hand — the dead tiles and
  the silent chip, no line from the third tap to the page's end, the guided move-on 1.6-2.4 s after the tap, hint 3 and the
  praise never started — and its [tile-hit] block (one wrong tap, then the right one) still expects the praise and the
  move-on on the un-guided path: G1 55/55, G2 55/55, G3 54/54 (the scratchpad's chk22 logs); smoke.py 47/47; demo_check T2 40/40 (the CSS is shared).
  `../_before_hand_quiet/` holds build.py, pick_check.py, README.md and the dist's three files from before.

A tap on a tile's mark or name is that tile's: G2 / G3 judged taps by the wrong tile ([tile-hit], 2026-10-28)
- Asked (pages 8 G2 and 9 G3): a lot of problems tapping the right or wrong option — the tapped option, right or wrong, should be
  judged correctly and show its own right or wrong animation; everything else unchanged.
- Found (the scratchpad's g23_probe.py: each tile's parts and document.elementFromPoint at its visible points, at 1333x750 and
  1280x720): the tiles' own boxes are right (227x169 at 197 / 527 / 857), but the mark's and the name's text boxes are far
  wider than the tile — .dmf-sym 483 px and .dmf-name 1075 px, centred on the tile so the glyphs centre whatever their
  width (the frame's text nodes) — and so overflow onto the next tiles: tile 1's name box runs from x -236 to 884, over
  tiles 2 and 3. A later tile's box paints on top, so a tap on tile 1's NAME reached tile 2 and a tap on tile 2's name
  reached tile 3; the right third of a tile at the mark's height reached the next tile's mark too. The module judges by the
  tile that got the tap, so on G3 (the comma, tile 2) a tap on the wrong tile 1's name was judged right and the mark
  landed, and a tap on the right tile 2's name was judged wrong and tile 3 wiggled; on G2 (the ?, tile 3) taps on tile
  1's or 2's names wiggled the tile to their right. G1 (the danda, tile 1) mostly escaped, its answer being the first tile,
  which is why the earlier pick checks — Playwright clicks at each tile's box centre, where the tile's own mark sits — never
  saw it. Every judgement was right once the tap reached the right tile: the right / wrong animations themselves were
  never the fault.
- Built: .dmf-sym and .dmf-name take no pointer events (pointer-events:none, CSS only), so every tap on a tile's visible area
  — mark, name, face, base — falls to the tile's own box and the tile that was tapped is the tile that answers. Nothing
  drawn changes: the dist differs from before in style.css only (the one rule), index.html and app.js byte-identical;
  T2-T4 share the CSS but take no taps.
- Measured (g23_probe.py again): on G1, G2 and G3 at both viewports every probed point of every tile — the mark's and the
  name's glyph centres, the face centre, the tile's edges, the base's corners — now resolves to that tile; a real mouse tap
  on a wrong tile's name wiggles that tile alone, on the right tile's name presses it alone and lands the mark.
- Checked: pick_check.py gained the hit-test (seven points per tile) and the two mouse taps on the names: G1 52/52, G2 52/52, G3 51/51 (the scratchpad's chk21 logs); smoke.py 47/47; demo_check T2 40/40, T3 39/39, T4 40/40 (the CSS
  is shared with the demos; nothing drawn changed).
  `../_before_tile_hit/` holds build.py, pick_check.py, README.md and the dist's three files from before.

Only the tapped option answers, nothing answers while feedback sounds, no stray hand ([tap-lock], 2026-10-28)
- Asked (pages 7 G1, 8 G2, 9 G3, 10 G4, 11 P1, 12 P2): only the option tapped should show the right or wrong animation; why does
  the hand nudge (or anything else) sometimes stay on when jumping to another page; and while a VO or any sound effect plays,
  no other option or button should be tappable; everything else unchanged. Then, on the first build: why is the tapped option
  not showing its right or wrong animation at all?
- Found: (1) the picks' right tap pressed the tapped tile AND dimmed the other two (the demos' faded-option look); the wrong tap
  already wiggled only the tapped tile; on the sentence picks the right tap marks only the tapped pill and the wrong tap
  wiggles / crosses only the tapped pill. (2) Both page types append their pointing hand (the picks' after the 3rd wrong tap,
  the sentence picks' at the reveal) to .slide-stage — outside #slideHost, which is all clearHost() empties on a page change —
  so a dev-nav jump left the hand standing on the next page (reproduced: on T1 the sentence picks' hand even grew to 405x508
  under that page's CSS). Their idle loops and listeners do stop themselves (they check the page is still mounted). (3) A
  tap during a line CUT the line (the picks' idle re-read, the sentence picks' instruction / try-again line) and taps during a
  sound effect counted; the chips already refused taps during a line but not during an effect.
- Built: (1) the picks' right tap presses the tapped tile only — the other two stay as they are (the demos' auto tap, which
  is not a response, still dims them as before). The hint ladder is untouched: the sentence picks' 2nd wrong tap still reads
  all three pills in turn and the 3rd still reveals the answer (greyed decoys, ringed answer, the hand) — those are the
  reference's scaffold beats, not response animations; say so if they should go too. (2) The engine sweeps every
  .slide-stage .reveal-hand at the top of mountSlide (right after clearHost), so no page's hand outlives it. (3) The engine
  gained sfxBusy(): playSfx, the kit's playKitSfx (correct / wrong / confetti / star / buttons) and the procedural _tone mark
  themselves busy for their length (an 'ended' listener with a 6 s cap). The picks' tap() and the sentence picks' tap() — the
  tiles, the pills, the reveal hand and its pad — return while an effect sounds (sfxBusy()), and both pages' chip replays
  refuse while anything sounds (the engine's chip handler already refused during a line).
- The follow-up (same day): the first build held the options during EVERY line, the instruction and the idle re-read
  included. On G4 / P1 / P2 the instruction repeats after every 5 s of quiet and lasts about 4.4 s, on G1-G3 the re-read
  comes 6.5 s after the tiles go live and lasts about 2.7 s — so a tester tapping at a natural moment hit a held page about
  half the time and saw the tapped option do nothing, which read as "no right or wrong animation" (the scratchpad's
  feel_probe.py timelines). The ask was about feedback ("any OTHER option while one plays"), so the lock is now: a tap during
  the instruction, a repeat or the idle re-read cuts it and answers at once, as before; while a FEEDBACK sound or line plays
  — the buzz, the picks' hint 1 / 2 / 3, the sentence picks' try-again line and hint 3, the chime and the ok line — no other
  option, the hand or the chip answers. Each module keeps the feedback line's own Audio (fbAudio, set right after play() of a
  hint / try-again / hint-3 line) and tap() returns while sfxBusy() or that very clip is the one playing; the sentence picks'
  check now sits before stopNudge() / wordStop(), so a refused tap changes nothing. Nothing else moved: in both builds the
  dist differs from before in app.js only (index.html and style.css byte-identical); the T0-T4, L1, L2 and end-screen pages
  are not touched by the lock.
- Measured (the scratchpad's lock2_probe.py, 1280x720): G1 — a wrong tap during the idle re-read: counted, the tapped tile
  wiggles, the re-read cut and its highlight gone; a 2nd tap at +0.2 s (the buzz): still 1; the right tile during hint 1 and
  the chip during hint 1: nothing, the line plays on; the right tile in silence, or during the re-read: pressed, no tile
  dimmed. G4 — a wrong pill during the instruction: counted, crossed, the line cut; the right pill and the chip during the
  try-again line: nothing; the right pill during a repeat: the mark, the repeat cut. P1 — three wrong taps, the right
  (guided) pill during hint 3: nothing; once quiet with the hand shown: the mark. Earlier (lock_probe.py): G1 and G4, three
  wrong taps, the hand, a jump to T1: no .reveal-hand on T1 at once or 2.5 s later. No page errors anywhere.
- Checked: pick_check.py (the buzz hold, the hint-line hold, the re-read cut by a tap, the right tap's others untouched,
  the hand gone after a jump) and g4_check.py (the try-again-line hold, a repeat cut by a tap, the hand gone after a jump):
  on the narrowed build (the scratchpad's chk20 logs; app.js unchanged by the two changes after it) pick_check G1 49/49, G2 49/49,
  G3 48/48; g4_check G4 25/25, P1 25/25, P2 25/25; demo_check T2 40/40; smoke.py 47/47 once its own follow-up taps waited for
  quiet (it tapped again 0.5 s after a wrong tap, inside the hint line the hold now covers; a quiet(pg) helper, chk21).
  `../_before_tap_lock/` holds build.py, README.md, pick_check.py, g4_check.py, smoke.py and the dist's three files from
  before the first build; `../_before_tap_lock2/` the same (less smoke.py) from before the follow-up.

The big-slot pages' sentence at 50px, it and the slot centred together ([sent-50], 2026-10-28)
- Asked: on pages 4 T2, 5 T3, 7 G1 and 8 G2 make the main sentence 50px instead of 64 in the same font, place it at the centre
  of its box, and move the light-yellow blank box accordingly; everything else unchanged. Then, seeing it: the sentence and the
  empty box TOGETHER should be centred — as a pair they did not look centred.
- Before: the four big-slot pages set the sentence at 64px in each frame's text box (T2 at 96.5 in the bar, T3 / G2 at 120, G1
  560 wide at 47.5) with the slot at the frame's x (583 / 583 / 612 / 573) — on screen the ink ended 2.5-12.5 px before the slot
  and sat up to 32 px off the bar's centre (the frames' own placements).
- Built: data.layout.sent = SENT50 on all four — {x 0, y 18, w 719 - 63 = 656, size 50, lh 110, ws -3}: the text box is the
  719px bar LESS the slot's column (the 4px gap + the 59px slot), so the centred sentence and the slot right after it are
  centred on the bar as a pair (the first pass had the box the whole bar: the sentence alone centred and the pair 31.5 px right
  of centre — the user's eye was right); the font the same Story Noto Sans Devanagari SemiBold, the line box the 64px one (y 18,
  110px: the glyphs keep their vertical place), the word spacing the 50px pages' -3 (T4 / G3) — and each page's slot x = its
  sentence's ink right edge + 4 px, measured in Chrome at 1280x720 with the fonts loaded: T2 521.5, T3 496.5, G1 547.5, G2 495.5
  (the slot's size, y, dashes, blink and the mark in it unchanged; the mark stays 64px as the slot stays 59x100). The module
  needed no change (lay.sent / lay.slot were already its data). The built dist differs from before in those four slides'
  layout fields only (app.js, style.css and the rest of index.html byte-identical).
- Measured after the build (the scratchpad's sent50_measure.py): on all four pages the sentence is 50px / 110px, the pair's
  centre — from the ink's first column to the slot's right edge — 0.21-0.22 px (T2 -0.22, T3 -0.21, G1 -0.22, G2 -0.21) from the bar's centre (724.5), the sentence's vertical
  centre as before (280 / 280 / 277.5 / 280), and the slot's left edge 3.5 px after the ink's last column (the 4 px rule on the
  integer ink box).
- Checked: demo_check.py (T2 / T3) and pick_check.py (G1 / G2) carry the new boxes (the sentence box 656 wide at 0, 50px, the
  slots' new x) and, since the Figma frames still show the 64px text, measure the bar's interior directly (the sentence + slot
  pair centred within 1 px of 724.5, the slot 2.5-5 px after the ink, 45-62 px glyphs at y 276-283) and leave it out of the
  render diffs: demo_check.py T2 40 / 40, T3 39 / 39 (the pair centred within 0.22 px, the slot 3.5 px after the ink, 50px glyphs, the mark
  landing centred in the moved slot, every beat as before), T4 40 / 40 unchanged; pick_check.py G1 46 / 46, G2 46 / 46 (the
  same measures, the taps, hints and hand as before), G3 45 / 45 unchanged; smoke.py 47 / 47 on the same build.
  `../_before_sent50/` holds build.py, README.md, demo_check.py, pick_check.py and the dist's three files from before.

The read word lit as on G4 ([word-hot], 2026-10-28)
- Asked: on pages 4 T2, 5 T3, 6 T4, 7 G1, 8 G2 and 9 G3, when the words are highlighted one by one with the VO, light them in
  page 10 G4's orange with G4's exact word-by-word animation instead of the current light-yellow box; everything else unchanged.
- Built: the lit word on these pages is .dmf-sent .sfig-w.hot (the demos' second reading, word by word with the mark's name,
  and the pick pages' idle re-read); it was a light-yellow box (#FFF1B6 background + a 6 px ring). G4's lit word is SENT_PICK's
  .p2-word.on: colour #E86A00 and the p2WordPop animation (.28 s ease-out, once: scale 1 -> 1.1 at 45% -> 1, origin 50% 60%),
  one word at a time (the previous word returns to the sentence colour as the next lights). The demo/pick rule now says exactly
  that — color #E86A00, transform-origin 50% 60%, animation p2WordPop .28s ease-out 1 (the same keyframes, already in the
  stylesheet) — and the box's background-color / box-shadow transitions are gone with the box. One word at a time was already
  how these pages light (a punctuation-only token still lights with the word before it). Untouched: the words' arrival
  animation in the first reading, the timing of every highlight, the slot's own highlight (.dmf-blank.hot: the blue ring and
  the mark's 1.22 lift), the recap / story / stamp pages (their own rules). The dist differs from before in style.css only
  (that rule and its comment); index.html and app.js are byte-identical.
- Measured (the scratchpad's hot_probe.py, 1280x720, every frame of a read-out): T2's lit word rgb(232,106,0), animation
  p2WordPop 0.28 s, origin 50% 60%, transparent background, no shadow, each word's width peaking at 1.10x and back; G4's lit
  word reports the same colour, animation, duration and the same 1.10 peak (its stage is scaled 0.96 at that viewport).
- Checked: demo_check.py and pick_check.py now record the lit word's computed colour, animation, duration, background, shadow
  and width ratio in every frame of the read-out and require G4's values and a 1.07-1.13 peak: demo_check.py T2 39 / 39, T3 38 / 38, T4 40 / 40 (the second reading: every lit word rgb(232,106,0), p2WordPop 0.28 s, no
  background or shadow, the pop peaking at 1.112 / 1.102 / 1.105 of the word's width and back to 1.0 — every other beat and the
  frame match as before); pick_check.py G1 45 / 45, G2 45 / 45, G3 45 / 45 (the idle re-read's lit words the same, peaks 1.105 /
  1.107 / 1.107); smoke.py 47 / 47 on the same build.
  `../_before_word_hot/` holds build.py, README.md, demo_check.py, pick_check.py and the dist's three files from before.

P1's picture replaced ([p1-pic], 2026-10-28)
- Asked: at page 11 P1 replace the picture with the user's new one (two girls with the picture book, one pointing at its red
  car: a 1448x1086 PNG, the same size as the earlier source); everything else unchanged.
- Built: the new PNG is p1_assets/p1_book_source.png (the earlier one kept as p1_book_source_v1_2026-10-25.png) and
  g4_picture.py frames it exactly as before — P4's grey ring baked into the bitmap at 1058 px high, 1411 wide — into the same
  img_p1_book_gry.webp (the earlier picture kept as img_p1_book_gry_v1_2026-10-25.webp); the frame band of the new bitmap is
  identical to the old one's (same alpha, same grey), only the picture inside differs. The page's data, id, sentences, clips
  and layout are untouched; build.py gained only a comment and a docstring line, and the built dist differs from before in
  that one image file (index.html, app.js and style.css byte-identical).
- Checked: g4_check.py --page P1 23 / 23 (the page shows img_p1_book_gry.webp at its natural 1411 px width, the picture box 403x302 at
  438,140 of the page as before, the taps, hints, review and reveal as before); smoke.py 47 / 47 on the same build; no page
  errors or failed requests.
  `../_before_p1_pic/` holds build.py, README.md, the old source + framed picture (p1_assets/) and the dist's old copy.

The option tiles press as a whole ([tile-tap], 2026-10-28)
- Asked: on pages 4 T2, 5 T3, 6 T4, 7 G1, 8 G2 and 9 G3 the symbol options should be tappable as a whole: the complete option
  shows the tapping animation, not only the white box inside the grey stroke — for the auto tap and the child's tap alike;
  everything else unchanged.
- Found: the tap target was already the whole tile (.dmf-tile carries the onclick), but the press animation (dmfTap: a 6 px
  dip at 35% of .45 s and back) was on the white face alone (.dmf-tile.on .dmf-face). The mark and the name are the tile's
  children, not the face's, and the grey base is the tile's own layer — so on a tap the white box dipped under a mark, a name
  and a grey frame that stood still. The wrong-tap wiggle (wgNo) was on the tile already.
- Built: one CSS rule moved — .dmf-tile.on{animation:dmfTap .45s ease-out} — so base, face, mark and name press together on
  every tap: the demos' auto tap (T2 / T3 / T4, the module adds .on as the mark's name starts) and the child's right tap on
  G1 / G2 / G3. Same keyframes, same timing, same colours (the face's border and shadow rules are untouched: still no blue
  ring), the dim of the other two tiles unchanged. The dist differs from before in style.css only (that rule and its
  comment); index.html and app.js are byte-identical. Measured in Chrome at 1280x720 on G1: tile, base, face, mark and name
  all 5.7 px lower mid-press (the same frame), back at their rest tops 0.6 s later, the face with no animation of its own.
- Checked: demo_check.py and pick_check.py now sample the pressed tile's, its face's, mark's and name's tops in one frame and
  require them to dip together by 6 frame px (5-7, within 0.6 px of each other) and come back, the face animation-free: demo_check.py T2 38 / 38, T3 37 / 37, T4 39 / 39 (the auto tap: the tile, its face, mark and name dip together by 5.98 px
  and come back, the face animation-free, every other beat as before); pick_check.py G1 44 / 44, G2 44 / 44, G3 44 / 44 (the
  child's right tap: 5.98 / 5.69 / 5.98 px, the wrong taps' wiggle as before); smoke.py 47 / 47 on the same build.
  `../_before_tile_tap/` holds build.py, README.md, demo_check.py, pick_check.py and the dist's three files from before.

T3 and T4 without their intro line ([demo-intro], 2026-10-28)
- Asked: remove the title instruction VO "सुनो यह वाक्य बिना रुके पढ़ा गया" from pages 5 T3 and 6 T4; everything else unchanged.
- Built: that line is the two pages' intro clip (vo_demo2_intro and vo_demo3_intro, TTS: "सुनो, यह वाक्य बिना रुके पढ़ा गया ।";
  T2's intro clip says "आइए कुछ वाक्यों के उदाहरण से समझते हैं ।" and stays). On T3 and T4 data.intro_audio is now null and the
  slide's audio.prompt is gone (its prompt_hi, the engine's prompt text — hidden under the band on these pages — is the bar's
  line). The PUNCT_DEMO module needed no change: with no intro source it shows the title bar the moment the page mounts
  (its "else showBand()" path), the engine's play() fires the after-intro step 0.8 s later for a missing clip, and the same
  0.5 s beat follows — so the picture, the sentence bar and the tiles come in 1.3 s after the bar, the sentence's clip 0.65 s
  after they land, and everything from there (the blink, the name, the mark, the second reading, the explanation lines,
  T4's gate) runs as before. The two clips are off the dist (the asset map and assets/Audio; build.py unlinks them after the
  page's copy step, as it does the Chintu files); their sources and word files stay in demo2_assets/ and demo3_assets/.
  The built dist differs from before in those entries only (app.js and style.css byte-identical; index.html's cardData
  diffed field by field: the two slides' audio.prompt / data.intro_audio / prompt_hi and the two asset-map rows).
- Checked: demo_check.py learned pages without an intro line (the bar on mount, nothing sounding until the sentence's clip, no
  intro clip ever, the rest 1.1-1.7 s after the bar; T2 keeps the intro-line checks): T3 36 / 36 and T4 38 / 38 (the bar at 0-26 ms of the mount, the picture / bar / tiles 1.30-1.31 s after it, the sentence's clip
  0.65 s after they land, nothing sounding before it, the intro clip never heard, each remaining clip once, the beats and the
  frame match as before), T2 37 / 37 unchanged (its intro line still first); smoke.py 47 / 47 and gate_check.py 12 / 12 on
  the same build (T4's end still crosses the gate into G1). The first T4 run failed its new check only because the check
  required the bar to be absent from the sampler's first frame — the bar comes synchronously with the mount, so that frame
  may already show it; the condition is gone, the re-run passes with the same timings.
  `../_before_demo_intro/` holds build.py, demo_check.py, README.md and the dist's three files from before (the [band-title]
  build).

The demo and G2 title bars re-worded ([band-title], 2026-10-28)
- Asked: on pages 4 T2, 5 T3 and 6 T4 the title text becomes "विराम चिह्न का वाक्य में प्रयोग ।", and on page 8 G2 the title
  text becomes exactly page 9 G3's; everything else unchanged.
- Built: the title is the blue band's line, data.band_hi (the PUNCT_DEMO / PUNCT_PICK module's .dmf-pill p, 32px Noto SemiBold,
  left-aligned at 179.5,62 of the page, nowrap in a 1075px box). T2 / T3 / T4 had it from the demo intro lines' SHOWN text
  (demo*_assets/vo_demo*_intro.words.json: "सुनो यह वाक्य बिना रुके पढ़ा गया ।"); build.py now sets DEMO_BAND = the new line on
  all three. G2 had T4's text (frame 600:197's bar, [pick-fig]); it now takes G3's, gl["intro"]["shown"] = "वाक्य सुनिए और सही
  चिह्न लगाइए ।" (G1's instruction line, which is also what the three pick pages speak). Nothing else moves: the band's
  geometry is unchanged (the new lines are shorter: their ink ends at x 535 / 597 instead of 581), the intro clips still say
  what they said (the band's text was already independent of them — demo1's clip says "आइए कुछ वाक्यों के उदाहरण से समझते
  हैं ।"), slide.prompt_hi (the engine's prompt bar, hidden on these pages under the band) is untouched, and the built dist
  differs from before in those four strings only (app.js and style.css byte-identical; index.html's cardData diffed field
  by field).
- The reference renders: Figma frame 656:2 (T2) now carries the new line itself; 521:288 (T3), 523:320 (T4) and 600:197 (G2)
  still show the old one in Figma (528:424, G3, shows the instruction line). The band is pixel-identical across all these
  frames except its text ink (checked: 0 px differ outside x 180-595 of the text row), so the checks' renders now carry
  Figma's own rendering of each page's line: demo1 / demo2 / demo3_figma_render_1280x720.png have 656:2's band (36,26
  1208x120) pasted over their own, g2_figma_render_1280x720.png has 528:424's; the rest of each render is as before (the
  old files kept as demo1 / demo2 / g2 *_v2_2026-10-27.png and demo3 *_v1_2026-10-25.png). The band's ink in Chrome is
  within 1 px of centre and 2 px of size of Figma's (180-535 x 68-102 for the demo line, 180-597 x 68-105 for G2's).
- Checked: demo_check.py and pick_check.py now also assert the band's text (TITLE): demo_check.py T2 37 / 37, T3 37 / 37, T4 39 / 39 — the band's text is the new line and its ink sits on Figma's (mine 179-537 x
  68-103, the render's 179-535: centre 1.0 px, size 2 px), the content and whole-frame pixel diffs within their tolerances, every
  other beat as before; pick_check.py G1 43 / 43, G2 43 / 43 (its band now G3's line, ink 179-598 vs the render's 179-596), G3
  43 / 43; smoke.py 47 / 47 on the same build.
  `../_before_band_titles/` holds build.py, README.md, demo_check.py, pick_check.py and the dist's three files from before.

The re-listen page T0B: the two contrast sentences, their meanings, the moral ([relisten-pinki], 2026-10-28)
- Asked: at page 2 (T0B) replace the white box's text with Figma frame 654:567's; after the intro VO (vo_story_r0) the first and
  second sentences appear at the frame's placement and size with the same word-by-word animation synced to their VOs; then
  vo_story_r1 with a little zoom and the same light-yellow highlight behind the whole first sentence while the VO speaks of it,
  the same for the second; then 4.wav, in which the commas light in the same orange with a little zoom when the VO reaches
  that part; then the next button; all in smooth sync; everything else unchanged.
- Built (STORY_RELISTEN keeps its title / box / intro beat and the 🔊 chip; data-driven, the old one-block form still works):
  the box holds the frame's two sentence nodes — "उसे रोको, मत जाने दो।" (654:752: 401 wide, 30px, centred on 540.5,204.5 of
  the card's padding box) and "उसे रोको मत, जाने दो।" (654:753: 390 wide, centred on 540,302.5) — 8 px right of the box's
  centre, as the frame has them (its render: the ink centres at x 647 / 646.5 for a box centre of 640.5). data.lines gives
  each its clip and word times; sfigLine + sfigNarrate read them one after the other (0.6 s between), the words arriving
  on the clip's own clock as on T0. The clips are the user's two "माँ ने कहा ..." takes cut after their "माँ ने कहा," (vo_rec.py
  TRIM: 3.wav from 1.40 s -> vo_story_c1, the comma-after-रोको reading; vo_story_s1.wav from 1.45 s -> vo_story_c2, the
  comma-after-मत reading; the cuts in the pause before "उसे", measured on the waveforms), re-synced to the frame's words
  (story_assets/vo_story_c1 / c2.words.json). Then data.explain_audio = vo_story_r1 (the recording: "यहाँ पहले वाक्य का अर्थ है ...
  जबकि दूसरे वाक्य का अर्थ है ..."), 0.5 s after sentence 2: a cue list on the clip's clock (data.explain_cues, read by vo_rec.py
  off the clip: its "पहले" at 0.68 s and "जबकि" at 5.28 s) lifts sentence 1 (scale 1.06, 0.45 s) on the demos' hot-word yellow
  #FFF1B6 (.sfig-sent.hl, the box hugging the words), then sentence 2 in its place, both plain again 0.4 s after the clip.
  Then data.moral_audio = vo_story_moral (4.wav: "दोनों वाक्यों में शब्द एक जैसे हैं परन्तु विराम चिह्न अलग जगह लगा होने से ..."),
  0.5 s later: at its "विराम" (data.moral_cue 4.2 s) each sentence's comma — its own span (.sfig-mk) split off its word at
  mount — turns the picks' orange #E86A00 and lifts (scale 1.4, 0.45 s); they stay lit; 0.3 s after the clip आगे goes live.
  Each cued clip runs on a rAF tick of its own currentTime (cues not yet reached fire at its end; a 10 s watchdog past the
  authored length stops a stalled clip), so the beats sit on the voice, not on timers. The 🔊 chip replays the whole reading
  (sentences, explanation, moral) with the highlights cleared first; आगे is the reference's disabled pill until the moral
  has ended ([dun-chrome]). 4.wav and vo_story_r1.wav are no longer skipped by vo_rec.py (2 of the 75 remain: G1's राजू lines).
- Measured (the scratchpad's t0b_probe.py, 1280x720, every frame): r0 0-2.79 s; c1 3.44-5.98 (5 words); c2 6.59-9.14 (5);
  r1 9.65-19.95 with sentence 1 lit at 0.66 s of its clock and sentence 2 at 5.26, both off at +0.39 s; the moral 20.84-29.93
  with the commas lit at 4.18 s of its clock; आगे live at +0.32 s; no page errors.
- Checked: relisten_check.py rewritten for the page (usage: relisten2_figma_render_1280x720.png, the frame's render): 36 of 36 pass — the data (c1 / c2 / r1's two cues / the moral's cue), the title with the intro line, the box as it ends, each
  sentence word by word on its clip (no word early, none >150 ms late), sentence 2 0.6 s after sentence 1, the explanation 0.5 s
  after it with sentence 1 lit at "पहले" and sentence 2 at "जबकि" (both within 0.02 s of the cues), both plain 0.4 s after the clip,
  the commas lit at "विराम" (0.02 s), आगे the disabled pill through every clip and live 0.32 s after the moral, the 🔊 replay of
  the whole reading (highlights cleared, commas lit again, आगे back), आगे -> T1 with no extra gate, G4 clean of story styling,
  the title / box / two sentence nodes within 0.17 px of the frame on one line each in Noto SemiBold 64 / 30 px, the title + box
  pixel-matching the frame's render (0.94% of the area, 3 solid px over the whole card), no page errors or failed requests.
  Re-run after it on the same build: smoke.py 47 / 47, gate_check.py 12 / 12, story_check.py 58 / 58 (the T0 build untouched).
  `../_before_relisten_pinki/` holds build.py, vo_rec.py, relisten_check.py, README.md and the dist's three files from before
  (the files rebuilt from that build.py; their asset map also lists the three clips this change added, since derived.json
  is shared).

The story page T0 retold in four beats ([story-pinki], 2026-10-28)
- Asked: at page 1 (T0) replace the picture and the text with Figma frame 652:3's and make its VO; when that sentence is over,
  frame 652:192's picture and text on the same screen, then 660:127's, then 653:381's — each with the same synced animation —
  and then the next button; everything else unchanged. Then: the first two sentences centred in the white box like the third
  and fourth.
- Built: the STORY_LISTEN page keeps its layout, module and beat animation (the picture in the grey-bordered frame, the text
  word by word in the white box, the finished text leaving a second after its clip, the next picture over the last, its clip
  once it has landed, आगे once the last clip ends) and gets FOUR beats (data.beats; the module was already N-beat):
  1 "पिंकी बोली, “माँ बिल्ली रसोई में जा रही है।”" (652:3), 2 "माँ ने कहा, “उसे रोको मत जाने दो।”" (652:192), 3 "पिंकी ने पूछा,
  “क्या, उसे जाने दूँ ?”" (660:127), 4 "माँ ने कहा, “उसे रोको, मत जाने दो।”" (653:381) — the texts as the frames spell them,
  punctuation included (beats 2 and 4 differ by one comma). The pictures are the frames' own source bitmaps (download_assets:
  1774x887 for 1-3, 1672x941 for 4, saved as story_assets/img_story_pinki_{cat,listen,ask,maa}.webp) cropped by CSS exactly as
  each image node sits in its 430x224 box (.sfig-img.b1 -14,-3 458x229; .b2 -16,-4 462x231; .b3 -14,-2 458x229; .b4 0,-9
  430x242). The text boxes are the frames' nodes (.sfig-text.b1 427 wide centred on 532.5, 26px; .b2 / .b3 384 wide on 532,
  28px; .b4 395 wide on 531.5, 28px). The opening line "आइए इन वाक्यों को सुनते हैं।" (vo_story_s0, [vo-rec]) still comes first.
- The VOs: the four recorded takes in the user's batch ARE these lines (heard with whisper: 1.wav "पिंकी बोली माँ बिल्ली रसोई में
  जा रही है", 2.wav "पिंकी ने पूछा, क्या उसे जाने दूँ?", and two "माँ ने कहा उसे रोको मत जाने दो" — vo_story_s1.wav and 3.wav —
  told apart by their pause, measured on the waveforms: vo_story_s1.wav breathes after "मत" (beat 2, no comma), 3.wav after
  "रोको" (beat 4, "उसे रोको, मत जाने दो")). So no TTS was generated: vo_rec.py (RENAME) re-containers them as vo_story_b1..b4
  (Opus, assets/Audio), and re-derives each beat's word times from the recording (story_assets/vo_story_b*.words.json; a mark
  such as "?”" lights with the word before it). 4.wav (the moral: "दोनों वाक्यों में शब्द एक जैसे हैं परन्तु विराम चिह्न ...")
  and vo_story_r1.wav (the two meanings) belong to this story too but no page carries them yet: T0B still re-reads the Chintu
  story (its TTS lines), as asked ("rest keep everything exactly the same"). The Chintu beats' files (img_story_chintu*.webp,
  vo_story_s1 / s2.ogg) are removed from the dist; their sources stay in story_assets/.
- The centring: the frames' texts end with spaces (two on the first), which this build had first reproduced as trailing
  no-break spaces; on beats 1 and 2 that space wrapped onto a second line and lifted the text 17 px, and Figma's own renders
  show no such shift anyway (every sentence's ink within 1.5 px of the box's centre). The rule is gone: all four sentences now
  sit on the box's centre (ink centres within 0.5 px, measured in Chrome at 1280x720).
- Checked: story_check.py rewritten for N beats (usage: the four renders story_b1..b4_figma_render_1280x720.png): 58/58 — the opening line then the four beats' word sync (none early, none late), the three turns (text leaves at 1.0 s, picture at the turn, the next clip ~0.65 s later), a 🔊 tap in the first turn ignored, the disabled pill through the beats and the live, breathing one once the last clip ends, the replay of the last beat, a stalled last clip, every frame element within 1 px of its frame and each beat's picture + text box pixel-matching its render (under 5 %), आगे -> T0B; and the whole suite after it (see the [vo-rec] checks line).
  `../_before_story_pinki/` holds the dist's three files as built just before (rebuilt from the reversed edit, since both
  changes happened in one uncommitted session), build.py, README.md, story_check.py and the Chintu story assets from before.

The recorded voice-overs in their places ([vo-rec], 2026-10-28)
- Asked: "I have added the folder (voiceovers) which contains all the new VOs so now implement all these VOs to their respective
  places and it must be sync." The folder (`HI02H12_L01_S01_dist/voiceovers/`, 75 wavs, 24 kHz mono; copied to `vo_rec/` as the
  build's source) holds the 71 lines of the VO manifest (named by Audio ID) and four numbered takes. Every file was heard with
  faster-whisper (small, Hindi, word timestamps; `vo_rec/transcripts.json`) and checked against the manifest's script: 63 of the
  71 named lines are their script (whisper's spelling aside); the demo's sentence / full reading and the recap's पूर्ण-विराम
  example say "पिंकी" where the manifest says "रीना" (the artist worked from the renamed frames: used, the recap example's text
  changed to "पिंकी स्कूल गई ।" to match); G1's sentence and hint 3 say "राजू गेंद से खेल रहा था" where the frame (656:66) shows
  "पिंकी गेंद से खेल रही थी" (NOT used: the TTS sentence stays, hint 2 is said again in hint 3's place — re-record with पिंकी); the
  story recordings are a DIFFERENT story: 1.wav "पिंकी बोली माँ बिल्ली रसोई में जा रही है", 2.wav "पिंकी ने पूछा, क्या उसे जाने दूँ?",
  3.wav "माँ ने कहा, उसे रोको मत जाने दो", 4.wav "दोनों वाक्यों में शब्द एक जैसे हैं परन्तु विराम चिह्न अलग जगह लगा होने से वाक्य का पूरा
  अर्थ ही बदल गया", vo_story_s1 "माँ ने कहा उसे रोको मत जाने दो", vo_story_r1 "यहाँ पहले वाक्य का अर्थ है ... दूसरे वाक्य का अर्थ है ..."
  — none of it is the चिंटू / दादी story the pages T0 / T0B show (frames 435:5, 476:198, 488:190), so those six are NOT used and the
  story's run-on and re-read keep their TTS lines; the two intro lines (vo_story_s0, vo_story_r0) are the recordings.
  (Later that day the user re-pointed T0 at that very story — frames 652:3 ..: see [story-pinki]; 1 / 2 / 3.wav and
  vo_story_s1.wav are its four beats now; 4.wav and vo_story_r1.wav still wait for a page.)
- The pipeline: `python -I -X utf8 vo_rec.py` (then build.py) — re-containers each used recording to assets/Audio/<ID>.ogg
  (Opus 48 kHz, no gain: the recordings sit within 2-4 dB of the clips they replace), cuts vo_stamp_sent4 (15.4 s, the deck's one
  line for the letter's last block) into rounds 4 and 5 at the word boundary before "उनके" (4.34 s), re-derives every synced
  line's word times (the *_assets/*.words.json files build.py already reads) by lining the page's SHOWN words up with the clip's
  heard words (an order-keeping fuzzy match, nukta-blind, a bare mark matched to the word the voice says for it — "पूर्णविराम" for ।
  in the G4 options; words the clip does not say — T4's "अल्पविराम," tokens, the picks' bare ।/? — spread over the pause between
  their neighbours, so a slot lights in the voice's pause), and reads the gate caption's cue (the start of "चलिए" in
  vo_pt_tutorial: 2940 ms). `vo_rec/derived.json` carries the applied IDs + texts, the skipped files with reasons, the cue.
- build.py [vo-rec] gives the card the 68 clips (assets.audio + audio_text) and the deck's beats their places (JS hooks, all
  data-driven: a page without the field behaves as before):
  T0 "आइए इन वाक्यों को सुनते हैं।" (data.intro_audio) before the story, the chip waiting it out. T1 the lead "आपने देखा, ..."
  (data.lead_audio) before the intro, the title still out; the nine row lines recorded + re-synced. T2-T4: the sentence and the
  full reading recorded + re-synced; the mark's name at the tile = the recap's recorded names (vo_recap_*_name — the TTS
  vo_demo1_purn / demo2_prashn / demo3_alp retired); T2: the conclusion (vo_demo1_conclude) after the full reading; T3: the
  explanation (vo_demo2_explain) after the sentence, "अब दोबारा देखिए ।" (vo_demo_again) before the full reading, the conclusion
  after it; T4: the explanation and "अब दोबारा देखिए ।" (a 350 ms breath before each such line, 300 ms after; T3's / T4's full
  readings do not name the mark: the ? lights as the sentence ends, the commas in the pauses). G1-G3: the intro (vo_g1_intro) on
  all three, G2's / G3's sentences recorded; the right tile = "शाबाश!" (vo_ok, data.ok_audio) in the name's place; the deck's hint
  ladder on wrong taps — 1st = hint 1 (vo_build_hint1), 2nd = hint 2 (vo_build_hint2), 3rd and later = hint 3 (vo_g2_hint3 /
  vo_g3_hint3; G1: hint 2 again) + the pointing hand under the right tile until it is tapped (the sentence picks' reveal hand,
  .dmf-hand) — each line 0.5 s after the wiggle, skipped if something still speaks. G4 / P1 / P2: the prompts (vo_g4_prompt;
  P1 / P2 their own vo_p1_prompt / vo_p2_prompt), the nine option lines recorded + re-synced; the 1st wrong = hint 1 (vo_g4_hint1
  / vo_pick_hint1, the try_again slot), the 2nd = the three pills read (the engine's review = the deck's hint 2 note), the 3rd =
  "यह सही वाक्य है, इसपर टैप कीजिए" (vo_pick_hint3, audio.hint3) and then the hand; the right pill first try: "शाबाश! यह सही वाक्य
  है ।" (vo_ok_pick, audio.ok) then its own line with its words lit (the guided tap after the reveal: the ding + confetti alone, as
  before). L1: the narration (vo_letter_intro, 11.4 s) over the girl writing with the shimmer; the scene's beats (the thinking
  girl, the bubbles, the cloud, the chime, the letter) follow it. L2: the instruction recorded; each later round opens with the
  deck's line for it before its stamps pop in (round 2: vo_stamp_intro again; 3: "यह वाक्य सुनकर देखिए ..." = vo_g1_intro; 4 and 5:
  vo_stamp4_intro), the idle reminder says that round's line; the five sentences recorded + re-synced; wrong drops per round —
  1st = the wiggle alone, 2nd = hint 2 (vo_stampN_hint2), 3rd and later = hint 3 (vo_stampN_hint3; rounds 4 / 5: the open slot's
  own line by its mark — vo_stamp4_hint3_prashn / _purn / _alp) + the guidance glide to the open slot (hint(force): in a round
  without guidance too); a round's last slot = "शाबाश!" (vo_ok) with the chime. The title's welcome (vo_landing) and the first
  gate's line (vo_pt_tutorial, caption at 2940 ms) recorded. The celebration keeps the reference's vo_well_done ([cel-vo]).
- Still TTS (no recording in the batch): the three demo intros (the bar's line: vo_demo1_intro "आइए कुछ वाक्यों के उदाहरण से समझते
  हैं", vo_demo2/3_intro "सुनो, यह वाक्य बिना रुके पढ़ा गया"), the two later gates (vo_pt_guided, vo_pt_practice), the story's run-on
  and re-read (vo_story_s1 / s2 / r1), G1's sentence (vo_g1_sent). The VO manifest's "when" line for अल्प विराम is the deck's full
  sentence ("थोड़ा रुकने के लिए या अलग-अलग नाम ...") while the frame's row shows "वाक्य में थोड़ा रुकने पर": the row's words light
  over the first 1.2 s of the recording and the line runs on.
- Measured (the scratchpad's vo_flow_probe.py / vo_probe2.py / vo_probe3.py, every page driven, every play() logged): T0 s0 then s1;
  T0B r0 then r1; T1 lead 0 s, intro 6.9 s, purn_name 13.1, _when 15.1, _eg 17.6 ...; T2 intro, sent 5.1, purn_name 11.0, full
  13.8, conclude 17.9, T3 at 26.2; T3 intro, sent 5.0, explain 7.5, prashn_name 17.2, again 20.8, full 23.1, conclude 28.3; T4
  intro, sent, explain 9.4, alp_name 21.9, again 25.3, full 27.5, the gate; G1-G3: intro, the sentence, wrong 1 → hint1, wrong 2 →
  hint2, wrong 3 → hint3 (G1: hint2) + the hand, the right tile → sfx + vo_ok; G4 / P1 / P2: the prompt, wrong 1 → hint1, wrong 2 →
  the three pills, wrong 3 → hint3 then the hand; G4 right first try → vo_ok_pick 5.3 s then vo_g4_o1 8.3 s; L1 narration 0 s, the
  chime 19.0 s, the pop / paper on the tap; L2 intro 0.4, pops, sent 6.3, the right drop → thud, chime + vo_ok; round 2 opens with
  vo_stamp_intro (23.3 s), sent2, wrong 1 → the wiggle alone, wrong 2 → hint2, wrong 3 → hint3 with the right stamp lifting and
  gliding (27 samples of 100 ms), the right drop → vo_ok. No page errors anywhere. smoke.py 47/47 (its wait for the letter's
  pulsing envelope lengthened for the narration).
- Found by the page checks the same evening, fixed (all in the same tag): (1) build.py's asset steps copy each page's clips
  from its *_assets/ folder into the dist on EVERY build — so the 36 recordings vo_rec.py had written into assets/Audio
  (the recap rows, the demos' sentences and full readings, G1's intro, G2's / G3's sentences, G4 / P1 / P2's prompts and
  options, the stamp instruction and sentences) were put back to their TTS clips by the build that followed, with the
  recordings' word times on them. vo_rec.py now writes each recording into the folder build.py copies it from as well
  (the TTS original kept beside it as <ID>.tts.ogg), and an audit decodes every built clip against its recording's length
  (72 of 72 within 60 ms). (2) The alignment: whisper's last-word END may overrun the file (vo_demo3_sent: 4.72 s in a
  3.95 s clip), which put a mark's time past the clip's end; a line the recording says differently (the अल्प-विराम "when"
  row: 2 of 5 words matched) stacked three words at 0 s; whisper's joined words ("उड़ारही") gave two words one time.
  align() now clamps to the clip's length, spreads the shown words evenly when fewer than half match, spreads joined words
  over their span, and lets a bare mark take a free heard word (its spoken name, "लड़की पूर्णविराम पतंग") or else the word
  before it. (3) The engine's sfigNarrate tick could hide the last word again after the clip's end (the recap's "?" stayed
  off and its p wrapped): the tick now stops once the clip has ended. (4) The checks themselves: the three story-page
  checks still watched the pre-[dun-chrome] आगे (<img> arts, nextBtnPulse, a 198x90 box) and threw in the page — now the
  text pill (.active, its ::after navBreathe, 170x62), and its disabled art IS shown through the clips (the reference's
  way, as [dun-chrome] 2 says); demo_check / pick_check / g4_check / gate_check / letter_check / stamp_check learned the
  new beats (clip IDs, the explain / again / conclude lines, the praise before the pill's line, the hint ladder + hand,
  each page's own prompt, the narration before the letter scene, each round's own line before its pops, the 2940 cue).
- Checked (every page check + smoke on the final build of the day, after [story-pinki]): story_check 58/58 (the four-beat page, see [story-pinki]), relisten_check 26/26, recap_check 46/46, demo_check T2 36 / T3 36 / T4 38 all pass, pick_check G1 / G2 / G3 42 each all pass, g4_check G4 / P1 / P2 23 each all pass, stamp_check 126/126, letter_check 39/39, gate_check 12/12, title_check 16/16, smoke 47/47 — no page errors, no failed requests anywhere.
- `../_before_vo_rec/` holds the dist's three files, build.py, README.md, every check script, every *_assets/*.words.json (words/)
  and the 38 replaced clips (Audio/, from git HEAD) from before.

The celebration's line is the reference's ([cel-vo], 2026-10-28)
- Asked: take https://hi-02-h04-l01-s01-dun.vercel.app/ as the reference and "apply the exact same VO, bird animation and the finish
  button exactly the same at the celebration screen". Both celebration screens were probed in Chrome at 1333x750 (the
  scratchpad's cel_probe.py: the last slide mounted, then every 40 ms the sprite's sheet + frame + box, the finish button's class /
  box / look / animation, the clip and its clock, every play(); screenshots; then the tap). Already the same, value for value
  ([dun-chrome] 7): the standard confetti sound at 0.45 on the mount; the bird (.cel-art) on the शाबाश sheet - the jump 0-29 at
  45 ms a frame from the screen's first smooth paints, the landing 30-35 - then the talk sheet lip-synced to the line, then the
  idle loop; 314x420 at 509.5,79 at rest; the finish button (the gold pill 133.6x88 at 599.7,521, #FCB717, 4 px white ring, the
  arrow glyph 37.6x52) grey (.55, grayscale) and untappable while she speaks, then celArrowPulse 1.3 s; the tap = the standard
  next sound at 0.9 and the hand-over (ours also sends this engine's completion events and takes the tap once; the reference's
  button stays pressable - a difference of plumbing, not of look). The ONE difference was the LINE: this lesson's vo_celebrate
  (4.7 s, "बहुत बढ़िया! तुमने सही जगह रुकना ... सीख लिया।") in place of the reference's vo_well_done (2.94 s, "बहुत बढ़िया, दोस्त!
  तुमने कमाल कर दिया!") - and with it the beak's bits and the moment the arrow goes live (6.6 s in here, 4.9 s there).
- Now the reference's own clip and sync: its vo_well_done.wav re-containered to this engine's .ogg (Opus 48 kHz like every clip
  here; `dun_assets/Audio/vo_well_done.ogg`, 2.95 s, nothing changed in time), the reference card's own beak bits (117 x 25 ms,
  `dun_assets/cel_bits_ref.json`, with its text) and its text in the card: the CEL slide's audio.prompt + prompt_hi, assets.audio +
  audio_text, end_anim.vo + bits + step_ms (build.py [cel-vo], after the [dun-chrome] card step). vo_celebrate.ogg stays in
  assets/Audio, unused. NB the VO manifest (HI02H05_L03_S01_VO_Manifest.xlsx, 2026-10-28) still lists the celebration line as
  vo_celebrate with the old text; that row is now vo_well_done, "बहुत बढ़िया, दोस्त! तुमने कमाल कर दिया!" (the reference's recording
  is used as is, so nothing to record).
- Measured after (cel_probe.py, three runs each): the line's play() 1712 / 1712 / 2071 ms after the mount here, 1690-1704 there
  (the one slow run = the runner's own "three smooth paints or 0.7 s" start, a headless hiccup the reference's identical runner
  can have too); vo_well_done.ogg from the landing, 2.9 s, the talk sheet's beak following its bits; the arrow live 5.1-5.2 s
  in (4.9 there: the same gap after the line); the sprite and the button boxes identical to the reference's to 0.1 px; the tap:
  sfx_next_button at 0.9, lesson_complete + proceed posted. `../_before_cel_vo/` holds the dist's three files, build.py and
  README.md from before.

The speaker chip on the title-bar pages T2-T4, G1-G3 ([band-chip], 2026-10-28)
- Asked: "From page 4 T2 to page 9 G3 why haven't you placed the speaker button icon just like the other pages, along with the
  exact same animation? Place the exact same speaker button icon on these pages as well with the same animation effects. Rest keep
  everything exactly the same." The six pages are the Figma-bar pages (T2, T3, T4 = PUNCT_DEMO; G1, G2, G3 = PUNCT_PICK). They
  mount in the tutorial card (the whole stage, .sfig-full), which already carries the engine's .tut-audio chip - the very same
  inline-SVG speaker as the header chip of G4 / P1 / P2, wired to replaySlideAudio and to setPlaying's .playing / vo-disabled -
  but [demo-fig] had hidden it together with the standing Swiftie on 2026-10-25 (the frame's only Swiftie is the head in its
  title bar, and the chip had sat at that absent bird's feet). The chip is shown again, placed as G4's header chip is to ITS
  bird: G4's chip is 66 stage px at (94.5,80) by the 118 px circle at (16.5,18), i.e. its centre .8814 r right of and .6102 r
  below the circle's centre, on the bird's bottom-right shoulder; the bars' circle (.dmf-head) is 121.34 x 124.97 stage px at
  (37.49,27.08), so the chip's box is (118.6,94.7) 66 x 66 in stage px (the card IS the stage on these pages).
- The look and the states are G4's: the drop shadow on the element and the in-SVG shadow off (the ring's bottom would be
  clipped), hover 1.06 / press .95; grey (opacity .5, grayscale, brightness 1.2) and untappable while a line speaks
  (body.vo-playing), switched at once as there; the arcs blink while a line speaks (.playing, wv1 / wv2) and stand solid at rest;
  and - the reference's header-chip rule, [SPK-AFTER-VO] - grey until the page's opening lines are over: on T2-T4 the demo runs
  itself to the end (the engine's replaySlideAudio refuses the tap while state.demoRunning anyway), on G1-G3 until the tiles are
  the child's (.sfig-in.dmf-live); then a tap reads the sentence again, word by word highlighted (state.replayAudio, the same read
  as the 7 s idle reminder), the chip grey with its arcs blinking meanwhile. It comes in with the title bar (bandChipIn, the
  bar's own .55 s settle from -14 px / .97, fading up to whichever opacity the state has - the keyframe's end reads --chip-op,
  so a grey chip lands on .5, a live one on 1, no fill to snap from; nothing is drawn until the bar is in). CSS only
  (build.py's band_chip_css, appended after the [dun-chrome] block): the pages' modules, flows, clips, boxes and every other page
  (T0 / T0B / T1's card chip, G4-P2's header chip, L1, L2) are untouched. L2's bar (page 14) was not asked for and is as it was.
- Measured (the scratchpad's chip_probe.py, 1333x750): G1 - before the bar: opacity 0, untappable, scaled .97; with the bar in and
  the intro / sentence sounding: 66x66 at 118.6,94.7, grey (.5, grayscale), pointer-events none; the moment the tiles go live and
  nothing speaks: opacity 1, colour, tappable, arcs solid; a tap: vo_g1_sent plays again with the words lit (.hot), the chip grey
  and wv1 blinking; after it: colour again. T2 - 172 samples through the demo: always grey and untappable, state.demoRunning
  true throughout, arcs blinking exactly while a line speaks. demo_check.py (T2 / T3 / T4) and pick_check.py (G1 / G2 / G3) now
  expect the chip (its box, grey through the opening lines; the pick pages also: live once the tiles are, the tap's re-read, grey
  + blinking meanwhile, colour after) instead of "no chip", and leave the chip's measured box (plus its shadow) out of their
  pixel diff against the Figma render, as they do the bar's live bird head (the grey disc over the pale pill had added ~480
  solid differing px on the pick pages, just over their 0.05 % bar; ~330 on the demo pages, just under). Results: smoke 47/47;
  demo_check T2 36 / T3 36 / T4 38 all pass; pick_check G1, G2, G3 39 each, all pass. `../_before_band_chip/` holds the dist's
  three files, build.py, README.md, demo_check.py and pick_check.py from before.

The cover's sky seen, the play button's fade ([cover-sky], 2026-10-28)
- Asked (the cover alone, again): take https://hi-02-h04-l01-s01-dun.vercel.app/ as the reference and apply, exactly the same, the
  cover page's background animation and the play button's placement, position, sound, appearing animation and look. The reference
  page is unchanged since [dun-chrome] (md5 64ddd90b, the local copy still byte-identical). Both covers were probed in Chrome at
  1333x750 (the scratchpad's cover_probe.py: every 100 ms the sky and the glow, the button's class / box / computed opacity /
  animation, the bird, the chip, every play(); screenshots through the reveal and the tap) and compared value for value. Already the
  same in both: the glow (sgBreathe 6.5 s, the same gradient), the 87 stars on the kit's own lanes (the per-star size / speed /
  delay are random per load there and here alike), the hole 40 px inside the card, the button's art (btn-play.svg), 140 px,
  centred on the card with its bottom edge 2 px above the card's bottom, hidden until the welcome has ended, then sgBtnReveal
  .52 s cut over by sgBtnPulse 1.4 s / 1.04 at ~.3 s, the tap = the standard play sound at 0.8 and the tutorial line at once (the
  reference's sfx_std_play.wav is this file's sfx_play_button.ogg). Two things were NOT the same, both in the 10-27 port's own CSS:
  1. The stars and the glow were built (87 <i>, sgBreathe running) but never SEEN: the kit's sky-adapt rule
     `.start-gate{background-image:startnew_bg_plain.webp}` (meant for the gate off the title page) painted a second sunburst on
     the start gate, which sits in the stage at z 80 above the fixed sky layer at z 0. The reference keeps its gate transparent on
     the title page by its own early rule `body.is-start .start-gate{background:transparent}` (which its kit block silently relies
     on, and which this file never had: its gate's base rule is transparent, but the kit's later same-specificity rule won). That
     rule is now in the [dun-chrome] block. A side effect put right with it: the first gate's field is now the plain blue (the
     .start-bg's #7FC8F4, TOTA-GATE-NO-STARS) instead of the gate's own sunburst - the reference's look.
  2. The pop-in had no fade: the ported `.sg-fig .sg-btn, .sg-fig .sg-btn.ready` rule carried `opacity:1 !important;
     filter:none !important` (the reference has those two only on its waiting state, :not(.ready)), and an !important
     declaration beats a keyframe, so the disc appeared fully opaque at scale .55 instead of fading in from 0. Dropped; nothing on
     this file dims .sg-btn (grep: no opacity / filter rule on it).
- Measured after (cover_probe.py on the built page): at the moment .ready lands the button's computed opacity is 0 (was 1; the
  reference's is 0), at ready + 120 ms it is 1 at scale .99, then 140x140 at rest and breathing; the stars, sparks, rings and dots
  drift around the card and the glow breathes under it; the tap: sfx_play_button at 0.8, vo_pt_tutorial 30 ms later; the first
  gate: the blurred cover over the plain blue field, as the reference's tap+1.75 s shot. The build is still byte-identical to
  the previous dist but for the two CSS changes (the unchanged build.py was run first and reproduced the dist exactly; the clone
  of github.com/siddharthsharma-ctrl/Ek-aur-Anek that build.py takes as its first argument is not under _reskin_tools/ref - clone it
  into the scratchpad, depth 1, commit 677222f). title_check.py has two new checks: the start gate's computed background is
  none / transparent on the cover, and the button's opacity read synchronously by a MutationObserver when .ready lands is "0";
  ALL PASS (the frame's geometry within 0.28 px, the card's pixels 0.83 % off, the welcome / button / chip / bird / sky / burst
  as before); smoke.py 47/47. `../_before_cover_sky/` holds the dist's three files, build.py, README.md and title_check.py from
  before.

The chrome of HI02H04_L01_S01 on this file ([dun-chrome], 2026-10-27)
- Asked: take https://hi-02-h04-l01-s01-dun.vercel.app/ as the reference and apply, exactly the same, (1) the cover page's
  background animation and the play button's placement, sound, appearing animation and look, (2) the next button, its sound,
  placement, look and animation, (3) the bird animation and the bird animations in the title-bar circle wherever used, (4) the
  speaker button's placement, animation and functionality wherever used, (5) the confetti and the transition screens, (6) the
  background music exactly as there till the end, (7) the celebration screen replaced by that file's; everything else unchanged.
- The reference is the same SwiftPAL engine family as this file's chrome (Ek-aur-Anek is 2026.07.28t, the reference is
  2026.07.16i plus ~90 later override blocks). The local copy `Suresh's File/HI02H04_L01_S01-20260916T080241Z-1-001/
  HI02H04_L01_S01/HI02H04_L01_S01.html` is byte-identical to the live page (md5 64ddd90b), so its code and assets are the source.
  The blocks that carry the seven asks are kept verbatim in `dun_assets/blocks/` (cut by their own <style id> / <script id> and
  kit BEGIN/END markers; build.py reads them and applies the adaptations listed in its [dun-chrome] section); the reference's
  assets in `dun_assets/UI/` (the Ek-aur-Anek versions of the six files that get overwritten are kept once in
  `dun_assets/_replaced/`). Only three reference files were NOT needed: its sfx_std_play / next / confetti are this engine's
  sfx_play_button / sfx_next_button / sfx_celebrate (correlation 1.000, same cuts), so only their volumes changed (0.8 / 0.9 /
  0.45, the reference's STD_SFX_VOL); its bgm_standard_2.wav is this file's standard_background_music_2.mp3 note for note.
- 1 (cover): the FLN animation kit's sky - the breathing glow (sgBreathe) and 87 drifting stars (M.sky.init: 29 lanes x 3 layers,
  the kit's own builder, in place of the 29 static ones; the reference's bgdeco_star / star_o / spark art) with a hole 40 px
  inside the card and the sky-burst toy (a tapped star pops with a WebAudio pop) - over the reference's plain sunburst
  (startnew_bg_plain.webp, its painted stars removed) in place of the Figma frame's title_bg.png; the Figma card art is as it was.
  The play button is the reference's gold disc (btn-play.svg, 140x140 on the stage, centred, its bottom edge 2 px above the card's
  bottom - the card's 9 px border is inside its box, hence bottom:calc(2px / var(--fig-s) - 9px)), hidden until the welcome has
  been heard (this engine's landing-play-ready = the landing line has played and nothing speaks), then it pops in (sgBtnReveal
  .52 s) and breathes (sgBtnPulse 1.4 s / 1.04); its tap: the standard play sound at 0.8, the welcome cut, the tutorial gate - no
  music yet. The cover's bird is the reference's wave file (new_landing_swiftee_anim.webp, its version; 208 px, 24 px left of and
  12 px under the card's bottom-left corner, as there), started afresh as the loader fades so the whole wave is seen, tappable
  (the welcome again); the speaker chip sits at its feet (70 px, left 83 / bottom -12 of the card), grey until the play button is
  ready and while a line speaks. The Figma frame's own Swiftie (title_swiftie_hello + the wave-with-VO logic) is gone from the
  page; its [title-fig] script is left in app.js and returns at once (its elements are not there).
- 2 (aage): the reference's NAV-NEXT-BTN + NAV-PULSE verbatim: the button is a bare text button again (no <img>s), drawn by two
  pseudo-elements - the disabled pill + arrow (btn-next-disabled-pill / -arrow.svg) always, the enabled pill + arrow fading in over
  it in .3 s on .active and breathing (navBreathe 1.4 s / 1.04, on the art, never the box); 170x62 on the tutorial pages, 190x62
  elsewhere (the reference's boxes), in the bottoms this file already gives it (128 / 138 / 10 px: the Figma pages' places); a page
  that hides it inline (the self-advancing pages) keeps it hidden; the standard next sound at 0.9 on the tap.
- 3 (the bird): every Figma title bar's circle (.dmf-head on T2-T4, G1-G3, L2) shows the engine's LIVE head: the mascot image's
  src is mirrored into it (and on every mount), so it celebrates on a right tap, tries again on a wrong one (the pick module now
  calls setSwMood("tryagain") there) and rests on the talking head - inside the circle, as the reference's header bird (not
  popping out of it as the Ek-aur-Anek .anim rule did; the circle keeps the frame's own size and ring). G4/P1/P2's engine header:
  the reference's 118 px circle at 16.5,18 (#9DDBF5, 4 px white ring, overflow hidden) with its chip at the bird's shoulder
  (94.5,80 - already so). The cover's, the gates' and the celebration's birds are the reference's own files (1, 5, 7).
- 4 (the speaker chips): the glyph was already the reference's (the inline SVG of #audioChip and #sgVo is byte-identical); the
  cover chip as in 1; the header chip grey (opacity .5, grayscale) while a line speaks (body.vo-playing, set in setPlaying - the
  reference's flag; G4/P1/P2 had it as .vo-disabled already); the story pages' card chip was given the reference's place on
  2026-10-21; the waves blink only while a line speaks and stand solid at rest (TOTA-WAVES-IDLE). NOT ported: the reference's
  [SPK-AFTER-VO] "grey until the page's opening lines are over" - it keys on that lesson's own page scripts (autoPlayChain / its
  story intro), while this file's Figma pages own their audio flows, so the hold would never release there; the chip here is grey
  exactly while a line speaks.
- 5 (gates + confetti): the gate is the reference's GATE-REF-ANIM, verbatim but for this engine's clip path rule, GameBus for
  SwiftPAL and this lesson's own caption moments: its bird (peeking_talk_up.webp, 52.8 % of the screen, bottom-anchored, lifted in
  over .3 s already talking), the clip at once, the headline written left to right (pgWipe .9 s) at the moment the clip says its
  words - 2850 / 3540 / 210 ms into this lesson's vo_pt_tutorial / _guided / _practice (the last phrase group's onset, read off
  the clips the way the reference's 3660 / 3940 / 1120 were off its; the engine used to reveal the tutorial title at 3150 ms),
  the 4 s minimum hold (GATE_MS; the engine held 2.8 s), the first gate's bird sinking back (pgPeekDown .34 s); the scrim .35 +
  blur 10 (was .6) over a plain blue field (the sky off, the cover's sunburst dropped while gating); the cover visible unblurred
  behind the first gate. Confetti = CONFETTI-REF on this engine's own kit burst: 100 pieces (was 80), falling 1.6-2.6 s (was
  1.1-1.8), 1.5x (--fx-size, sized with --scale), the layer at z 5000 (under the gate; was 100001), the standard confetti sound at
  0.45 (was .85). afterConfetti (the wait before advancing) is this file's as before.
- 6 (the music): BGM-DUCK verbatim on this file's mp3: one <audio> made at load, started by the first page's mount (the play tap
  no longer starts it; the cover has no bed), 0.13 at rest, ducked to 0.03 under ANY sound - every Audio element's play() (voice,
  sfx, the letter page's piano loop, the stamp page's pops) and every WebAudio source node (the kit's pops, the engine's tones)
  through two prototype wrappers - 180 ms down, 600 ms up, 150 ms after the last sound; faded out (600 ms, then paused) when the
  celebration mounts, back on a page in range. This engine's own fadeBackgroundMusic / startBackgroundMusic are no-ops once the
  bed exists (window.__bgm), so the letter page's duck/restore calls do nothing (the bed ducks under its loop by itself) and
  `backgroundMusic` is the bed's element (the checks read its volume).
- 7 (the celebration): the reference's screen, verbatim: its sunburst end_screen.webp (its version) with the sky's soft radial
  hole, the CELEBRATION mount rewritten to the reference's (the standard confetti sound at 0.45, the star burst, no text, the
  signals, the arrow shown at once) with this engine's own aage-badhen tap (the standard next sound, the completion events, the
  hand-over); the screen moved to <body> (full-bleed, TOTA-END-FULLBLEED); the three-sheet Swiftie (cel_shabaash / cel_talk /
  cel_idle, 6x6 frames of 329x440; CEL-SWIFTIE: the jump 0-29 at 45 ms, the landing 30-35, THEN the line, lip-synced on the talk
  sheet from the card's end_anim.bits, then the idle loop) in the stock mascot's place (sw_lg_celebrating_anim.webp hidden); the
  gold arrow pill (END-FINISH-BTN: #FCB717, 4.54 px white ring, the 52 px arrow glyph, scaled by --scale) waiting dim and
  untappable while she speaks, then pulsing (celArrowPulse). The LINE is this lesson's own vo_celebrate, not the reference's
  vo_well_done: its beak bits (dun_assets/cel_bits.json, 187 x 25 ms) were derived by the detector that best reproduces the
  reference card's own bits on its clip (RMS per 25 ms, open above half the local max over +-12 frames and within 18 dB of the
  peak: 98.3 % agreement on vo_well_done). The card carries end_anim (the reference's frame lists, this clip's bits) and the
  celebration slide's sfx.
- Measured on the built page (chrome_shots2.py / dun_probe.py in the scratchpad, 1333x750): the play button ready 12.7 s in
  (after the 8.6 s welcome), 140x140 at 589,463, breathing; the tap: sfx_play_button at 0.8, vo_pt_tutorial at once, the story's
  line and the bed 4.7 s later; T0's aage 170x62 at 582,550, the disabled art, then the enabled art with navBreathe; the bed 0.13
  at rest / 0.03 under a line / 0.13 again a second after; a tapped star pops; the first gate over the unblurred cover on a plain
  field with the sky off; the guided gate: the bird 396 px lifted in, the headline at 3540 ms (96 px #CD0FD5 at top 271, wiped
  in), G1 at 5.2 s; G1's title-bar head: sw_head_talking -> tryagain on a wrong tap -> celebrate on the right one; 100 confetti
  pieces at z 5000; G4's bird 118 px at 17,18 with the chip at 95,80; the celebration: the shabaash sheet frames 0-35 over 2 s,
  the line at 2.47 s on the talk sheet, the arrow dim until it ends then pulsing, the bed paused; no page errors anywhere.
- The checkers: smoke.py and gate_check.py's gate helper now reads the reference beat (pg-up / pg-say, the clip at once, the
  headline at its cue, the page >= 3.9 s after the open); story_check / gate_check wait for .pg-say; title_check: see its note
  below once re-measured. `../_before_dun_chrome/` holds the dist's three files, build.py, README.md and every check script from
  before.

G4, P1 and P2 in the previous pages' typeface ([sent-font], 2026-10-27)
- Asked: "at pages 10 G4, 11 P1 and 12 P2 apply the exact same font style and the exact same font as of the previous pages; rest
  exactly the same". The three SENT_PICK pages carried the reference P4's text as ported — Baloo 2 ExtraBold (800) for the
  header's line (#promptText, 32px) and the pills' sentences (.so-pill, 28px) — while every page before them (T0-G3) sets
  'Story Noto Sans Devanagari' SemiBold (600) with the engine's --font-hi as the fallback. build.py [sent-font]: those two rules
  (style.css, scoped to .stage.sent-page so nothing else changes) now give that same face and weight; the sizes (32 / 28 px), the
  line heights (1.15 / 1.2), the pills' width, padding, colours, two-line breaking (fitLines re-runs on document.fonts.ready) and
  every timing are as they were. Probed on the built page (the scratchpad's fonts_probe.py: every visible text node's computed
  font): G1 "Story Noto Sans Devanagari" 600; G4 / P1 / P2 before: "Baloo 2" 800 on both texts; after: "Story Noto Sans
  Devanagari" 600 on both, the same px sizes and line boxes. g4_check.py: G4 all pass (22), P1 all pass (22), P2 all pass (22)
  — the pills' places, heights and two-line breaks as before; smoke 47/47. On the way, g4_check.py's P2 entry was stale: it still
  expected P2 to go straight to the end screen (true only between [rm-p3p6] and L1), so it timed out at the gate; it now
  expects the round gate, then L1. `../_before_sent_font/` holds the dist's three files, build.py and g4_check.py from before.

The round gate "अब आपकी बारी!" follows P2 (moved 2026-10-25)
- As asked: after P2 the transition screen — the peeking Swiftie, then the pink "अब आपकी बारी!" revealed as its VO
  (vo_pt_practice, "वाह! अब आपकी बारी।") starts at the animation's mouth-open point, 4.2 s in — then P3. It is the engine's own
  round-3 gate, unchanged in look, animation and VO; only WHEN it opens changed. The engine opens each round's gate at the phase
  boundary, which here was G4 -> P1 (guided -> practice), so the three P4-style pages G4, P1, P2 were split by it. Now
  G4 -> P1 and P1 -> P2 are plain page changes and the gate opens between P2 and P3, once (asked: move it, not add a second).
- How: the card carries `round3_gate_after: "P2"`; build.py [gate-p2] patches completeSlide so the round-3 gate is skipped at the
  phase boundary and opened on that page's end instead — and, like T4's gate, EVERY time that page ends (a re-run of P2 from
  the dev nav's list crosses it again; the engine's once-per-load rule is cleared for round 3 there). The tutorial -> guided
  gate after T4 is untouched. Nothing else in the file changes.
- Checked (while P3 followed P2) by gate_check.py: G4 -> P1 with no gate; P2 -> the gate -> P3 twice in one load, the peek
  then the title with its VO; a phase_transition per opening. `../_before_gate_p2/` holds the dist's three files and build.py
  from before (the gate at G4 -> P1).
- Dormant from the removal of pages 13-16 (next section) until 2026-10-26: P2 had become the last page, and the engine opens
  no round gate before the celebration (completeSlide's `next.type !== "CELEBRATION"` rule). Opened again before the end
  screen on request — see "The round gate after P2 opens before the end screen" below.

Pages 13-16 removed (asked 2026-10-25, built 2026-10-26)
- As asked: the dev nav's pages 13, 14, 15 and 16 — the ported P3 (EVIDENCE_QA "मीना ने पतंग उड़ाई ..."), P4 and P5 (BUILD_PUNCT
  "मेरे बस्ते में ...", "तुम्हें कौन-सा फल ...") and P6 (SORT_WORDS) — are dropped from the card (build.py [rm-p3p6]). The game is
  now 13 pages: T0, T0B, T1, T2, T3, T4, G1, G2, G3, G4, P1, P2, CEL — P2 reaches the end screen straight away. (Later that
  day L1, the letter page, was added after P2's gate: 14 pages, see "L1, the letter page" below.)
- Consequences handled: `qtype_sort_done` (fired only by P6) is dropped from signals_expected so the end screen's validator no
  longer reports a missing signal (`punct_build_done` still fires on G1-G3, `evidence_qa_first_try` on G4 / P1 / P2); the mastery
  score at the end now covers P1 and P2 (the only data.mastery pages left); the round gate after P2 went dormant (above; opened
  again before the end screen on 2026-10-26, next section). The
  removed pages' clips and pictures stay in assets/ and in the card's asset table, unused, and their modules stay in the
  engine unused — nothing else changes. smoke.py's builder / evidence-pick / sort steps are gone with the pages; it now runs
  from the start to the end screen and checks the validator there.
- Built 2026-10-26: the entry above was written on the 25th before build.py carried the patch — until the 26th the dist and
  build.py were byte-identical to `../_before_rm_p3p6/` (17 pages). Rebuilt and checked that day: app.js and style.css unchanged
  byte for byte, index.html different only in the card (slides, signals_expected, phase_distribution practice 7 -> 3); smoke.py
  33/33 from the start screen to the end screen, validator clean; gate_check.py's validator line now expects exactly the
  signals of the pages its jump-in run (from G4) skips to be missing — phase_transition (T4's gate), punct_build_done (G1-G3) —
  and qtype_sort_done neither expected nor missing (its earlier `passed === true` could only hold for a run from the start).
- `../_before_rm_p3p6/` holds the dist's three files and build.py from before (17 pages).

The round gate after P2 opens before the end screen (2026-10-26)
- As asked: after P2 (the dev nav's page 12) the transition screen — the peeking Swiftie, then the pink "अब आपकी बारी!" revealed
  as its VO (vo_pt_practice) starts at the animation's mouth-open point, 4.2 s in — then the CELEBRATION end screen. It is the
  engine's own round-3 gate, unchanged in look, animation, timing and VO, and it still opens EVERY time P2 ends ([gate-p2]).
- How: build.py [gate-cel] changes one condition in completeSlide. The engine never opens a round gate when the next page is
  the CELEBRATION; that rule is lifted for the round3_gate_after page (P2) alone, every other page keeps it. The gate mounts
  the end screen when it closes, and the end screen then runs exactly as before (its own animation, praise VO and button).
- Checked: app.js differs from `../_before_gate_cel/` in that one line only; index.html and style.css are byte-identical.
  smoke.py 34/34 from the start screen through T4's gate and P2's gate to the end screen, validator clean (phase_transition
  now also fires on P2's gate). gate_check.py: G4 -> P1 still with no gate; P2 -> the gate -> the end screen twice in one
  load, the peek then the title with its VO, the end screen up with the gate closed and the stage unblurred; screenshots
  gate_after_p2.png and end_after_p2.png.
- `../_before_gate_cel/` holds the dist's three files and build.py from before (P2 -> the end screen with no gate).
- Since L1 (next section) follows P2, the gate opens before L1 by the engine's ordinary rule; the [gate-cel] condition stays in
  place (harmless now) so the gate would still open if L1 were ever removed again.

L1, the letter page after P2's gate (2026-10-26)
- As asked: after P2's "अब आपकी बारी!" transition, one story page before the end screen, the Figma frames played as a scene with
  the user's five sound files: 538:2 (the girl writing) opens with the healing-magic shimmer (sfx_letter_magic); after 2 s it
  fades into 538:35 (the girl thinking); three thought bubbles pop from her head and the grandfather cloud grows in slowly
  (538:39) as the piano loop (bgm_letter_nostalgia) fades up, the engine's own background music ducked under it; in the same
  cloud the grandfather dissolves to white and the letter appears with the "idea" chime (sfx_letter_idea; 558:2's size, 189 px);
  it pulses and waits for the tap; the tap (sfx_letter_pop) zooms the envelope to 610:6 (71,-50 1138x758 over the room blurred
  7.5 px at 90 %, flattened to one picture) while the loop fades out; the seal pops, the flap swings open on the paper crackle
  (sfx_letter_paper), a lined sheet rises, a veil in the end screen's colour — then the end screen. No आगे, no header, no idle
  reminder; the envelope is the only tap. Timings (data.pace, ms): scene A 2000 | cross-fade 650 | bubbles from 2600 every 230 |
  cloud from 3300 over 1600 | hold 2600 | dissolve 1500 | letter in 650 (chime at 9000) | ready at 9750; after the tap: zoom 1200
  | flap + crackle at 1200 | sheet at 1700 | veil at 2700 | end screen at 3250.
- Pictures: the five frames are flat bitmaps (the cloud, grandfather and letter are baked into 538:39 / 558:2), so the user's two
  attached PNGs are the moving layers: 1.png = the grandfather cloud (fitted on the 538:39 render at 0.2508 x (862.09, 8.61), err
  5.8), 2.png = 610:6's "Glossy Heart-Sealed Envelope 1" byte for byte. The letter state keeps THAT cloud, whitened (same alpha,
  white RGB) — "in the same cloud" as asked — so it does not pixel-match 558:2's differently drawn cloud; the envelope is centred
  in it at 558:2's size. The envelope is cut along its drawn fold lines into body (the pocket), flap (seal footprint inpainted),
  inner (the inside, shaded) and heart; the flap turns about the top edge (rotate(-12.72deg) rotateX(a) rotate(12.72deg)), its
  back the plain cream of the mirrored front. Measured by the scratchpad's measure_*.py, made by make_letter_assets_*.py; all in
  letter_assets/ (img_letter_*.webp: scenes at 1400 px, cloud 820 px, envelope layers 1536x1024; the sounds as ogg, leading
  silence trimmed on the chime and the crackle, the pop -5 dB, the shimmer cut to 4 s).
- Engine: build.py [letter-fig] adds the LETTER_STORY module and CSS, L1 to the card (phase practice = round 3 continues, so no
  second gate before CEL), isTut for the whole-stage frame (as PUNCT_PICK), the idle-reminder exclusion, and the asset copy (7l).
  Every visual beat starts on its sound's "playing" event (150 ms fallback); window.oceanCleanup (clearHost runs it) stops every
  timer and sound and restores the background music when the page is left (the dev nav, the end screen).
- Checked: `python -I -X utf8 letter_check.py ../HI02H12_L01_S01_dist/index.html out [<dir with render_538-39/558-2/610-6.png>]`
  — the page mounted straight: every beat at its moment on the page's clock, each sound within 20 ms of its beat, the icon's
  box, the 610:6 box, the pulse, the opening, the end screen 3.3 s after the tap, every sound stopped on leaving, a clean re-run
  and a clean mid-way exit; against Figma's renders the grandfather stage (mean 11.3 / 255x3, cloud region 17.3) and the
  full-screen envelope (mean 8.5) are close. gate_check.py: P2 -> the gate -> L1 twice in one load, L1 -> the end screen with no
  gate. smoke.py 35/35 from the start screen to the end screen through L1's tap. `../_before_letter/` holds the dist's three
  files, build.py, smoke.py and gate_check.py from before (13 pages, P2 -> the gate -> the end screen).
- Later 2026-10-26, the two room pictures replaced (asked: "update these images ... don't degrade the quality and resolution"):
  the user's new versions of the girl writing and the girl thinking, 1672x941, stored LOSSLESS (img_letter_scene_a.webp /
  _b.webp, ~1.35 MB each, pixel-identical to the PNGs sent) in place of the frames' bitmaps at 1400 px. Nothing else changed
  (index.html, app.js, style.css byte-identical); the girl sits within 5 frame px of her old place, so the bubbles and the
  cloud stay where 538:39 put them. letter_check.py now judges the 538:39 comparison inside the cloud's own opaque pixels
  only (24.3 / 765 before and after the swap, so the pictures changed nothing about the cloud; the room art differs from the
  frame by the user's choice). `../_before_letter_scenes/` holds the two 1400 px pictures.
- Later 2026-10-26, the FULL opening ([letter-open]; asked: "the envelope should fully open instead of opening from the top only",
  and "corners of the envelope cut and displaced"). The envelope is now cut into FOUR flaps meeting at the fold lines' apex — top
  (the drawn flap), left, right and bottom (the pocket split along BL-apex / BR-apex, each side flap confined to its own half at
  the apex; the two new edges carry the envelope's own orange line) — over the inside (the whole silhouette, shaded). Each flap
  turns about its OWN edge (hinge = the edge's midpoint in the 1138x758 box, the edge's own angle: the drawing is not a true
  rectangle), away from the viewer, to 166-170 deg, so the envelope lies open like a cross; the sheet then rises out over the
  opened flaps (z-index while out). After the tap: pop + zoom to 610:6 (1.2 s, held) -> paper crackle + seal pops + top flap
  (0) -> side flaps (+0.45 s) as the view PULLS BACK to 0.56 about the frame's centre (so no flap reaches the frame's edge: the
  old "cut corners" were the single flap swinging above the frame) -> bottom flap (+0.75 s) -> sheet (+0.95 s) -> veil
  (+2.3 s) -> end screen (+2.85 s). The seal's footprint is now filled by a push-pull blur (the single normalised blur left a
  ring). Sounds: all five are fetched and decoded at mount, so each starts on its beat online too; the letter pops in in 0.45 s
  on the chime's first frame. The "aahaha" the user hears is sfx_letter_idea (the only voice-like clip on the page: a sustained
  ~210 Hz "aaa" then two "ha"s, 3.3 s) — it plays ONCE, at the letter's appearance; the game's own sfx_celebrate (a voiced
  cheer) still plays on every right answer and on the end screen, untouched. letter_check.py: the chime once; the four flaps'
  transforms; the frame's 4 px border unchanged between the zoomed and the open shots (0 px); the end screen ~4.1 s after the
  tap. gate_check 11/11, smoke 35/35. `../_before_letter_open/` holds the dist's three files, build.py, letter_check.py and the
  previous envelope layers (one flap + body).
- Later 2026-10-26, the opening REDONE ([letter-dive]; asked: "why did you disturb the design of the envelope? keep the design of the
  envelope exactly as before, and the opening effect should be at the whole screen as a transition screen, smoothly"). The four-flap
  cut is gone: it had ADDED two fold lines (BL-apex, BR-apex) and a shaded inside to the drawing, and its pull-back shrank the
  envelope. The envelope is again the drawing's own two-layer cut — body (the pocket), ONE flap, the inside, the heart — now stored
  LOSSLESS with the drawing's own pixels (scratchpad make_env_layers_exact.py: the seal's footprint filled by the push-pull method
  in BOTH the flap and the body, so the seal lives in the heart layer only); painting order inner < sheet < body < flap < heart, so
  closed it IS the drawing (the layers stacked vs 2.png: mean 0.36/765, 0 px over 30). After the tap: pop + zoom to 610:6 (1.2 s)
  -> paper crackle: the seal pops and the flap lifts TOWARD the viewer to 80 deg (1 s) — standing up, almost edge-on as a thin band
  under the top edge, so no part of it ever rises above that edge and nothing can be cut by the frame — and the sheet rises 35 px
  in the mouth (+0.35 s) -> the view DIVES into the envelope (+0.7 s, over 1.7 s): the box scaled 5.2x about the mouth's centre
  (layout.mouth = the incentre of the top-edge / fold-apex triangle, (568.8, 292.4) box px) onto the frame's centre, until only
  the sheet fills the screen, its ruled lines fading -> veil (+1.9 s) -> end screen (+2.45 s, ~3.7 s after the tap). The envelope
  never gets smaller than 610:6's box. letter_check.py: the layers; the closed envelope against the DRAWING itself (the dist's
  layers stacked over the blurred room, judged on the flat parts: mean 3.0, 0 px over 40; Figma's 610:6 render stays the frame
  target, mean 9.4 — its hard-edged heart resamples a little differently in the browser, a ring the earlier versions had too);
  the opening read from the page's OWN frame trace (rAF — Playwright's polls lag while the renderer is busy): the flap lifting at
  1.7 s, standing at 2.25 s with its tip 31 box px under the hinge and in no frame above it, the box >= 1138 in every frame after
  the zoom, the dive at 3.0 s (4.1x, 98 % sheet pixels in the shot), the end screen ~3.7 s after the tap; and a second opening
  with nothing else running: 151 frames, max gap 18 ms (60 fps). gate_check 11/11, smoke 35/35. `../_before_letter_dive/` holds
  the dist's three files, build.py, letter_check.py and the four-flap layers.
- Later 2026-10-27, the chime re-timed ([letter-idea]; asked: "after the grandfather cloud is shown, when the idea sound effect is
  played, at the ummm sound this image [the girl pensive] should be shown without any cloud, and when the aahaha sound comes the
  tappable envelope in the cloud should appear in this image [the girl bright] along with the same cloud appearing animation,
  synced smoothly with the sound effects; rest exactly the same"). The chime (sfx_letter_idea, 3.3 s) read off the clip (ffmpeg
  to PCM, RMS per 10 ms + a spectral peak): "ummm" from its first frame to 1.16 s (a hum at -28 dB, ~211 Hz rising to ~305 Hz),
  silence to 2.36 s, then "aahaha" from 2.37 s (-25 dB by 2.40 s, -17 dB at 2.46 s, the second "ha" at 2.64 s, out by 3.0 s). It
  now sounds the moment the grandfather cloud has stood its hold (7.5 s on the page's clock, where the dissolve used to begin) and
  the beats hang on its "playing" event: on the "ummm" (pace.hum_at = 0) the cloud shrinks back into the bubbles' corner (.out:
  opacity .45 s, transform .6 s) and the bubbles pop out, while the girl's pensive face fades over the room in .35 s (scene_c =
  the user's 1.png of 2026-10-27, 1672x941, stored LOSSLESS like the other two, the same room with her face closed; her bright
  face, 2.png, IS the page's scene_b byte for byte, so nothing else of the room changed); the bubbles pop again at aha_at - 3/2/1
  x rebub_gap (160 ms), and on the "aahaha" (pace.aha_at = 2370) the pensive face fades off (.35 s) and the SAME cloud grows in
  again — swapped to white while it was out (the images' 1.5 s cross-fade is gone; the swap is unseen) — with the cloud's own
  entrance (.in: opacity 1.2 s, scale .55 + the (-30,40) slide over 1.6 s from its 12% 92% corner) and the letter growing IN it:
  a wrapper (.ltr-env-grow) round the envelope's pulse layer runs that same entrance in the envelope box's px (--ltr-go /
  --ltr-gt from the module = that corner and that slide at 1/s, s = 189/1138), so the cloud and the letter in it are one growing
  thought; ready (tappable, pulsing) at aha_at + letter_in (1300) + 100 = 11.27 s on the page's clock (was 9.85 s). Gone: the
  dissolve (pace.dissolve; the grandfather fading to white inside the standing cloud) and the letter's own pop-in (ltrIn). The
  tap and everything after it are untouched; so are the frames before the chime. letter_check.py: at 7.35 s the grandfather
  still stands; the chime at 7.5 s, once; at 8.3 s no cloud (.out), no bubbles, the pensive girl, no letter (l1_hum.png); 2.25 s
  into the chime still no cloud and the bubbles re-popping; 0.45 s after the "aahaha" the bright girl, the white cloud and the
  letter both mid-growth (opacity 0.54, the grandfather off; l1_grow.png); by 4.1 s into it the cloud standing, the growth
  settled, the letter at 558:2's box, pulsing, tappable; the page's own frames from the chime to ready: no gap over 100 ms and
  the cloud's opacity never falling after the "aahaha"; the rest as before. Smoothness: on the page's own frames with nothing
  else running (the scratchpad's trace_chime.py: a rAF loop the page starts itself at 7 s, no Playwright polls, 7 s to ready) the
  first build had a 120-150 ms frame right on the "aahaha" and 50-70 ms on the "ummm" — a layer at opacity 0 is never
  rasterised, so the envelope's four lossless layers (6 MP) and the pensive picture were being decoded on the beat itself
  (img.decode() at mount did not help: the compositor had let those decodes go by then). So the growing wrapper (.ltr-env-grow,
  with its own layer from mount: will-change), the white cloud image and scene C now REST at opacity .005 (1/255: at 0 Skia
  skips the layer's contents outright) instead of 0 — painted, hence decoded, with the page's first frame / the grandfather's
  entrance, and invisible (under a level) — and the envelope's pulse layer carries no opacity of its own any more. After: max gap
  35 ms, mean 16.5 ms (60 fps) over 260 frames, on two runs. gate_check all pass, smoke 47/47, stamp_check all pass.
  `../_before_letter_idea/` holds the dist's three files, build.py and letter_check.py from before (the dissolve).

Stamp page L2 after the letter (added 2026-10-26, [stamp-fig]; asked: "after the letter covers the whole screen this screen should
appear ... the table and the title bar with its text and synced VO, then the letter sheet and the stamp holder, then both stamps
with a pop animation and this sound effect, then the sentence word by word with its VO, then the empty light yellow box blinking as
before for 3.5 s, then the correct stamp auto-drags to the box, stamps the symbol in its centre with this sound effect, goes back,
and the box disappears but not the symbol")
- The frame: FLN-by-MJ 565:28 "G3 guided story question" — https://www.figma.com/design/R6YdoMpD5l2tL0rcT8pXiE/FLN-by-MJ?node-id=565-28.
  Built in the frame's 1280x720 px on the whole stage (.sfig-full, like the demos and L1). Places (get_metadata, checked on the
  render): the wood table 0,-1 1280x721 (the frame's bitmap, cover-fitted); the title bar = the demos' .dmf-band (the same group:
  36,26 1244x120, the pill's text at 139.55 — this render's text starts at x 180 like theirs — the same Swiftie head, so
  assets/UI/demo1_head.webp is reused; its line "वाक्य में सही स्थान पर ठप्पा लगाइए।"); the sheet "image 238" at 355,64 571x594 (the
  frame shows the 594x571 picture turned 90 deg — the turn picked by matching the render; the paper itself at 392..887 x 154..559);
  the stamp tray 427,565 426x142 with its 0 4 4 .48 shadow (a drop-shadow filter: it follows the tray's shape); the stamps 532,541
  74x116 (।) and 677,540 72x115 (?) — their print points (the middle of the face's bottom edge) at (36,113) / (35,114) in their
  boxes; the sentence "नमस्ते दादाजी, आप कैसे हैं" in the frame's 1075-wide centred box at 63,336 (48 tall, 30px, black — its ink
  455..745 x 342..372 on the render; the page sets the box 2 px lower because Noto's ink sits 2 px above Figma's fallback's, and
  lands at 454..746 x 342..372); the slot 751,331 36x58 #FFF1B6, 8px corners, a 2px dashed rgba(86,86,86,.85) stroke inside
  (its runs read off the render: 6 9 6 9 6 across, 6 7 4 10 4 10 4 7 6 down — drawn as the demos' per-side SVG lines).
- The flow (STAMP_DEMO, build.py [stamp-fig]; moments in data.pace, ms): the table under the letter page's cream veil, which lifts
  (0.6 s); at 0.4 s the title's line (vo_stamp_intro) — the bar appears the moment it is heard (the demos' rule); 0.5 s after the
  line: the sheet settles onto the table (from 28 px up, 0.55 s), the tray slides up 150 ms later; +0.7 s: the two stamps pop
  (scale 0 -> 1 about the base, 0.45 s) 350 ms apart, each on the user's pop (sfx_stamp_pop); +0.7 s: the sentence read without
  a pause (vo_stamp_sent), each word arriving at its start on the clip's own clock; as the clip ends the empty slot appears and
  blinks 3.5 s (the demos' dmfBlink, three slow blinks); then the ? stamp lifts (a drop shadow, over the sheet) and glides 0.9 s to
  hover 34 px above the slot, presses in 0.14 s so its print point stands 20 px under the slot's centre (standing on the slot)
  while the user's stamp thud (sfx_stamp_press, 1.01 s into the move) sounds; 40 ms later the ? is printed — the sentence's own
  30px black letter, its INK on the slot's centre (centreInk, as the demos), landing from a little large and tilted — the stamp
  lifts (0.18 s) and glides home (0.8 s, set down at 2.25 s); at 2.3 s the slot's box goes (fill and dashes fade), the ? stays;
  at 3.3 s the end screen (phase practice = round 3 still, no gate). No आगे, no header, no idle reminder.
- Sounds: the two mp3s as ogg (libvorbis q5, mono): the pop trimmed to start at its burst (0.10 s cut), the thud trimmed to 0.5 s
  before its strike (the strike 44 ms in). The page fetches its three sound objects and its two clips at mount. VO: TWO SYNTHESISED
  clips (`python -I -X utf8 recap_vo.py stamp all|intro|sent`, the same voice) in stamp_assets/ with their word timings
  (vo_stamp_*.words.json) — placeholders until recorded; a human recording goes in as stamp_assets/vo_stamp_<line>.ogg, then
  `align_story_vo.py stamp_<line> --write` and a rebuild. Bitmaps by the scratchpad's make_stamp_assets.py (the sheet, tray and
  stamps lossless; the table q95) — stamp_assets/img_stamp_*.webp; stamp_figma_render_1280x720.png is Figma's render of the frame.
- Checked: `python -I -X utf8 stamp_check.py ../HI02H12_L01_S01_dist/index.html out [stamp_figma_render_1280x720.png]` — the page
  mounted straight: every beat read from the page's OWN frame trace (rAF) and a hook on every media play, judged against each
  other and against the clips' own clocks (not Playwright's polls): the bar within 60 ms of the line's first sounding frame, the
  sheet 0.5 s after its ended frame, the pops within 60 ms of their stamps, each word's reveal frame within -60..+40 ms of its
  start on the clip's clock, the slot at the clip's ended frame and its 3.5 s blink (opacity to .2), the press point (770, 381) =
  the wanted one, the thud at 1.005 s and the mark at 1.05 s of the move, home at 2.18 s, the box gone at 2.3 s, the ? ink
  centred on the slot (769, 359.5), the end screen at 3.32 s; against Figma's render (the slot moment, its blink paused for the
  shot): frame mean 4.4, the sheet with its sentence and slot 6.3, the sentence's ink box within 1 px; a clean re-run and a clean
  mid-way exit. letter_check.py: L1's tap now hands over to L2 (~4 s). gate_check 11/11 (P2 -> gate -> L1 -> L2 -> end screen,
  no further gate), smoke 37/37. `../_before_stamp/` holds the dist's three files, build.py, recap_vo.py and the three checks from
  before (14 pages, L1 -> the end screen).
- Later 2026-10-26, [stamp-drag] (asked: "the blinking of the empty box a little smoother, the auto drag a little slower; the stamp
  should NOT apply — only shown as a guidance 0.5 s after [the blink], repeated only after 7 s of inactivity; both stamps draggable;
  a stamp placed at a wrong place, or the wrong stamp on the box: this incorrect sound + a wiggle + reset; the correct stamp on the
  box: applied with the same sound as now, the box disappears with this correct sound, and confetti with this sound"): the page is
  the child's from the moment the slot appears (.stp.live — before that the stamps take no drags). The blink was made softer
  (stpBlink, to .45) and then PUT BACK to the demos' dmfBlink the same day — asked: "just like that of the pages before".
  The guidance (data.pace: hint_at 500 after the blink; glide 1500, hold 450, back 1100): the ? stamp lifts, glides over the slot,
  hovers hover_up above the press point and glides home — it never presses or prints; it does not run if the child has already
  taken hold of a stamp, and it comes again after idle_ms (7000) without a touch (a 200 ms tick; the count starts over at every
  drop and after each guidance). Drags: pointer events with capture on each .stp-stamp (touch-action none); a stamp is taken from
  where it IS (the computed matrix: mid-guidance, mid-return — the guidance stops where it is), follows the finger at the lifted
  size (1.08, the frame's px through the stage's scale), and is judged on its PRINT POINT (data.layout.tips) against the slot's
  centre (tol_x 50, tol_y 70); a move under tap_px (10) is a touch, set back down silently. Wrong (off the slot, or the । stamp on
  it): sfxWrongSoft() — the kit's sfx_wrong_new.ogg IS the user's "standard sfx_incorrect_feedback.wav" (the same recording:
  correlation 1.000, 0.72 s; likewise sfx_correct_new.ogg = "standard sfx_correct_feedback.ogg" and sfx_celebrate.ogg = "standard
  sfx confetti.wav", so nothing new is shipped) — the kit's wgNo wiggle on the stamp's picture (its box keeps the drop place),
  then it glides home (wiggle 450 + reset 500); state.attempts counts it. The class is `stp-wrong`, NEVER a bare `wrong`: the
  engine's style.css has `:is(.wrong,.wrong-flash,.ocean-wrong){background-color:#fff!important}` (its "motion-only, never red"
  feedback rule), which boxed the dropped stamp WHITE over the wood in the first build — the user saw it ("why is there a white
  colored box"). The pops sound at .48 (asked: 40 % less than the first build's .8). Right (the ? stamp's print point within tol of the slot's
  centre): it snaps over the slot (snap 220) and presses (press 140) on the thud (thud_at 280), the mark is printed at 400 (its ink
  on the slot's centre, as before), lifts at 560, glides home from 800 (back_home 800); the box goes at 1600 on sfxCorrect(); the
  engine's confettiCannon() at 2100 (it plays sfxConfetti itself; fixed, z 100001, so over the whole stage); the end screen at
  4400 (completeSlide's afterConfetti only waits for .conf-shot, not this confetti — so the page waits itself). Leaving mid-drag:
  oceanCleanup releases the pointer capture, clears the idle tick.
- Checked: stamp_check.py is now the child too (after the setup beats, read from the page's own trace as before): the slot's blink
  (dmfBlink, opacity to .2), the pops' volume .48, .live with the slot, the guidance 500 after the blink, 1500 to the hover point
  (within 4 px; 15+ px away two thirds in), home at 2900, no thud/mark/gone; the guidance again at 7.0–7.5 s; a grab mid-glide (no
  jump over 10 px across the grab frame, the box moves with the finger within 8 px); the far drop (the buzz within 60 ms, .stp-wrong,
  NO white box: the element's background transparent and the box's corner over the wood the wood's colour in the shot, home within
  1.4 s); the । stamp on the slot (the same); a 3 px tap (nothing); the ? dropped 30 px right / 20 px low (the snap to
  the press point within 4 px at ~360, the thud at 280, the mark at 400, home by 1.8 s, the box gone at 1600 on the chime, confetti
  at 2100 on its sound, the ? ink on the centre within 3 px, the end screen at 4400, four lifts of the ? in all); the Figma render
  comparison as before; a re-run; leaving mid-way WITH a stamp in hand. smoke.py and gate_check.py drop the ? stamp on the slot
  themselves (the inline drag: 12 mouse moves from the stamp's handle). 32/32, letter_check, gate 11/11, smoke 38/38.
  `../_before_stamp_drag/` holds the dist's three files, build.py and the four checks from before (the self-stamping page);
  `../_before_stamp_fixes/` the drag build before the blink/white-box/pop fixes.
- Later 2026-10-26, [stamp-rounds] (asked: "after the confetti the stamps in the holder will disappear with the opposite of the
  animation in which they appeared and the complete sentence will also disappear and the new stamps will appear with the exact
  same animation as before as shown in this figma reference and the new sentence ... with the same synced animation as before and
  the blank box, stamps will again follow the exact same flow"): a SECOND ROUND from frame 579:47
  (https://www.figma.com/design/R6YdoMpD5l2tL0rcT8pXiE/FLN-by-MJ?node-id=579-47 — the next "G3 guided story question" under
  565:28 on the page; four more such frames follow it: 592:89, 592:110, 593:130, 593:151 — not asked for). The card's L2 data now
  holds `rounds` (both frames: sentence + clip + word times, mark, pick, the two stamps' pictures, boxes and print points, the
  sentence's box, the slot's box and dash runs); the module runs them in turn (setRound builds the round's sentence p and slot,
  swaps the stamps' pictures; `.stp[data-round]` says which). Round 2's frame: the same table, title bar, sheet, tray; the stamps
  । (the same picture) and the comma — "stamp-apostrophe 1" (72x115 at 677,541; its print point measured (36,114) like the ?'s)
  — saved lossless as stamp_assets/img_stamp_comma.webp (172x272); the sentence "माँ ने मुझे मेरे जन्मदिन पर कई सारे खिलौने [7
  spaces] पेन और किताबें दिलाई हैं ।" in a 448-wide centred box at 416,287 98 tall, Baloo Bhai 2 SemiBold 30 black = TWO rows of 49
  (the frame's "\n" is in the shown text, sfigLine's <br>): row 1 ink 293..327 x 456..824 on the render, row 2 342..373 x 436..517
  and 560..840 (the gap for the slot: 43 px of ink gap = a space + a 37 px .stp-gap span before word #9 "पेन"); the box set at y 289
  (the +2 of round 1) with line-height 49 lands row 1 at 294..327 x 456..823 and row 2 at 343..373 x 436..517 / 560..840; NO
  right padding (box-sizing is border-box here: it shrank the content and pulled the rows 6 px left) and no trailing span (the
  danda's own side bearing already centres row 2 2 px left of row 1, as the render). The slot 525,355 29x30, the same fill, radius
  and 2px dashed stroke, its runs read off the render: 4 9 3 9 4 across, 4 9 4 9 4 down. The spoken line: "माँ ने मुझे मेरे
  जन्मदिन पर कई सारे खिलौने, पेन और किताबें दिलाई हैं।" (recap_vo.py stamp sent2, the same voice; the shown text's "।" takes हैं's
  time: 15 shown words, the clip 6.66 s) — a placeholder until recorded, like the others.
  The flow between rounds (data.pace): at done_at (4.4 s after the right drop, the confetti fallen) clearRound: the stamps shrink
  away — `img.unpop` = the pop keyframes played in reverse (animation-direction reverse, the same .45 s curve), 350 ms apart, no
  sound — the words go out in reverse order 40 ms apart (words_out; their arrival's own transition backwards), the slot fades with
  its printed mark (.out, .3 s); at next_at (1.3 s) the round's sentence and slot are removed, setRound(1) builds the new ones
  and sets the pictures, and stage 3 runs again: the pops (on their sound, .48), the sentence word by word on its clip, the slot's
  3.5 s blink, .live, the drags (print point within 50/70 of the slot's centre; the । on it = wrong), the comma printed (centreInk
  on ","), the box gone on the chime, confetti; after the LAST round the end screen at done_at. The round-2 pictures and clip are
  fetched at mount. [stamp-remind] (asked right after: "the auto drag animation should not come from the second sentence, not
  even in the case of inactivity; from the second sentence the title instruction VO should repeat after 7 seconds of inactivity"):
  each round carries `guide` — round 1 true (the guidance 0.5 s after the blink and after every 7 s idle, as before), round 2 false:
  no guidance at all; the idle tick says the title's line (vo_stamp_intro, play()) again 7 s after the slot appeared without a
  touch, and again after every further 7 s (never over another clip, never with a stamp in hand; the count starts over after it).
- Checked: stamp_check.py now plays both rounds (48 steps): round 1 as before, then the clearing (unpop at 4.4 s ± .12, 350 apart,
  no pop sound; the word count only falls, 5 -> 0 within .5 s; the slot's opacity < .05; round 2 set at 1.3 s with 15 words built,
  none shown, a fresh slot at 525,355 29x30, the comma picture on s1), round 2 (the pops on their sounds, the clip .7 s after the
  second, 15 reveals within -60..+40 on the clip's clock, the slot at the clip's end with dmfBlink to .2, .live), NO guidance (no
  stamp lifts before the child's drop) and the title's line again 7.0..7.6 s after the slot, once; the । on the slot (buzz, wiggle, home), the
  comma dropped 10/8 off (snap to the press point within 4 px, thud 280, mark 400, home by 1.8 s, gone 1600 on the chime, confetti
  2100 on its sound, the comma's ink on the slot's centre within 3 px), the end screen 4.4 s after, 4 + 1 lifts; both slot moments
  against their renders (565:28: frame 4.4, sheet 6.3; 579:47: frame < 12, sheet < 20 — the two-row text's edges — each row's ink
  rows within 3 px and its runs within 4 px of the render's, the slot fill at 525..553 x 355..384); a re-run (round 0 again) and a
  mid-way exit with a stamp in hand. `python -I -X utf8 stamp_check.py ../HI02H12_L01_S01_dist/index.html out
  stamp_figma_render_1280x720.png stamp2_figma_render_1280x720.png`. smoke.py / gate_check.py drop the right stamp once per round
  (stamp_drop(ri) from data.rounds). `../_before_stamp_rounds/` holds the dist's three files, build.py, recap_vo.py and the three
  checks from before (one round).
- Later 2026-10-26, a THIRD round, frame 592:89 (https://www.figma.com/design/R6YdoMpD5l2tL0rcT8pXiE/FLN-by-MJ?node-id=592-89;
  asked word for word as the second). Its frame: the same table, title bar, sheet and tray; THREE stamps — । 462,541 74x116 (the
  right one: pick 0), ? 607,540 72x115, the comma 750,540 72x115 — the three pictures already in stamp_assets/; the sentence "मुझे
  उपहार बहुत पसंद हैं" in a 1075-wide centred box at 78,336 (its ink 483..747 x 342..378 on the render; set at y 338 like the others),
  the slot 751,331 36x58 = round 1's box and dash runs (the same Figma group). The spoken line "मुझे उपहार बहुत पसंद हैं।" (recap_vo.py
  stamp sent3, 2.83 s, 5 words) — a placeholder until recorded. The module takes ANY number of stamps per round now: divs for the
  most any round has (3), the extra hidden (display:none) in rounds with fewer; the round's count drives the pops (one Audio per
  div), the clearing and the sentence's start ((n - 1) x pop_gap + sent_at after the first pop). guide false (the title's line
  after 7 s idle, as round 2). The page's rounds: ? (guided) -> , -> ।; after the third confetti the end screen. Two more frames
  exist on the page (593:130 — done next, below — and 593:151).
- Checked: stamp_check.py plays all three rounds (63 steps; the later rounds through one loop: the clearing — the previous round's
  n stamps unpop 350 apart, the words out, the slot fades, the round set at 1.3 s with its n pictures shown and the rest hidden —
  the n pops on their sounds, the clip .7 s after the LAST pop, every word on the clip's clock, the slot's box and blink, .live, no
  guidance + the title's line at 7.0..7.6 s, the wrong stamp on the slot, the right one dropped off-centre, the thud/mark/home/
  chime/confetti beats, the mark's ink on the slot's centre, each stamp lifted only in hand); the hand-over to the end screen is
  judged on the page's own clock (completeSlide wrapped: 4.4 s after the last drop) — Playwright's wait lags 200-300 ms behind it;
  each round's slot moment against its render (round 3: frame 3.9, sheet 3.9, the sentence's ink rows within 3 px and its run
  within 4 px of the render's, the slot fill at 751..786 x 331..388). `python -I -X utf8 stamp_check.py ../HI02H12_L01_S01_dist/
  index.html out stamp_figma_render_1280x720.png stamp2_figma_render_1280x720.png stamp3_figma_render_1280x720.png`. smoke.py /
  gate_check.py / the live check drop the right stamp once per round (a loop over data.rounds). letter_check.py now judges L1's
  hand-over to L2 on the page's clock too (its 3 s screenshot of the dive's scaled layers can take 0.6 s+ and made the old
  Playwright-timed step read 7.5 s); its "bubbles popped at 3.65 s" step is timer-driven on L1 and has been seen to miss once
  under load — a re-run passes. The committed state before all the rounds is `_before_stamp_rounds/`.
- Later 2026-10-26 again, a FOURTH round, frame 593:130 (https://www.figma.com/design/R6YdoMpD5l2tL0rcT8pXiE/FLN-by-MJ?node-id=593-130;
  asked word for word as the third — "after the third sentence ... the blank boxes, stamps will again follow the exact same flow").
  Its frame: the same table, title bar, sheet and tray; round 3's three stamps (। 462,541 — ? 607,540, the right one — the comma
  750,540); TWO questions on two rows in a 402-wide centred box at 415,310: "क्या आपको भी उपहार अच्छे लगते हैं [ ]" / "दादी जी कैसी
  हैं [ ]", each row ending in its own empty slot — "Rectangle 147848" 36x58 at 822,305 and "Rectangle 147849" 36x58 at 707,354
  (round 1's box and dash runs: the same group). The render's rows' ink 316..346 (x 416..815) and 365..395 (x 531..700); the text
  is set at y 311 (lh 49, two rows): its rows then lie exactly on the render's. The spoken line "क्या आपको भी उपहार अच्छे लगते हैं?
  दादी जी कैसी हैं?" (recap_vo.py stamp sent4, 5.95 s, 11 words; the synthesiser lifts and pauses at each "?") — a placeholder
  until recorded. A round may have SEVERAL slots now (data.slots; the earlier rounds' data.slot still read): the module builds one
  .stp-slot per slot, each with its mark and the right stamp's HOVER / PRESS places over it; all of a round's slots appear and
  blink together (the demos' dmfBlink, 3.5 s); a drop is judged against the slots still empty (the nearer one within tol_x /
  tol_y); the right stamp on one prints the mark there and that box goes on the chime — and, with a slot still empty, the stamps
  are the child's again from that moment (.live back, NO confetti yet, the idle count starts over: the title's line after 7 s);
  the confetti and the hand-over come after the last slot. The wrong stamp on a slot, or any stamp off the empty slots (a solved
  slot counts as off): the buzz, the wiggle, back. guide false (the title's line after 7 s idle, as rounds 2-3). The page's rounds:
  ? (guided) -> , -> । -> ? ? (two slots); after the fourth confetti the end screen. One frame remained on the page (593:151 —
  done next, below).
- Fixed on the way: the letter page's fadeTo (its music's fade-in) clamps its progress at 0 — rAF's timestamp can precede the
  performance.now() taken when the frame was requested, and that negative progress once set a negative volume (DOMException "The
  volume provided (-0.000274917) is outside the range [0, 1]", caught by gate_check's "no page errors" on the three-round build).
- Checked: stamp_check.py plays all four rounds (86 steps, ALL PASS; a round with two slots: both slots traced — classes, opacity,
  box, mark — both appear and blink together as the clip ends (3517 ms of blink, down to .2), no guidance, the title's line at
  7.0 s idle, the comma on the first slot buzzes and wiggles (the buzz within 2 ms), the ? dropped on the first slot (+15, -10 px
  off its centre) snaps and presses (its print point within 1 px of the press point), the thud at 282 ms, its mark at 417 ms,
  home by 1534 ms, its box gone at 1600 ms on the chime (3 ms) with .live back the same frame and NO confetti; the ? on the second
  slot (-12, +12 px) the same (thud 286, mark 400, box 1616 on the chime), the confetti at 2099 ms on its sound (8 ms), the
  hand-over at 4396 ms on the page's clock; each mark's ink within .5 px of its slot's centre; the ? stamp lifted exactly twice in
  that round, the comma once, the danda never; the page's own sounds 2 + 2 + 3 + 3 pops and 5 thuds, all stopped on leaving) and
  its slot moment against the 593:130 render (frame mean 4.35, sheet 5.77, each row's ink rows exact and its runs within 1 px,
  each slot's fill exact to the pixel — the fill test now matches the slot's own #FFF1B6 within 20 px of its place, since the
  sheet's paper by the first slot passed the looser colour test). `python -I -X utf8 stamp_check.py ../HI02H12_L01_S01_dist/
  index.html out stamp_figma_render_1280x720.png stamp2_figma_render_1280x720.png stamp3_figma_render_1280x720.png
  stamp4_figma_render_1280x720.png`. smoke.py / gate_check.py / the live check drop the right stamp on each of a round's slots in
  turn (the second once the first's box has gone and .stp.live is back; a round's marks counted). The committed state before this
  round is commit 13c5c87 (three rounds).
- Later 2026-10-26 again, a FIFTH round, frame 593:151 (https://www.figma.com/design/R6YdoMpD5l2tL0rcT8pXiE/FLN-by-MJ?node-id=593-151;
  asked word for word as the fourth — "after the fourth sentences ... the blank boxes, stamps will again follow the exact same
  flow"). Its frame: the same table, title bar and tray, round 3's three stamps; the letter's closing lines on FIVE rows in a
  339-wide centred box at 468,180 — "उनके आम [ ] केले और / अमरूद के पौधे बड़े हुए या नहीं [ ] / आप मुझे पत्र लिखकर बताना [ ] / मैं आपके
  पत्र का इंतज़ार / करूँगी [ ]" — with FOUR slots wanting DIFFERENT stamps: the comma's "Rectangle 147848" 29x30 at 633,198 (between
  आम and केले), the ?'s "Rectangle 147849" 30x45 at 804,228, the dandas' "Rectangle 147850" 30x45 at 798,280 and "Rectangle
  147851" 30x45 at 679,376; under them the letter's sign-off "आपकी प्यारी" / "पिंकी 🩷" (16 px, 81-wide centred boxes at 427,449 and
  427,481). The frame draws the sheet 6 px higher than every other round (925,58): the sheet stays where the page has it. The
  render's rows' ink 186..212, 235..271, 284..318, 333..364, 382..408; the text set at y 181 (lh 49, five rows) lies on them
  exactly; the comma's room is a 30 px gap span before केले (आम ends at 629, केले starts at 665/666, as the render); the sign-off at
  y 451 / 483 (its rows' ink on the render's; "पिंकी" sits 3 px left of the render's because the system's 🩷 glyph is wider than
  Figma's). The 30x45 slots' dash runs read off the render: dash_h [4, 10, 2, 10, 4], dash_v [4, 10, 3, 11, 3, 10, 4]; the 29x30
  one's [4, 9, 3, 9, 4] / [4, 10, 2, 10, 4]. The spoken line "उनके आम, केले और अमरूद के पौधे बड़े हुए या नहीं? आप मुझे पत्र लिखकर बताना।
  मैं आपके पत्र का इंतज़ार करूँगी।" (recap_vo.py stamp sent5, 12.6 s, 22 words; the synthesiser pauses at the comma, the ? and the
  dandas) — a placeholder until recorded; the sign-off is shown, not read. The module: a slot may carry its OWN mark and pick
  (sl.mark, sl.pick; the round's are the fall-back) — its mark span and its stamp's HOVER / PRESS places are its own, a drop is
  judged against the hit slot's own stamp (the danda on the comma's slot is wrong, right on the dandas'), the press uses that
  stamp; data.sign = small text lines (p.stp-sign, Noto in the frame's 26 px line box) shown the moment the sentence's last word
  arrives, gone first in the clearing (they came last), removed with the sentence. guide false. The page's rounds: ? (guided) -> ,
  -> । -> ? ? -> , ? । । (four slots); after the fifth confetti the end screen. The page's frames are all in now.
- Checked: stamp_check.py plays all five rounds (118 steps, ALL PASS; round 5: all four slots traced and blinking together as the
  clip ends, the sign-off's two lines built with the round and arriving with the 22nd word, no guidance, the title's line at 7 s
  idle, the danda dropped on the comma's slot buzzes and wiggles, then each slot's own stamp in turn — the comma (+8, +6 px off
  the centre), the ? (-10, +10), the danda (+12, -8), the danda (-8, -12) — each snapping, pressing on the thud at 0.28 s, printing
  its own mark at 0.4 s, home by 1.6 s, its box gone at 1.6 s on the chime with .live back the same frame and NO confetti until
  the fourth, then the confetti at 2.1 s and the hand-over at 4.4 s; each mark's ink within 1 px of its slot's centre; the stamps
  lifted exactly once per slot they are right for plus the wrong drop (the danda 3x, the ? 1x, the comma 1x); the sign-off gone
  first in the clearing; the page's own sounds 2 + 2 + 3 + 3 + 3 pops and 9 thuds, all stopped on leaving) and its slot moment
  against the 593:151 render (frame mean 7.24, sheet 14.52 — the frame's sheet sits 6 px higher —, each row's ink rows exact and
  its runs within 2 px, each slot's fill where the render's is: the fill test now erodes the #FFF1B6 mask by a pixel and compares
  mine with the render's found the same way, since the fill shows through the stroke's 2 px gaps in the render and Chrome's
  LCD-antialiased text fringes 3 px from a slot passed the colour test). smoke.py / gate_check.py / the live check drag each
  slot's own stamp. The committed state before rounds 4 and 5 is commit 13c5c87 (three rounds); `_before_stamp_rounds/` still
  holds the one-round files.

Every page's text in the reference T1's face: Baloo 2 ExtraBold ([baloo-font], 2026-10-30)
- Asked: "take the reference of Page 1 T1 of https://hi-02-h04-l01-s01-dun.vercel.app/ and apply the exact same font everywhere in
  this file, the title or wherever the font is used, and adjust the sizes so the whole layout looks perfectly fine; rest exactly the
  same". The reference's T1 (its dev nav's page 1, STORY_SCENE) sets its one text, the sentence "लड़का पेड़ के नीचे बैठा है।", in
  "Baloo 2" ExtraBold (800), 32px — probed live in Chrome (scratchpad font_probe.py: computed font + CDP
  CSS.getPlatformFontsForNode, which reports the face actually drawn). The live page is byte-identical to the local copy under
  "Suresh's File/HI02H04_L01_S01-…/HI02H04_L01_S01.html"; its embedded Baloo 2 700 / 800 woff2 are byte-identical to the ones this
  engine already carries as 'Baloo 2' (--font-hi).
- Before: the engine's own chrome (the gates' pink titles, आगे, the end screen's button) was already Baloo 2 800 (the gates' "Lilita
  One" is not on the page, so every glyph is Baloo 2's — probed); the lesson's pages were not: T0-G3 and L2 in 'Story Noto Sans
  Devanagari' SemiBold (600), and G4 / P1 / P2 likewise since [sent-font]. The title page has no live text (its title is the Figma
  art, an image) and L1 / CEL show none either; the dev nav (?dev=1) keeps its own system / monospace face.
- How: build.py [baloo-font].
  1. One face for the lesson pages, 'Story Baloo 2' = the engine's Baloo 2 800 file (story_assets/story_font_baloo2_800.woff2,
     decoded from the embedded data URI, so the very font the reference draws) with Noto Sans Devanagari's line metrics
     (ascent-override 89.6 %, descent-override 40.8 %, line-gap 0 — Noto's hhea 896 / 408 per 1000; Baloo's own 1078 / 524). The
     glyphs, weight and advances are Baloo's; the line boxes and baselines are where the Figma-matched Noto layout had them, so
     nothing moves up or down (ink centres within ~2 px of before on every page, line breaks identical). Every rule that named the
     Noto face names it (font-weight 800); the two Noto subsets left the dist (their source stays in story_assets/).
  2. No word spacing: the -2 / -3 / -4 px (CSS, and data.layout.sent.ws) made Noto's 0.26 em spaces into the frames' Baloo Bhai 2
     spaces; Baloo 2's own space is that 0.2 em.
  3. G4 / P1 / P2 (the reference P4's port): back on P4's own rules — #promptText and .so-pill in the engine's 'Baloo 2' 800 with P4's
     line heights (1.15 / 1.2): [sent-font] undone. g4_check's pixel comparison with P4 passes again on all three.
  4. Sizes: Baloo 2 ExtraBold's advances at the same px are within 2 % of Noto SemiBold's, so every size stays — except G3's sentence,
     the longest (बाग में गुलाब, गेंदा और चमेली के फूल हैं ।): at 50px its bolder ink ran to 16 px from the bar's end (31 before);
     at 48px (data.layout.sent.size, and the stamped comma's mark_size) it is as wide as the Noto one was (ink 350..1106 vs
     350..1105 frame px).
  5. The slots that sit after or between words were placed against Noto's ink, and Baloo's bolder words are 2-10 % wider, so the
     last words ran 1-5 px into them. Each slot now sits the same distance from its word's ink as before (measured on the built
     pages with the scratchpad's slot_measure.py / stamp_measure.py, ink from canvas metrics of the computed font):
     T2 / T3 / G1 / G2 layout.slot 521 / 497 / 548 / 496 -> 528.3 / 502.6 / 553.6 / 498 (the sentence + slot pair still centred on
     the bar); T4: the two four-space gaps opened to their old ink widths (sentence.nudge {"3": 3.4, "4": 2.1}, the danda's -4.5
     nudge dropped — Baloo's own space before "।" already gives the old gap), the sentence box x -34 -> -31.7 (its old centre),
     the slots 286 / 417 -> 280.7 / 420.1; G3: nudge {"3": 4.1} (no danda nudge), x -28 -> -26.2, slot 278 -> 279.3; L2: the
     comma gap spans 37 -> 38.4 (round 2) and 30 -> 31.4 (round 5), the slots 751 -> 755, 525 -> 522.4, 751 -> 753.7,
     822 -> 825.9, 707 -> 711.3, 633 -> 630.8, 804 -> 805.9, 798 -> 802.9, 679 -> 679.7. Every gap reads back within 0.1 px of
     its old value.
  app.js is byte-identical (the marks' ink centring, the pills' two-line fitting and the canvas measuring all read the computed
  font); style.css changes only in those rules, index.html only in those numbers.
- Checks: smoke 47/47, title 25/25, story 61/61, gate 14/14, letter 43/43, stamp 36/36 (CORRECTION, later the same day: that run had crashed after round 1 on the
  fractional slot x's — see [word-sync]; the full run is 110/110), g4_check G4 / P1 / P2 28/28 each (incl. the pixel comparison with the reference's P4 — passing again now that
  [sent-font] is undone). The Figma pages keep their timing / flow / box checks; what fails is, by design, the comparison of the
  TEXT INK with the Figma renders, which Figma drew in its Noto fallback (the frames' "Baloo Bhai 2" has no Devanagari): demo T2
  40/43, T3 40/42, T4 41/43, pick G1 / G2 53/55, G3 52/55, recap 44/46, relisten 34/36 (relisten's two render comparisons
  failed on the build before this too) — "each text's ink sits where the render's does" (Baloo's words are 2-10 % wider, its "?"
  12 % shorter, its "," taller) and "the whole frame pixel-matches the Figma render". One more on T2: the stamped "।" while it
  is highlighted and grown (scale 1.22) reads 1.33 px left of the slot's centre (limit 1; landed 0.83) — an intensity-weighted
  centroid (scratchpad mark_centroid.py) puts it at 1.10 grown / 0.47 landed vs 0.43 / 0.14 in Noto; the module's run-time
  centring is MORE exact for Baloo's danda (canvas vs raster within 0.45 px, Noto's 0.9-1.7), the grown offset is Chrome's raster
  of the scaled glyph; T3's ? and T4's two commas sit within 0.5 px landed and grown. demo_check / pick_check's [sent-50] pair
  check now allows Baloo's glyph box (45-66 px tall, centre y 274-283: its ु reaches deeper, its ि / ी loops higher); the pairs
  sit within 1 px of the bar's centre with 3.1-4.1 px slot gaps. The checks' CONFIG slot / sentence numbers and font assertions
  follow the new values. Run the timing-sensitive checks one at a time: three lanes in parallel made relisten, T3's bar timing
  and story's music request fail on load alone (each passes run alone).
  `../_before_baloo_font/` holds the dist's three files, build.py and the check scripts from before.

Page 1 T0's text box: the reference story's shadow ([textbox-shadow], 2026-10-30)
- Asked: "take the reference of Page 1 S01 of https://hind-dear-story.vercel.app/ and apply the exact same shadow effect used at the white
  dialogue box for the hindi text on the white dialogue box of Page 1 T0; rest exactly the same". The reference's S01 (STORY_MIC_READ)
  sentence box is .mr-caption under `.stage.tut.l02-story .mr-read .mr-caption{… box-shadow:0 5px 0 rgba(11,42,90,.10),0 10px 26px
  rgba(11,42,90,.12) !important}` (its style.css, read live): a crisp 5 px navy lip plus a soft navy glow — the same computed value on
  every 300 ms sample of the page's first 18 s; its stage is 1:1 at 1333x750.
- Here: .sfig-textbox (T0's white box, Figma node 436:412) had Figma's `0 4px 19.7px rgba(177,177,177,.25)`; it now has the reference's
  two shadows, each length divided by --fig-s because the box lives in .sfig-in (transform: scale(--fig-s)): on screen 5 / 10 / 26 px,
  as the reference's. Nothing else: no border, colour, size or place changed (the reference box's 4 px white rim is not a shadow and
  this box has none). style.css only: that one rule; index.html and app.js byte-identical.
- Checked (scratchpad shadow_cmp.py: each box shot with and without its shadow, the shadow's opacity recovered per pixel toward
  rgb(11,42,90)): below the box and beside it the profile matches the reference's within one 8-bit level everywhere but the lip's
  anti-aliased bottom row (0.099 vs 0.074 — the two boxes' bottoms fall at different sub-pixel places, 506.6 vs 571.3), where the old
  Figma shadow differed by up to 0.139. story_check.py 61/61 (its picture + text box diff vs the Figma render 2.0-2.35 %, under 5 %).
  `../_before_textbox_shadow/` holds the dist's three files, build.py, story_check.py and this README from before.

Every VO-synced text: whole at once, then the reference's word light ([word-sync], 2026-10-30)
- Asked: "take the reference of page 1 T1 of https://hi-02-h04-l01-s01-dun.vercel.app/ and apply the exact same effect of the
  appearance of the whole hindi sentence at once instead of word by word animation of the sentence appearance, and when the VO of
  the sentence is played the exact same word by word orange highlight as in this reference file, at all the places of this file
  wherever the sentence is synced with the VO; rest exactly the same".
- The reference (its local byte-identical copy, Suresh's File/HI02H04_L01_S01-…/HI02H04_L01_S01.html; <script id="STORY-INTRO-JS">
  and #STORY-INTRO-CSS / #P2-BIRD-POP-CSS): T1's sentence pill rises in whole — siSentIn, 0.45 s, cubic-bezier(.2,.8,.3,1), from
  opacity 0, 14 px lower, scale .96 — and SENT_IN_MS (450 ms) later the sentence's clip plays; its wordSync puts .p2-word.on
  (color #E86A00, p2WordPop .28 s: 1 -> 1.10 -> 1, origin 50% 60%) on word k while start[k] <= currentTime < start[k+1], the last
  word until the end of the last word in the recording, one word at a time, and clears it at that end or as soon as the line is
  cut. Traced live (scratchpad ref_t1_trace.py): rise 27 frames, opacity 0 / .672 / .903 / .977 / .998 and lift 14 / 4.59 /
  1.35 / .33 / .03 px at +0 / 100 / 200 / 300 / 400 ms; the clip 500 ms after the rise; one word lit at a time, none after 2.292 s.
- Before: every narrated text here ARRIVED word by word (.sfig-w fading up as the clip reached it): T0's four beats, T0B's two
  sentences, T1's nine texts (names, uses, examples), the first reading of the sentence on T2-T4 and G1-G3, L2's five round
  sentences; the demos' second reading and the picks' idle re-read already lit words orange ([word-hot]); G4 / P1 / P2 are the
  reference P4's own pills (shown whole, words lit as read) and stay as they were.
- How (build.py [word-sync]): story_js gets SENT_IN_MS = 450, sfigRise(L, extra) — every word of the line on at once (their own
  arrival transition off meanwhile, .sfig-whole) and the line's element rising in with siSentIn (keyed on the individual
  translate / scale properties so a text box's own centring transform is kept; T1's example text box lost its translateX(-50%)
  for the same left in calc() so the rise scales about it) — and sfigSync(L) — the reference's wordSync on the clip that has just
  started: words sharing a start ("है ।") light together, nothing after the line's last word's end, cut lines clear at once.
  sfigNarrate (T0 / T0B / T1) is now: a line not yet shown rises in and is read SENT_IN_MS later; a line already shown (a 🔊 replay)
  is read at once — replays keep every text on screen (T0B / T1 no longer hide them first). T2-T4 / G1-G3: the sentence rises in
  once the bar has landed (the old 650 ms), its clip 450 ms later with the light; the picks' idle re-read uses sfigSync. L2: each
  round's sentence rises in at the old moment (0.7 s after the last pop) with its sign-off (593:151), its clip 450 ms later with the
  light. Every line's card data carries word_end (the last word's end from its *.words.json). Unchanged: the demos' second reading
  (words + slots lit on the full clip, held through the slots' 1.5 s), T0B's sentence / comma lights, every box, picture, sound.
- Timing: each FIRST reading starts 0.45 s later than before (the reference's order: the sentence is seen, then heard); the
  pages' other beats follow from there.
- Checks: scratchpad sync_trace.py + sync_check.py traced all 22 synced texts (T0 4, T0B 2, T1 9, T2-T4, G1-G3, L2 rounds 1-5)
  frame by frame: every one appears whole in a single frame with the rise, its clip ~0.45 s (466-515 ms) after, the lit word the
  recording's on every frame (single-frame lags only), nothing lit after the last word's end, look #E86A00 + p2WordPop .28 s.
  The project checks' word-by-word assertions were rewritten to the new behaviour (story / relisten / recap / demo / pick / stamp:
  "the whole text appears at once", "it rises in and its clip starts ~0.45 s later", "each word lit as the clip reaches it, none
  after the last word's end", the beat / box / round timings + 0.45 s, replays keep the text): run one at a time — smoke 47/47, story 54/54, relisten 34/36,
  recap 44/46, demo T2 40/43, T3 40/42, T4 41/43, pick G1 / G2 54/56, G3 53/55, stamp 110/110 ("ALL PASS"), gate, letter, title,
  g4 G4 / P1 / P2 all pass; every remaining failure is one that failed before this change too (the text-ink and whole-frame
  comparisons with the Figma renders, drawn in Noto, since [baloo-font]; relisten's two render comparisons, older still; T2's
  grown danda at 1.33 px). New: word_sync_check.py (the trace + judge above as a project check; all 26 lines OK, exit 0; it
  allows the light to lag the clip's clock by up to two frames). stamp_check.py's pixel helpers now round their windows to whole
  pixels: since [baloo-font] the stamp slots sit at fractional x (753.7, 522.4, ...) and the script had crashed (exit 1) after round
  1 — so the "stamp 36/36" under [baloo-font] below covered round 1 only; the full run is the 110/110 here.
  `../_before_word_sync/` holds the dist's three files, build.py, the README and the check scripts from before.

Page 1 T0's four pictures: the user's redrawn art ([story-pics], 2026-10-31)
- Asked: "At Page 1 T0 replace the images with these images at their respective places but rest keep everything exactly the
  same" — four attached pictures, the same scenes redrawn (Pinki now in braids, a grey cat): 1 pointing at the cat, 2 hand to
  her ear, 3 the "?", 4 with her mother — beats 1-4 in that order.
- Here: the same four files, story_assets/img_story_pinki_{cat,listen,ask,maa}.webp, now hold the user's pictures at their
  native size (1672x941, 1738x905, 1738x905, 1672x940; WebP q90 method 6 as g4_picture.py, 134-159 KB like the old ones);
  build step 7b copies them as before.
- One CSS change per picture shape (build.py, the .sfig-img rules): the old bitmaps were 2:1 and the frames' image nodes
  overhung the 430x224 box (b1 -14,-3 458x229; b2 -16,-4 462x231; b3 -14,-2 458x229) — kept for the new pictures they zoomed
  beat 1 by 6 % and cut the cat off at the right edge on beats 1-3 (previewed). The new ones fill the box full width, centred:
  b1 0,-9 430x242 (16:9, as b4 already was), b2 / b3 0,0 430x224 (1738x905 is the box's own 1.92); b4 unchanged (its new
  picture has the old one's shape). Frame, border, text, VO, beat timing, the cat sound and beat 1's pop are untouched.
- Checks: story_check.py's beat boxes follow the new rules, and its four Figma renders got the new pictures pasted into the
  picture box (scratchpad patch_story_renders.py; the old renders kept as story_b*_figma_render_1280x720_v1_2026-10-28.png):
  story 54/54 (ALL PASS, exit 0; picture + text box diffs 2.3-2.5 %, the picture's only resampling edges), smoke 47/47.
  An unchanged rebuild first reproduced the dist byte for byte; after the change git shows only the four pictures (dist +
  story_assets), style.css's .sfig-img lines and build.py. `../_before_story_pics/` holds the dist's three files, the old
  pictures, build.py, the README, story_check.py and the old renders.

Page 1 T0's white box and type: the reference poem game's caption ([poem-box], 2026-10-31)
- Asked: "Take the reference of https://hi02h11l03s01poem-8cpz.vercel.app/ and apply the exact same white box for the text at page 1
  T0 and the exact same font style and font size, but don't keep any word highlighted in orange even after the VO sync is over."
- The reference: its Page 1 = T1 (STORY_SCENE, Meera's balloons), the poem in `.story-caption`. That deployment is NOT the GitHub
  Ek-aur-Anek repo's file (a different build); read live in Chrome at 1333x750 (scratchpad poem_probe.py), computed: white, 3 px white
  rim, 26 px corners, padding 8 px / 22 px (a later rule overrides the 10 / 30 written first), shadow 0 5px 0 rgba(11,42,90,.10) +
  0 10px 26px rgba(11,42,90,.12) (already T0's, [textbox-shadow]), hugging its lines (max 1000 px); type Baloo 2 declared 600 —
  only the 700 and 800 faces are embedded, so it renders in the 700 face (byte-identical to this engine's own 'Baloo 2' 700) —
  29 px on 37.12 px (1.28), word spacing 5.6 px (0.2em of the box's 28 px), navy #0B3D8C. Its starred pair words (गुब्बारा /
  गुब्बारे) turn orange when spoken and STAY orange — the part the user does not want; T0 has no such words, and its own word light
  ([word-sync]) is off as soon as a line ends (unchanged).
- Here (build.py [poem-box]; T0 only — .sfig-textbox / .sfig-text are T0's alone): the box is one line high (37.12 + 2 x (8 + 3) =
  59.12 px) and the sentence + 2 x (22 + 3) px wide, 26 px corners, centred on the old box's centre (532, 309.5 frame px) — the
  rim is white on white, so it is in the size; all stage px divided by --fig-s (.sfig-in is scaled). The sentences: Baloo 2 600,
  29 px / 37.12 px, 5.6 px word spacing, one line, all four centred on that same point (the frames' per-beat centres were within
  half a pixel of it; beat 1's y 310 put its glyphs on a half pixel and softer than the reference's). STORY_LISTEN sets the box's
  --sfig-tw from the beat's computed text width at mount, again on document.fonts.ready, and at each turn — there with a .3 s
  width transition delayed .3 s, so the box narrows / widens once the finished sentence has faded and before the next one rises.
  Kept: this page's text colour #002F76 (the reference's is #0B3D8C — not named in the ask; one value to switch), the rise, the
  word light, timings, picture, Swiftie, chip, आगे. Was: Figma node 436:412 (436x119 at 314,250, 20 px corners), 'Story Baloo 2'
  800 at 26 px (beat 1) / 28 px, line-height normal, in the frames' text boxes.
- Checked: scratchpad poem_box_verify.py (34 PASS: per beat box = text + 50 px, 59.12 tall, centred within 0.5 px, 26 px corners,
  the type at 29.00 / 37.12 / 5.60 on screen, no word lit or orange after each line, after the last, after a 🔊 replay; the box
  starts resizing only once the old sentence has faded and has its new width when the next one shows); the reference caption
  given the same sentences in this page's colour comes out within 0.15 px of T0's box, and moved onto T0's box to the sub-pixel
  (poem_box_phase.py) the interiors match: 0.40-1.12 % of pixels differ by > 32 levels (glyph anti-aliasing). story_check.py now
  asserts the caption box / type / no-orange per beat and pixel-diffs only the picture against the Figma renders (the text box is
  no longer the frames'): 70/70 ALL PASS; smoke 47/47; word_sync_check T0 all lines OK. `../_before_poem_box/` holds the dist's
  three files, build.py, the README and story_check.py from before.

Page 1 T0's white box: one size, more white above and below ([poem-box2], 2026-10-31)
- Asked: "make one size of the white text box at page 1 T0, don't make it adjust its size again and again; increase the vertical
  white space of the box and centre the text in it so the whole layout looks fine."
- Here (build.py [poem-box2]): the box is 566 x 94 stage px on every beat — the longest sentence's ink (beat 1, 502 x 30) with 32 px
  of white on every side (beats 2-4, 394-414 wide, get the same box) — still the reference caption's white, 26 px corners and shadow,
  and the type is untouched. It sits midway between the picture frame's bottom and आगे's top (gaps 41.6 / 41.0 px; was 41.8 / 75.8
  around the 59 px box). The text is placed by its INK: Devanagari's matras rise above the headline, so the ink centre is 4.69 px above
  the line box's centre; the line box sits 4.69 px below the box's centre and the ink lands on it (measured: 31 px of white above and
  below beats 2 and 4; beat 1's comma tail 1 px lower; beat 3's ू hangs 7 px into the lower white; across, within half a pixel).
  The texts moved down by exactly 22 stage px (21.125 frame px) so the glyphs keep their pixel phase. The re-fit code in STORY_LISTEN
  (fitBox, --sfig-tw, the width transition) is gone: app.js is back to the module as it was before [poem-box].
- Checked: story_check.py (75/75 ALL PASS) now asserts the one box per beat (566 x 94, gaps equal within 1 px), the ink-centred text
  and the SAME box rect in every frame sample from beat 1 to the end (604 samples, spread 0.000 px); smoke 47/47; scratchpad
  ink_margins.py read the white around each sentence off the shots. `../_before_poem_box2/` holds the [poem-box] dist, build.py
  (from git HEAD), README and story_check.py.

Page 1 T0's text a little bigger, still centred in the box ([t0-font], 2026-11-01)
- Asked: "at page 1 T0 increase the size of the font text by a little bit but keep the text in the center of this white box both
  horizontally and vertically. Rest keep everything exactly the same."
- Here (build.py [t0-font], the one .sfig-text rule): 31 px (was 29) on a 39.68 px line (1.28 x 31), word spacing 6 px (was 5.6);
  the 566 x 94 box, its place, colour, shadow and everything else untouched (the rebuilt dist differs from the backup in that one
  rule only). Across: the line box's centre is the box's (translate -50 %). Down: the ink centre is 5.01 stage px above the line box's
  centre at 31 px, so the text's top is 330.93 frame px (box centre 326.12 + 4.81). Chrome snaps these glyphs to whole frame px:
  every top from 330.5 to 331.25 renders the same pixels (scratchpad t0_font_sweep.py swept it), 330.93 is mid-step.
  Measured at 1333x750 (white around the ink, stage px): beats 2 and 4 30 / 30 above / below; beat 1 30 / 28 (the comma tails),
  beat 3 31 / 22 (the ू); the longest sentence (beat 1) 537 px of ink, 14 / 15 px either side (was 31 / 32 at 29 px).
- Checked: story_check.py (its type / centring asserts moved to 31 / 39.68 / 6 / 5.01) 75/75 ALL PASS; smoke 47/47.
  `../_before_t0_font/` holds the [poem-box2] dist, build.py, README and story_check.py.

Page 2 T0B laid out as Figma frame 704:2 ([t0b-fig], 2026-11-01)
- Asked: "make page 2 T0B exactly the layout of this Figma (FLN-by-MJ 704:2), but keep the bird's and the speaker button's
  position, placement and size exactly as on the page before; keep page 1 T0's font type, at the size the Figma shows; the
  functionality (both sentences, the VOs and their synced animations) stays as it is; rest exactly the same."
- The frame: the same card (96,106 1088x508, 64 px corners) and grid as 488:190 / 654:567, except its second grid tile (704:181)
  2 px further left; NO title; the white box 704:183 574x283 at 257,54 of the card (centred on 640), 4 px #DADADA stroke drawn
  OUTSIDE (measured on the 1:1 render: 349..930 x 156..446) and 20 px corners; the two sentences 704:184 / 704:185 centred on
  640,230 / 640,373 (frame px), Baloo 2 SemiBold 50 px, line-height normal. Its bird (35,415 245) is not used: Swiftie
  (76,472 190), the 🔊 chip (202,606 58) and आगे (581.5,550) stay where they were (stage px), as asked.
- Here (build.py [t0b-fig]; T0B's own rules — .sfig-sbox / .sfig-stext.sfig-lines are T0B's alone, the grid shift is scoped
  .sfig-in:has(.sfig-sbox) because .sfig-round is shared with T1): the box 241,38 582x291 in .sfig-in's px; the sentences
  centred on 532,112 / 532,255 there, one line each (nowrap), in T0's type (font-family var(--font-hi), declared 600 -> the
  embedded 700 face, #002F76) at 50 px, line-height normal; the second grid tile at 529.969. The title is gone by DATA: T0B's
  data.title_hi is removed, so the module (unchanged) leaves its title element empty; the intro line vo_story_r0 still sounds
  first and the box still comes in when it ends. The module, the clips, the word sync, the explanation's yellow lift and the
  moral's orange commas are untouched. The rebuilt dist differs from the backup in those CSS rules and that one data field only.
- Measured (1280x720): box 349.07,155.94 581.85x290.93; line boxes centred within 0.12 px of the nodes'; each sentence's ink
  within 0.5 / 1.0 px of the render's ink centre, 403 x 50 vs the render's 392 x 50 (T0's bolder face, 2.8 % wider).
- Checked: relisten_check.py rewritten for the frame (usage: relisten3_figma_render_1280x720.png, the 1:1 render of 704:2):
  39/39 ALL PASS — no title at any moment, the box / node centres within 1 px, T0's type at 50 px, ink vs the render, the box
  pixel-matching the render (0 px over 32 levels outside the sentences' ink) and the whole card 0 solid diffs (Swiftie / chip /
  आगे and the two ink bands masked), plus all the timing checks as before. smoke 47/47; story_check 75/75; word_sync_check
  T0B T0 all lines OK; recap_check (T1, which shares .sfig-round) 44 pass + the same 2 FAILs as the pre-change build (the
  [baloo-font] by-design ink / whole-card diffs) and its 1280 end shot pixel-identical before and after.
  `../_before_t0b_fig/` holds the [t0-font] dist, build.py, README, relisten_check.py and the old frame's render.

Page 3 T1 laid out as Figma frame 764:144, one mark ([recap-fig2], 2026-11-01)
- Asked: "at page 3 T1 use this exact layout (FLN-by-MJ 764:144): after the VO आइए समझते हैं ... the पूर्ण विराम sign in the square
  and the text पूर्ण विराम appear together; on the पूर्ण विराम VO the sign in the square is highlighted with the same orange animation,
  synced; then the बात पूरी होने पर VO in the background; then the white text box below with the whole sentence at once, then the VO
  उदाहरण ...; when the VO reaches the sentence the picture at the right appears with a pop and the word-by-word highlight of page 1
  T0 runs; at the end the । of the sentence keeps the highlight; then the next button at page 1 T0's place. The white box has page 1
  T0's shadow at the Figma's size; the standing bird and the speaker icon as on page 1 T0; rest exactly the same."
- The frame (card px = frame px - 96,106; here = card px - 12): the same card and grid as T0B's (the second grid tile at 764:323's x,
  as 704:2's); NO title; the sign's box 764:326 175x169.355 at 199,65, 4 px #DADADA stroke OUTSIDE, 10 px corners; the sign 764:329
  "। " Baloo 2 SemiBold 128 (its ink 16x84 centred on 286,144 of the card in the render); the name 764:334 "पूर्ण विराम" Baloo 2
  ExtraBold 64 #012F76 centred on x 580.5 (ink 253x80 centred on 580.5,148); the sentence's box 764:752 578x84 at 199,274, 20 px
  corners (its own shadow 0 4 19.7 rgba(177,177,177,.25) — replaced by T0's, as asked); the sentence 764:340 " पिंकी स्कूल गई ।"
  ExtraBold 40 (ink 249x51 centred on 488.5,319.5 — 3.5 px below its box's centre, as the frame has it); the picture 764:753
  176x264 at 835,91 with a 0 2 2 rgba(0,0,0,.25) drop shadow (its fill = raw image 1024x1536, the design context's one of the two
  near-identical source bitmaps; recap_assets/img_recap_girl.webp, q90, alpha exact); its Swiftie 245 at 35,415 NOT used (T0's
  76,472 190, chip 202,606 58, as asked). The use "बात पूरी होने पर" has no node: said, not shown.
- Here (build.py [recap-fig2]): T1's data is ONE mark — mark "।", image_id, name / when / example = the पूर्ण-विराम recordings
  (vo_recap_purn_name / _when / _eg, [vo-rec] word times) — no title_hi; the alp / prashn rows are gone from the page (their clips
  stay registered: T3 / T4 name their marks with them). The MARKS_RECAP module is rewritten for it: the lead line ([vo-rec],
  folded in from its old tail patch) then the intro line sound over the card alone; 0.7 s later the sign's box pops in (sfigBoxIn)
  as the name rises in whole (sfigRise); the name's clip 0.45 s later lights the SIGN — sfigNarrate got an optional 4th argument,
  the line to light on the clip (the sign as a one-word line: its first word's start to its last word's end, .sfig-w.hot = the
  words' #E86A00 + p2WordPop) — the name's own words stay plain; 0.3 s: the use's clip, nothing new; 0.3 s: the sentence's box
  pops in as the sentence rises, its clip 0.45 s later with the words lit one by one; a rAF cue tick on that clip (cueOn, as
  T0B's speak) pops the picture in (rcfPicIn: .7 -> 1 with overshoot, 0.5 s; [recap-sfx]: the reference horse's transition) at the sentence's first word and gives the "।"
  (a punctuation-only token) .keep = the orange that stays, at its own word; आगे arms as the clip ends. The 🔊 replay reads from
  the name again with everything staying (the kept "।" cleared first, lit again at its word). CSS: .sfig-recap's title rule and
  the आगे override (bottom:10px, under the card) are gone, so आगे is at T0's place (the engine's bottom:138px for these cards:
  581.5,550 170x62); the texts are centred by transform on their INK targets (the line boxes measured in Chrome at 1280x720:
  the sign's 0.5 / 6.5 px, the name's 1 / 5, the sentence's 3.5 / 3 past the nominal centres — the 700 face's danda sits high in
  its line box; Baloo's line box is not Figma's); the sign in var(--font-hi) 600 (the embedded 700 face, as T0's text; the render's
  600 stem is 16 px, ours 20), the name and sentence in 'Story Baloo 2' 800 (= the frame's ExtraBold, so their ink is the render's
  size within 1 px); the sentence's box has .sfig-textbox's shadow (stage px / --fig-s, computed identical to T0's).
- Measured (1280x720, page px): the three boxes within 0.14 px of the frame; ink centres vs the render — sign 0 / +0.5, name +0.5 / 0,
  sentence -0.5 / 0; the picture vs the render mean 2.6 levels; the whole card 0 solid differing px (less Swiftie / chip / आगे, the
  ink bands, the box's shadow band and the picture).
- Checked: recap_check.py rewritten for the page (usage: recap2_figma_render_1280x720.png, the 1:1 render of 764:144) — see the
  tallies below; smoke 47/47. `../_before_recap_fig2/` holds the [t0b-fig] dist, build.py, README, recap_check.py,
  word_sync_check.py and the old frame's render (recap_figma_render_1280x720.png stays in place for the record).
  Tallies on that build: recap_check 36/36 ALL PASS, relisten_check 39/39, word_sync_check (all 14 pages) every line OK,
  story_check 75/75, smoke 47/47.

Page 3 T1: the reference's appearance sounds and the horse's entrance ([recap-sfx], 2026-11-01)
- Asked: "take the reference of page 2 T2 of https://hi02h11l02s04-file5.vercel.app/ and apply the exact same sound effects to
  the appearance of signs and texts at page 3 T1, such that when the image of the girl comes the exact same animation and sound
  of the horse's appearance there come here; rest exactly the same."
- The reference (one 1.7 MB file; its T2 = MATRA_BUILD, घड़ा -> घोड़ा), read in its code and traced live (scratchpad
  ref_f5_probe.py: _tone / AudioBufferSourceNode.start / <audio> play hooked, the horse's computed style every frame): each panel
  that APPEARS (the left word + picture, the right word), the flying matra and the joining tail get sfxPopSoft = _tone([720],
  "sine", 0.10, 0.07) — the same _tone formula as this engine's; the horse (.mb-v2 .mb-pic) waits at opacity 0 / scale(.82) and
  comes in by TRANSITION — opacity .4s ease, transform .45s cubic-bezier(.34,1.4,.6,1), peaking at 1.0095 — with fbCorrect =
  sfx_fb_correct (Ogg Vorbis, 48 kHz stereo, 1.32 s) at gain .55. (Its sfxSparkle, 1180/1560 Hz, belongs to the matra HIGHLIGHT,
  not to an appearance: not taken.)
- Here (build.py [recap-sfx], T1 only): the module pops (_tone 720 / sine / 0.10 / 0.07) as the sign's box + sign + name appear
  and as the sentence's box + sentence appear; the picture's appearance plays data.pic_sfx = sfx_fb_correct.ogg (the reference's
  bytes, recap_assets/ -> assets/Audio/, md5 0b3d988a...) at .55 through playKitSfx (preloaded at mount); each only on a REAL
  appearance, so the 🔊 replay (everything already on screen) is silent, as the reference's showPic() is. .rcf-pic: the
  reference's waiting state and transition (was rcfPicIn, .7 -> 1 in .5 s). The rebuilt dist differs from the backup in those
  module lines, that CSS rule and data.pic_sfx only.
- Checked: recap_check.py +6 checks (sounds logged in the page on the samples' clock: two pops within 50 ms of their frames, the
  horse sound once at .55 within 50 ms of the picture's frame, no other effect, the replay silent; the picture's opacity / scale
  every frame vs the reference's own trace — max d .005 / .0012, peak 1.0095 — and its computed transition): 42/42 ALL PASS;
  smoke 47/47. `../_before_recap_sfx/` holds the [recap-fig2] dist, build.py, README and recap_check.py.

Page 4 T1B: the अल्प विराम page ([recap-alp], 2026-11-01)
- Asked: "https://www.figma.com/design/R6YdoMpD5l2tL0rcT8pXiE/FLN-by-MJ?node-id=764-755 — after page 3 T1 this page should exist
  with the exact same functionality and animations and design as of page 3 T1 but with the alp viram sign instead of poorn viram;
  rest exactly the same."
- Built (build.py [recap-alp]): a new slide T1B right after T1, the same MARKS_RECAP module with data.variant = "alp" (the row gets
  .rcf-v-alp, whose rules hold the frame's own placements: the sign's box 764:937 and the sentence's box 764:940 10 px right of
  T1's; the ",", the name and "आम, केला, संतरा और सेब" placed by their ink in the frame's render; the picture 524:350 219x146 at
  816,143 with no shadow, its bitmap = T4's img_demo3_fruits). The recorded vo_recap_alp_name / _when / _eg clips (the use is said,
  not shown). No lead / intro line (they open T1 only): the mark comes 0.7 s after the page appears. A mark that ends a word
  ("आम,", "केला,") is split into its own .rcf-mk span so only the mark keeps its orange. Sounds and the picture's entrance =
  T1's ([recap-sfx]). 16 pages; the two page-list asserts list T1B.
- Checked: recap_check.py takes the page (T1 | T1B; PAGES table, render recap_alp_figma_render_1280x720.png = 764:755 1:1), and
  now exits 1 on any FAIL. Its horse-trace check had read 0.012 off on one T1B run: a check bug (the compared curve started at the
  first frame with the class on, which by rAF order can already be one transition step in) — fixed to start at the last waiting
  frame; replayed on that run's saved trace: d opacity .005 / d scale .001. `../_before_recap_alp/` holds the [recap-sfx] dist,
  build.py, README, recap_check.py, smoke.py and word_sync_check.py.

Page 5 T1C: the प्रश्नवाचक चिह्न page ([recap-prashn], 2026-11-01)
- Asked: "https://www.figma.com/design/R6YdoMpD5l2tL0rcT8pXiE/FLN-by-MJ?node-id=764-945 — after page 4 T1B this page should
  exist with the exact same functionality and animations and design as of page 3 T1 but with the prashan vachak chinh sign
  instead of poorn viram; rest exactly the same."
- Frame 764:945: the sign's box 764:1127 175x169.355 at 199,65 (T1's place, 4 px stroke outside); the name 764:1128 "प्रश्नवाचक
  चिह्न" Baloo 2 ExtraBold 64; the sentence's box 764:1129 580x84 at 199,274 (2 px wider than T1's); the sentence 764:1132
  "तुम्हारा घर कहाँ है ?" ExtraBold 40 — its "?" in Noto Sans Devanagari ExtraBold; the sign 764:1135 "?" Noto Sans Devanagari
  SemiBold 128; the picture 766:1140 (a house) 216x144 at 822,168 with a 0 2 2 rgba(0,0,0,.25) shadow.
- Built (build.py [recap-prashn]): slide T1C after T1B, variant "prashn", the recorded vo_recap_prashn_* clips (the example clip
  says "उदाहरण- तुम्हारा घर कहाँ है?" and shows the frame's sentence; its "?" is its own word, kept orange from its cue). The
  picture = the node's own fill (download_assets returned six near-identical raws; the one whose bytes match get_design_context's
  fill URL), as recap_assets/img_recap_house.webp (1536x1024, WebP q90, alpha exact) -> assets/Images/. The frame's "?" face:
  Google Fonts' Noto Sans Devanagari subset for "?" alone (css2 ?text=%3F: variable wght 100-900, 1.5 KB, OFL; kept as
  recap_assets/recap_font_noto_q.woff2), inlined in style.css as 'Story Noto Q' with unicode-range U+3F and put first in the
  family stack of the sign and the sentence, so only the ?s take it (600 / 800 from the rules); its line metrics (896 / -408)
  are Story Baloo 2's overrides, so no line box moves. Placements (.rcf-v-prashn): the ?, the name and the sentence by their ink
  in the render, the line boxes nudged where Chrome's ink lands (all three now within 0.5 px of the render's ink). The rest is
  T1's: the sequence, the word-by-word light, the pops + the horse's entrance and sound, आगे at T0's place, Swiftie and 🔊 as T0.
  17 pages; tutorial phase 7 -> 8 pages. The rebuilt dist differs from the backup in the new slide, its image entry, the
  .rcf-v-prashn rules + the font face, and phase_distribution only (app.js byte-identical).
- Checked: recap_check.py T1C (render recap_prashn_figma_render_1280x720.png = 764:945 1:1; the sign's TOL 1 px since it is the
  frame's own face; the type check expects 'Story Noto Q' on the sign and sentence, and the face loaded): 43/43 ALL PASS — the
  ?, name and sentence inks 53x95 / 365x72 / 287x52 at d (0,0) / (0,0) / (0,-0.5) px. smoke.py walks T1 -> T1B -> T1C -> T2 and
  expects 17 pages; word_sync_check.py knows T1C.
  Tallies on the final build: recap_check T1 43/43, T1B 43/43, T1C 43/43 ALL PASS (pops 15 / 14 ms before their frames; the
  house's entrance on the reference trace, d .005 / .001); smoke 49/49; word_sync_check T1 / T1B / T1C every line OK. One
  earlier T1C run failed the horse trace (its transition began ~65 ms after the class during a 50 ms stalled frame); pic_probe
  (scratchpad) over 4 mounts: 17-34 ms after the class, as T1's girl (33 ms) — the picture's first decode; img.decode() at mount
  would make it 0 (not applied: the module is T1's). recap_check / relisten_check now warm the AudioContext before mounting
  (the engine makes it on the first sound; a page mounted on its own made it on the sign's pop, holding that frame 30-60 ms).
  `../_before_recap_prashn/` holds the [recap-alp] dist, build.py, README, recap_check.py, smoke.py and word_sync_check.py.

Pages 3 T1 and 4 T1B: the user's example sentences and pictures ([recap-eg], 2026-11-04)
- Asked: "At Page 3 T1 replace the text in the white text box with मुझे आम खाना पसंद है। instead of पिंकी स्कूल गई । and replace the
  existing image with this image [a girl in pink holding a mango] keeping the whole functionality and the flow as it is and generate
  the new VO and sync it with the exact same animations and sound effects accordingly. At Page 4 T1B replace the text with मुझे लाल,
  हरा और पीला रंग पसंद है । instead of आम , केला , संतरा और सेब and replace the image with this image [the same girl painting at an
  easel] ... Rest keep everything exactly the same."
- The texts are the user's, as typed: T1's "है।" with the danda joined (it is split off into its own .rcf-mk span and kept orange, as
  T1B's "आम," was), T1B's "है ।" with a space before the danda.
- VO: two new PLACEHOLDER takes, `recap_vo.py recap purn_eg --gain=2.5` / `alp_eg --gain=1.0` (edge-tts 7.3.1 in a venv,
  hi-IN-SwaraNeural -15%, the voice of the lesson's other placeholder lines), "उदाहरण- मुझे आम खाना पसंद है।" (3.22 s) and "उदाहरण-
  मुझे लाल, हरा और पीला रंग पसंद है ।" (4.85 s) — said with "उदाहरण-" first, as the recordings they replace were. New --gain option:
  each take brought to the loudness of the recording it replaces (ebur128 integrated: -18.0 / -19.1 LUFS; the synthesiser reads ~2 dB
  under). Word times = the synthesiser's own boundaries (whisper re-heard both: every word, within ~50 ms); T1B's lone "।" shares
  "है"'s start (recap_vo.py's rule for a punctuation-only word). The old recordings stay in voiceovers/ and in ../_before_recap_eg/;
  vo_rec.py SKIPs vo_recap_purn_eg.wav / vo_recap_alp_eg.wav now, so a re-run does not put the old sentences back; build.py sets the
  two clips' audio_text after the [vo-rec] texts. The rest of both pages' lines (lead, intro, names, uses) are the recordings, as before.
- Pictures: the user's PNGs kept as recap_assets/src_recap_mango.png / src_recap_paint.png, shipped as img_recap_mango.webp /
  img_recap_paint.webp (WebP q90, alpha exact). T1's is 1024x1536 like the old girl's bitmap, so it takes her box (176x264 at 835,91
  card px) and drop shadow as is. T1B's (1199x1312) takes the fruits' width (219) and centre (925.5,216 card px) at its own aspect:
  219x239.65, no shadow (the fruits had none). img_recap_girl.webp is out of the dist (no page shows it); img_demo3_fruits stays
  registered by T4's block, unshown.
- Placement: T1's new sentence lands centred by the unchanged rule (ink 352x50, centre 0.0 across / +4.1 down from its box's — the
  frame's own sentence sat 3.5 low: the frame's baseline is kept). T1B's is 549 px of ink in the 578 box at the frames' 40 px: centred
  across by .rcf-v-alp .rcf-eg left 485.5 -> 490 (14 px of white each side, -0.9 down); the type is the other pages' 40 px.
- Two module changes (MARKS_RECAP): (1) only the PAGE's own mark (data.mark) keeps its orange — T1B's sentence now ends in a "।",
  which lights and goes with "है" as the words do (T1's and T1C's sentences hold only their own mark: unchanged); (2) data.pic_decode
  (T1, T1B): the picture's bitmap is decoded at mount. Measured (scratchpad pic_lag.py, 4 mounts each): a large bitmap is otherwise
  decoded on its first paint and Chrome holds the entrance transition until then — T1B's painting girl came in 50 ms (3 frames) after
  the class and its sound (the old 450x300 fruits: 0 ms), T1's girl 34 ms (as before); with the decode both are 0 ms. T1C has no flag
  (its house still starts ~34 ms late, as it always did — that is what makes recap_check's horse-trace check flaky on T1C).
- The rebuilt dist differs from ../_before_recap_eg/dist/ in: T1 / T1B data (image_id, example, pic_decode), the image entries, the two
  clips' audio_text, the module lines above, the two .rcf-v-alp rules; assets: vo_recap_purn_eg.ogg / vo_recap_alp_eg.ogg replaced,
  img_recap_mango.webp / img_recap_paint.webp added, img_recap_girl.webp removed. The VO manifest xlsx is not updated.
- Checked: recap_check.py now knows the two pages' sentences / pictures ("new_eg": the sentence's ink centred on its white box, across
  within 1 px, down within 5, >= 10 px white each side; "pic_src": the picture against the user's bitmap drawn into its box over the
  page without it — mean 5.8 / 5.4 levels; the box interior masked from the card diff; KEEP_WI = the page's mark only). Tallies on the
  final build: recap_check T1 44/44, T1B 44/44, T1C 43/43 ALL PASS; word_sync_check T1 / T1B / T1C every line OK; smoke 53/53.
  `../_before_recap_eg/` holds the dist's three files, build.py, recap_vo.py, vo_rec.py, README, recap_check.py, smoke.py,
  word_sync_check.py and the two recorded example clips + their words.json.

Page 2 T0B: T1's text sounds ([relisten-sfx], 2026-11-01)
- Asked: "apply the exact same sound effects of the texts as of page 3 T1 on page 2 T0B of this file; rest exactly the same."
- T1's text sound ([recap-sfx]) is the reference's sfxPopSoft, _tone([720], "sine", 0.10, 0.07), played as a text appears and
  only on a real appearance (the 🔊 replay, everything already on screen, is silent). On T0B the texts that appear are the two
  sentences, each rising in whole just before its clip (sfigNarrate); the white box comes in alone 0.65 s before the first one
  and the title is empty since [t0b-fig], so neither is a text appearing. The comma / sentence highlights are not appearances.
- Built (build.py [relisten-sfx], STORY_RELISTEN only): a local popSoft (T1's exact call) fired in readLine as a sentence that
  is not yet shown is handed to sfigNarrate (which raises it in that same call) — so one pop per sentence, the replay none.
  The rebuilt dist differs from the backup in those app.js lines only (index.html and style.css byte-identical).
- Checked: relisten_check.py +3 checks (the sounds logged in the page as recap_check does, after warming the AudioContext the
  start tap would have made): two pops, each within 50 ms of its sentence's rise frame; no other effect; the replay silent.
  Tallies on that build: relisten_check 42/42 ALL PASS (pops 16 / 16 ms before their rise frames, the replay silent).
  `../_before_relisten_sfx/` holds the [recap-prashn] dist (app.js, index.html, style.css), build.py, README and relisten_check.py.

Page 6 T2: the hallway scene ([t2-scene], 2026-11-01)
- Asked: "https://www.figma.com/design/R6YdoMpD5l2tL0rcT8pXiE/FLN-by-MJ?node-id=706-188 — at page 6 T2 use this exact same layout,
  the standing bird and the speaker icon placed exactly as on page 3 T1. The flow: the VO आइए कुछ वाक्यों के उदाहरण से समझते हैं
  with the bird, the speaker icon and the picture inside the frame — no options, sentence or girl; then the sentence and the blank
  box appear at once with the text-appearance sound of the previous pages; then the sentence's VO with the same orange word
  highlight; then the girl appears, walking and coming down the stairs in the picture to where she stands, with
  freesound_community-school-104993.mp3 in the background during the animation; after it the blank box blinks with the same orange
  highlight animation for 2 seconds and during the blink the three tappable options appear with dragon-studio-pop-402323 (1).mp3;
  then the VO सरल वाक्य में बात पूरी होने पर हम पूर्णविराम का प्रयोग करते हैं, the पूर्णविराम option (।) highlighted in the same
  orange at that time, then the two wrong options disabled, then the correct option pulsing slightly in the same orange until the
  user taps it; on the tap the option goes green, the correct sound effect, the symbol appears in the blank box at the end of the
  sentence and the blank box disappears; then the page jumps to the next page by itself. Everything synced; rest exactly the same."
- Frame 706:188 "2 T0B": T0B / T1's card (96,106 1088x508, 12px #5A8FEE, 64px corners) filled by a hallway picture (image 251,
  node 710:601: a 1672x941 bitmap at 0,-113 1088x613 of the card, so the card's padding box shows rows 113..613 of it); the sentence
  704:200 "पिंकी स्कूल जा रही है" Baloo 2 ExtraBold 55px #012F76 centred in a 495-wide box at 545,187; the slot 704:201 53x90 at
  1013,187 (white, 8px corners, 2px dashed rgba(86,86,86,.85)); the girl 746:2534 ("Smiling Schoolgirl Walking with Backpack",
  1024x1536) 239x358 at 264,215 over a soft ellipse 746:2535 (160x36 at 307,520, #B4ABA2 .29 x .5); three tiles (groups 706:569 /
  573 / 577: #D9D9D9 base 117.819x116.498 at 564.09 / 791 / 1021.818, 397 with 0 4 4 rgba(0,0,0,.25) and 18px corners, a white
  face 115.743x110.983 at +1.04,+1.38 with 2.386px #D5D8DF inside) over grey ellipses 711:603-606 (118x26 at y 496, #8F8F8F .6),
  their marks "।" "," "?" in Noto Sans Devanagari SemiBold 64px #002F76 (483-wide boxes centred on 619.5,454.5 / 849.5,439.5 /
  1080.32,454.5); its own Swiftie 706:369 (35,415 245) is not used — T1's standing Swiftie and chip instead, as asked.
- Built (build.py [t2-scene]): T2 is a NEW module, PUNCT_SCENE (PUNCT_DEMO stays T3's / T4's, G1-G3's untouched), on T1's card
  (.sfig-round; .dsc-* CSS). Its data: intro_audio vo_demo1_intro (the recorded line is this very text), bg_id img_demo1_hall,
  image_id img_demo1_girl_walk, the sentence (vo_demo1_sent, word times), explain (vo_demo1_explain + cue_word = "पूर्णविराम"),
  options, walk_ms 3400 + walk_sfx sfx_demo1_school.mp3, blink_ms 2000 + tiles_sfx sfx_demo1_pop.mp3 (both the user's files, bytes
  as given, in demo1_assets/). The sequence: the intro over the picture alone (the Swiftie, the chip and the picture from the first
  frame); 0.5 s after it the slot pops in (sfigBoxIn) and the sentence rises in whole with T1's pop (popSoft, [recap-sfx]); the clip
  0.45 s later with the word light ([word-sync]); 0.3 s after it the girl's walk (CSS dscWalk on her box: opacity in at the doorway
  at the top of the steps — 158 px left, 159 up, scale .6 about her feet — along the landing, down the three steps and on to her
  place at 1, linear over 3.4 s; dscStep on her picture: two footfalls a cycle, five cycles, ending at rest) with the school sound
  at .5 from her first frame, faded over her last 0.7 s and paused as she arrives (its "ended" dispatched so the engine's sfx hold
  ends with it); 0.3 s later the slot blinks (dscBlink / dscBlinkRing: the words' orange on its ring + the demos' glow, three
  blinks over 2 s) and as it starts the tiles pop in 90 ms apart with the pop at .8; 0.3 s after the blink the explanation — its
  cue (the clip's own word time for पूर्णविराम, 3.28 s) lights the danda's tile (.lit: the mark the words' orange + p2WordPop, the
  face an orange ring + glow); 0.3 s after the clip the other two go dim and dead (.off, the demos' look); 0.3 s later the lit tile
  pulses (dscPulse 1.06 + dscGlow, 1.1 s, infinite) and is live (state.demoRunning off: the 🔊 chip reads the sentence again, words
  lit; the engine gives tutorial pages no idle reminder); the tap: .done (the press dmfTap, the face --correct / --correct-bg, the
  mark #0A7A2E), sfxCorrect (the kit's sfx_correct_new.ogg, as the picks' right tap), the mark in the slot (centreInk, the
  sentence's face at 55px), the slot's box gone 0.45 s later, completeSlide 1.2 s after that (T3; no gate). Taps before the tile is
  live and the chip while the page drives itself are ignored.
- Type: the frame sets the tiles' marks in Noto Sans Devanagari where the lesson's text is Baloo 2 ([baloo-font]): shipped as 'Story
  Noto Marks' — Google Fonts' SemiBold subset for "।", "," and "?" alone (css2 ?text=%3F%2C%E0%A5%A4&wght 600: static, 0.9 KB, OFL;
  demo1_assets/demo1_font_noto_marks.woff2), inlined with unicode-range U+2C,U+3F,U+964. The sentence and the landing mark stay
  Baloo 2 800 (Story Baloo 2); its line box, as T1's, placed where Chrome's ink lands on the render's (5 px below the box's
  centre: the Noto-metric override). After the nudges all four inks are on the render's to the pixel (the comma 0.5).
- Voice: "सरल वाक्य में बात पूरी होने पर हम पूर्णविराम का प्रयोग करते हैं ।" has no recording: a PLACEHOLDER take by recap_vo.py
  (demo1 explain, edge-tts hi-IN-SwaraNeural -15%, its word boundaries as the cue) — replace via vo_rec.py when recorded. The old
  T2 clips vo_demo1_purn / full / conclude are no longer played (purn / full still copied and registered as before — the [vo-rec]
  step expects the recording vo_demo1_full in the dist; conclude is the vo-rec block's); the old cut-out img_demo1_girl.webp is
  removed from the dist (its source stays in demo1_assets/). T2's data hooks in the vo-rec block (mark_audio, conclude_audio) are
  gone. Nothing else in the dist changed: app.js gained the module (no line removed), style.css the .dsc-* rules + the face, the
  card T2 + the two images + the clip.
- Checked: scene_check.py (new; usage: scene_check.py <index.html> demo1b_figma_render_1280x720.png <outdir> — the frame's 1:1
  render): the timeline sampled every frame with in-page taps (the chip in the intro, the tile before it is live, the chip when
  live, then the tile), the sounds logged in the page, the walk's translate / scale / opacity per frame, the blink's ring colour,
  the boxes vs the frame's nodes, the inks vs the render, the type, pixel diffs. smoke.py now taps T2's pulsing tile; recap_check
  T1C's landing test and demo_check (T2 refused, T3 default) updated; word_sync_check T2 12 s.
  Tallies on the final build: scene_check 33/33 ALL PASS (the intro 3.9 s over the picture alone; slot + sentence 499 ms after it in
  one frame, the pop in that frame; the clip 500 ms after the rise, 152 samples 0 off; the walk 317 ms after the clip, 3400 ms,
  monotonic from (-158,-159) x .6 to (-2.4,-2.7) x .994 at its last sample; the school sound 16 ms before her first frame at .5,
  .108 at her last, paused after; the blink 317 ms after her, 2016 ms, three orange peaks; the tiles 0 / 183 ms into it, the pop
  10 ms before the first; the explanation 333 ms after the blink, the tile lit 20 ms before its cue; dim 316 ms after the clip,
  the pulse 300 ms later; the chip's re-read and the tap as described; every box within 0.3 px of the frame, all four inks on the
  render's, the girl's region mean diff 2.55 levels, 0 solid diffs over the card); smoke 50/50; word_sync_check T2 OK (shown at
  4985 ms, clip 527 ms after the rise); recap_check T1C 43/43. demo_check T3: 40 PASS + the same 2 FAILs as on the pre-change
  build (../_before_t2_scene/dist over the current assets): its bar line's ink 11 px wider / 4.5 px off its render and its danda
  tile's mark 4x3 px larger — the lesson's Baloo face vs the renders' Noto ([baloo-font] / [band-title], by design, predating this
  change; not touched). scene_check.py fixes along the way: its sampler must run until T3 (its first frame can come before T2 has
  mounted), the blink's peaks are read as runs of near-orange frames (the exact keyframe colour is rarely sampled), and the pulse's
  styles are read while the tile pulses (the page has moved on by the end).
  `../_before_t2_scene/` holds the [relisten-sfx] dist, build.py, README, recap_vo.py, recap_check.py, smoke.py, word_sync_check.py
  and demo_check.py.

Page 6 T2: the girl in place, the blink, the highlights, the green border ([t2-scene2], 2026-11-01)
- Asked: "remove the girl's animation — she appears with the frame image at the beginning, no animation, at her exact Figma position;
  when the sentence's VO is over the sound effect comes in the background for 2 seconds and the girl shows a very little pop synced
  with it; the blank box should blink for two seconds; the correct option's highlight and the disabled options should not show this
  much low opacity; when the correct option is selected only its boundary gets green, not the whole option; rest exactly the same."
- Built (build.py [t2-scene2], PUNCT_SCENE): the girl's box is there from the first frame (no opacity 0, no dscWalk / dscStep — the
  3.4 s walk in from the doorway is gone); stage 3 is now the school sound (data.pic_sfx) for data.pic_sfx_ms = 2000 at .5, faded
  over its last 0.4 s and paused (its "ended" dispatched, as before), with dscPop on the girl as it starts (0.5 s, scale 1 -> 1.045
  -> 1 about her feet); the blink stays 2 s (three blinks) but each blink now HOLDS the orange ring + glow for half its cycle (the
  old one passed through the orange at the midpoint only — hard to see) and the glow is a solid rgba(232,106,0,.45) 5px (was .22);
  the lit / pulsing tile's face has a 3px orange border (was 2.386) with that glow (the pulse breathes it to 10px .55); the dim
  tiles sit at opacity .6, saturate .7 (was the demos' .35 / .6); the tapped tile: only its BORDER green (--correct #00B132, 3px),
  the face white, no glow, the mark back to its blue (was the face --correct-bg with a green glow and a green mark). Data:
  pic_sfx / pic_sfx_ms replace walk_sfx / walk_ms; nothing else changed in the dist (app.js: the module's stage 3 + comments;
  style.css: the girl's, the blink's, the tiles' state rules; the card: T2's two data keys).
- Checked: scene_check.py updated for the flow (the girl still — computed transform none — before and after a pop peaking at
  1.03-1.05 within 0.6 s of the sound's first frame; the sound full to its last 0.4 s, faded, paused; the blink's three holds; the
  pulse's 3px orange border and the dim tiles at .6; the tapped face: border rgb(0,177,50) 3px, white, no shadow, the mark
  rgb(0,47,118)): 33/33 ALL PASS — the pop 300 ms after the clip with the sound 6 ms before its frame, peak 1.045; the sound .5 at
  1 s, .158 at 1.9 s, paused after; the blink 334 ms after the sound, 2016 ms, 3 holds. smoke.py 50/50 on the revised build.
  `../_before_t2_scene2/` holds the [t2-scene] dist, build.py, README and scene_check.py.

Page 6 T2: the blink two seconds longer, the tiles one by one with a pop each, a stronger pulse glow ([t2-scene3], 2026-11-01)
- Asked: "increase the duration of the empty box blinking by two more seconds; the options should appear with a pop animation one by
  one, the pop sound effect synced with each pop; when the correct option pulsates, increase the opacity of its orange boundary
  highlight a little bit more; rest exactly the same."
- Built (build.py [t2-scene3], PUNCT_SCENE): data.blink_ms 2000 -> 4000 — the blink's cycle stays the [t2-scene2] one (the orange held
  on the ring + glow for half of each ~667 ms cycle), the module now sets the COUNT too (--blink-n = round(blink_ms / 667) = 6; the
  CSS's `3` became var(--blink-n,3)); the tiles come in ONE BY ONE, data.tiles_gap_ms = 350 apart (was all three 90 ms apart), each
  popping (dscTileIn: scale .4 -> 1.08 at 60% -> 1 over .45 s, ease-out, NO fill — the [t2-scene] gotcha: the dim .off state after
  must not be fought by the animation's end; the opacity still by a .22 s transition) with the user's pop (sfx_demo1_pop.mp3 at .8)
  in its first frame — one Audio per tile (_kitSfx scenePop0/1/2: playKitSfx restarts a shared element, which would have cut each
  pop's tail as the next tile came); the pulse's glow (dscGlow) .6 -> .7 (was .45 -> .55; the .lit glow before the pulse stays .45,
  the 3px orange border is already solid). Nothing else changed in the dist (app.js: the module's kit line, stage 4 and comments;
  style.css: the blink count, the tiles' rules + dscTileIn, dscGlow; the card: T2's blink_ms and the new tiles_gap_ms).
- Checked: scene_check.py updated (the blink's holds = round(blink_ms / 667); the three tiles' gaps 350 +-60 with a pop within 50 ms of
  EACH tile's first frame, three pops at .8; each tile's computed scale <= .6 in its first frame, 1.04-1.09 within 0.6 s, none from
  0.7 s; the pulsing face's sampled glow alpha min .58-.62 / max .68-.72): 35/35 ALL PASS — the blink 317 ms after the sound, 4016 ms,
  6 holds; the tiles at 0 / 383 / 717 ms with pops at -4 / 367 / 712 ms; each tile .4 -> 1.08 -> settled; the glow .6 -> .7. smoke.py 50/50 passed on the new build.
  `../_before_t2_scene3/` holds the [t2-scene2] dist, build.py, README and scene_check.py.

Page 6 T2: the blank box blinks slowly, as a whole, for 6 s, with the pulse's glow ([t2-scene4], 2026-11-01)
- Asked: "the empty box at the end of the sentence should blink slowly and the whole empty box should blink at once; increase the
  duration of the blank box blink by two more seconds; match the opacity of the orange boundary at the time of the blink with that
  of the pulsating option; rest exactly the same."
- Built (build.py [t2-scene4], PUNCT_SCENE): data.blink_ms 4000 -> 6000 and a new data.blink_cycle_ms = 1200 — the module now sets
  --blink-ms = the cycle and --blink-n = round(blink_ms / blink_cycle_ms) = 5 (the cycle had been a constant ~667 ms: six quick
  holds in 4 s); the keyframes animate the WHOLE box on one timeline — its fill from white to the orange's .2 tint #FAE1CC (an
  OPAQUE colour: an rgba fill would have shown the hallway through the box), its dashed ring to the words' orange and its glow to
  the pulsing tile's rgba(232,106,0,.6) 5px (dscGlow's rest look; the blink's glow was .45) — ON for 12%-50% of the cycle (~0.46 s)
  and PLAIN for 62%-100% (~0.46 s) with 0.14 s ramps, so each blink is a true on / off and the last ends plain; the ring stays the
  frame's 2px dashes. Nothing else changed in the dist (app.js: stage 4's cycle line + comments; style.css: the blink's two rules
  and two keyframes; the card: T2's blink_ms and the new blink_cycle_ms).
- Checked: scene_check.py updated (the holds = round(blink_ms / blink_cycle_ms), their starts blink_cycle_ms +-60 apart; a new
  whole-box check: in every frame the ring is fully orange the fill is rgb(250,225,204) and the glow rgba(232,106,0,.6) 5px, in
  every frame it is grey the fill is white and the glow nil — Chrome writes a nil shadow as none, a transparent 0-spread shadow or
  one with a 3e-5px float residue, all accepted; the 1280 frame waits 600 ms after cutting the blink for the fill's .4 s transition;
  the intro check tolerates the picture's `complete` flipping within the first 50 ms — seen once, a decode race): 36/36 ALL PASS —
  the blink 317 ms after the sound, 6016 ms, 5 holds 1200 / 1200 / 1200 / 1200 ms apart, 136 held-on and 141 held-off frames all in
  the two states. smoke.py 50/50 passed on that build.
  `../_before_t2_scene4/` holds the [t2-scene3] dist, build.py, README and scene_check.py.

Page 6 T2: the blank box fades out and in slowly, as a whole, for 7 s ([t2-scene5], 2026-11-01)
- Asked: "the empty block at the end of the sentence should blink slowly and the whole empty box should show an appear-and-disappear
  animation, slower than this (too fast), and for one more second; rest exactly the same."
- Built (build.py [t2-scene5], PUNCT_SCENE): data.blink_ms 6000 -> 7000, data.blink_cycle_ms 1200 -> 1750 (four cycles); the blink
  is now the box's OPACITY — 1 -> 0 -> 1 per cycle (keyframes 0/12% 1, 44/56% 0, 88/100% 1: 0.56 s fades, 0.21 s unseen, 0.42 s
  seen; ease-in-out), the last cycle ending seen — while the box wears its orange look STATICALLY through the blink (the .blink rule
  sets the fill #FAE1CC, the glow rgba(232,106,0,.6) 5px and the ring #E86A00; the slot's own .4 / .25 s transitions ease the look in
  at the start and back to plain at the end). [t2-scene4] had switched the look on / off on the keyframes.
  A hidden glitch fixed on the way: since [t2-scene] the .blink rule's `animation` had REPLACED the slot's pop-in (sfigBoxIn, on
  .dsc-slot.in with fill both), so when the blink class came off the pop-in was a new animation and RAN AGAIN — the box dropped to
  opacity 0 / scale .9 and popped back over 0.5 s at the end of every blink (blink_end_probe.py showed it on the [t2-scene4] build).
  The blink's animation list now keeps sfigBoxIn first (unchanged name and position: not cancelled, not re-run) with dscBlink after
  it (the later animation wins the opacity while it runs). Nothing else changed in the dist (app.js: comments only; style.css: the
  blink's rules — the ring's keyframes gone, its stroke set by .blink; the card: T2's blink_ms and blink_cycle_ms).
- Checked: scene_check.py updated — the blink check reads the slot's opacity: round(blink_ms / blink_cycle_ms) troughs (< .05) spaced
  blink_cycle_ms +-60, no frame-to-frame jump over .12 (slow), fully seen between the troughs and at the end, plain 0.45 s after
  (white, no glow, grey ring); the whole-box check: from 0.45 s in to the end every frame has the orange ring, the #FAE1CC fill and
  the .6 glow (the opacity alone moving); a new check that the pop-in does not run again (opacity 1 and the identity transform —
  Chrome writes sfigBoxIn's held `transform:none` as matrix(1,0,0,1,0,0) — through the 0.7 s after). 37/37 ALL PASS: the blink
  320 ms after the sound, 7013 ms, 4 troughs 1749 / 1750 / 1750 ms apart, the largest opacity step .052, seen (1) at the end; 393
  look frames all orange / tint / .6 glow; the tail flat. smoke.py 50/50 passed on the new build.
  `../_before_t2_scene5/` holds the [t2-scene4] dist, build.py, README and scene_check.py.

Page 7 T3: the classroom scene from Figma 724:2016 on T2's module ([t3-scene], 2026-11-01)
- Asked: "at page 7 T3 make this exact same layout as the Figma frame (724:2016) and follow the exact same flow as page 6 T2: the
  frame and the image with the standing girl appear first, then the dialogue box pops along with the sentence inside it, synced with
  creatorshome-sharp-pop-328170.mp3; then the exact same flow as T2 — the VO changes to यह एक सवाल है, सवाल के अंत में प्रश्नवाचक
  चिह्न लगाया जाता है । and the correct answer is the question mark; rest exactly the same."
- The frame (724:2016 "7 T3"): T2's card (96,106 1088x508, 12px #5A8FEE, 64px corners) with a classroom picture ("image 261",
  1816x866, drawn 0,-4 1088x519 of the card), a speech bubble (a vector group: a white 615.6x122.5 body with a #D5D8DF 2.39 stroke
  and a tail pointing left, drop shadows) at 402.995,163, the sentence "तुम्हारा नाम क्या है" (Baloo 2 ExtraBold 55 #012F76, box
  477,180 479x88) with a YELLOW dashed slot (907,174 59x100, #FFF1B6) inside it, the three tiles at 465.09 / 692 / 922.818, 453 in the
  order । ? , (T2's is । , ?), their shadows, the Swiftie placeholder at bottom-left. It draws NO girl (its hidden "image 218" is a
  drag-hint hand). Taken: the picture, the bubble (as the exported SVG, shadows included), the slot, the tiles, the type. Added: T2's
  standing girl in T2's place — the user asked for "the image with the standing girl", and the bubble's tail points exactly there.
- Built (build.py [t3-scene]): T3's card entry is a PUNCT_SCENE with data.variant "ask" (the card gets dsc-v-ask; its geometry is
  CSS: the picture's box, .dsc-bubble 289.306,42.61 651.745x135.269 of the padding box, the sentence centred at 608.5,109 — the box's
  centre would be 106, Chrome's Baloo ink sat 3 px above the render's there —, the slot 799,56 59x100 #FFF1B6 with its blink tint
  #FAD692 and a transparent `.gone`, the tiles at 357.09 / 584 / 814.818, 335, the "?" and "," line-box offsets swapped with the
  marks). The module (shared with T2, T2 unchanged in behaviour): an optional speech bubble (data.bubble_id) popping in (dscBubbleIn,
  scale .5 -> 1 from its tail, .5 s) with the slot and the rising sentence in stage 2; the slot's ring drawn to data.slot_w x
  data.slot_h (T2 keeps 53x90); data.box_sfx (the user's sharp pop at .8) in place of T1's soft tone when set; data.open_ms (1 s) before
  stage 2 when there is no intro line (T2 keeps 0.5 s after its intro). The flow after that is T2's byte for byte: the RECORDED
  sentence vo_demo2_sent with its re-derived word times, 2 s of the school sound with the girl's small pop, the 7 s slow whole-box
  blink, the tiles one by one with a pop each, the RECORDED explanation vo_demo2_explain (the [vo-rec] take; its whisper word times
  from vo_rec/transcripts.json) lighting the "?" — the MIDDLE tile — at "प्रश्नवाचक" (3.34 s), the other two dim, the pulse, the
  child's tap, the green border, the "?" in the slot, on to T4 by itself. Data: no intro_audio, no band; the [vo-rec] T3 hooks
  (mark_audio, explain/again/conclude_audio) dropped — vo_demo2_conclude ("सवाल पूछते समय...") is no longer played anywhere;
  vo_demo2_prashn / full / explain stay in the card (the [vo-rec] block asserts their files). Assets: demo2_assets/img_demo2_room.webp
  (q90), img_demo2_bubble.svg (as exported), sfx_demo2_sharp_pop.mp3 (bytes as given); img_demo2_girl.webp ([demo2-girl]'s cut-out)
  unregistered and removed from the dist. Nothing else changed in the dist (app.js: the module's bubble / slot-size / variant /
  box-sound / open_ms lines + comments; style.css: the .dsc-v-ask block; the card: T3's entry and the two image assets).
- Checked: scene_check.py now takes the page (T2 | T3) with a per-page config (clips' prefix, the opening — intro line vs open_ms +
  bubble pop —, the box sound, the frame's boxes, ink regions, the slot's fill / blink tint / interior, the answer tile, the next
  page; T3's render demo2b_figma_render_1280x720.png = the frame's screenshot). T3: 37/37 ALL PASS — the bubble 988 ms after the first
  frame with the slot and the rise in its frame, dscBubbleIn .5 -> 1.03, the sharp pop 16 ms before it; the "?" tile lit 0.02 s
  before its cue; boxes within 0.27 px of the frame; the sentence's ink centre within 0.5 px and the marks' within 1 px of the
  render; solid pixel diffs 0.001%. T2 re-run on the shared module: 38/38 ALL PASS. word_sync_check T2 T3 OK. demo_check.py now
  refuses T3 as well (default page T4): T4 on this build 41 PASS with the same two FAILs as on the previous build (the bar
  line's ink 8 px / 11 px off the render and the pixel diff — Baloo vs the render's Noto, by design since [baloo-font]; verified
  identical on `_before_t3_scene`'s files). smoke.py's T3 step is now the scene (the tap on the
  pulsing middle tile moves on to T4). smoke.py 51/51 passed on the new build.
  `../_before_t3_scene/` holds the [t2-scene5] dist, build.py, README, scene_check.py, smoke.py and demo_check.py.

Page 7 T3: the frame's own girl, still, no sound ([t3-girl], 2026-11-01)
- Asked: "remove the existing girl and the sound effect synced with her in page 7 T3 and make the exact same girl as shown in this
  Figma reference (724:2016) with any animation and the sound effect synced with her; rest exactly the same." Read as WITHOUT any
  animation and WITHOUT the sound: the message removes the girl's sound and names no new sound file (every sound so far was a file
  the user gave). If an animation + sound were meant, it is one data change (girl_pop / pic_sfx) away.
- The frame now has a girl: "image 272" (its fill 1024x1535, drawn 213,212 257x385 — the frame's LAST node, so above the tiles and
  the bubble) and her shadow "Ellipse 3767" (277,558 118x37, #D3A06F at .4). The frame's render was re-taken
  (demo2b_figma_render_1280x720.png; the old one, without her, is in `../_before_t3_girl/`).
- Built (build.py [t3-girl]): T3's data.image_id = img_demo2_girl_ask (demo2_assets/img_demo2_girl_ask.webp: the fill at 1024x1535,
  q90, alpha exact, 174 KB), data.girl_pop false, no pic_sfx / pic_sfx_ms; the module skips stage 3 (the 2 s school sound + the
  girl's pop) when a page has neither (`beat`), so T3's blink follows the sentence's clip by 0.3 s — T2 keeps its beat. CSS
  .dsc-v-ask: the girl's box 105,94 257x385 of the padding box, z-index 1 (above the tiles and the bubble, as the frame), her shadow
  64,346 118x37 rgba(211,160,111,.4). T2's girl bitmap stays in the dist (T2 uses it). Nothing else changed (app.js: the beat line,
  stage 2's next stage, a comment; style.css: three .dsc-v-ask rules; the card: T3's image_id / girl_pop / pic_sfx(_ms), the new
  image asset).
- Checked: scene_check.py per-page config gained `beat` and the girl's box / region; T3: the data check wants no pic_sfx and
  girl_pop false, a new check that there is no school sound and the girl is still (opacity 1, transform none, never .pop) in every
  frame, the blink timed from the sentence's clip, the girl compared with the render on her own. T3 37/37 ALL PASS: the girl's box
  within 0.10 px and her shadow within 0.17 px of the frame, her pixels mean 3.97 levels off the render (1.21% over 48), the blink
  317 ms after the sentence, solid pixel diffs 0.001%. T2 38/38 ALL PASS on the shared module. SMOKE_T3G
  `../_before_t3_girl/` holds the [t3-scene] dist, build.py, README, scene_check.py and the old T3 render.

Page 7 T3: the girl looks at the options ([t3-look], 2026-11-02)
- Asked: "when the options appear the girl standing should show an animation of looking towards these options and moving her arms
  in a suitable animation and then looking back to the screen in the exact same position as shown; this animation should repeat
  after every 5 seconds; perfect and smooth, without any unclear and disturbed animation around and of the girl; rest exactly the
  same." Read "after every 5 seconds" as a 5 s cycle from one glance's start to the next's (data.girl_look.every_ms, one number).
- Built (girl_rig.py + build.py [t3-look], the PUNCT_SCENE module): as the FIRST tile pops (stage 4) the girl's eyes slide toward
  the tiles (9 / 4.5 bitmap px = 2.26 / 1.13 px right and down, eased over 0.25 s), she leans 2 degrees their way (a shear from
  her feet over 0.5 s: her shoes never move) and her open hand lifts 11 degrees from the elbow (a touch past, settling by 0.5 s),
  bobs twice (to 65 %, 0.5 s each — "which one?") and is down by 2.2 s; the eyes are back by 2.05 s, the lean by 2.3 s: from 2.3 s
  to 5 s she is the painting again, and the cycle repeats every 5 s until the child's tap. data.girl_look carries the amounts and
  the cycle (every_ms 5000, active_ms 2300, gx, gy, arm_deg, lean_deg -> CSS variables on .dsc-girl); the choreography is three CSS
  keyframe sets (dscLookEye / dscLookLean / dscLookArm, each every_ms long, started together on .dsc-girl.look, infinite, their
  percentages of the 5 s). The tap's lookOff takes the class away only in a REST phase of the cycle (the phase read from the
  running animation's own clock), so she is never caught mid-move. The girl is her own bitmap in LAYERS (.dsc-grig, each a window on
  the same 257x385 image, masked by a sheet cut by girl_rig.py and inlined in the CSS as a data URI — nothing to load, no first-frame
  flash): the body with a hole where the forearm is; each eye's interior (the painted stroke's inner edge, traced ray by ray from
  inside, completed by an ellipse where the iris hides it, 0.6 px in) holding a window, a sclera-coloured disc over the painted
  iris and the iris itself (the painted disc; its part under the stroke made up from its own radial profile) that slides; the
  forearm + hand, cut across the arm 10 px up from the elbow pivot (the cut feathered 6 px, the body whole under it); the braid tip,
  painted last. The elbow: the forearm's lower edge is a straight run (rms 0.18 px) that bends from B 791.7,594 of the bitmap; the
  pivot sits 44 px in on the inward normal there, so the keep circle through B is tangent to that edge and lies inside the arm
  everywhere else (measured: by >= -0.04 px) — the body keeps the disc, the hole starts beyond it, and the turned edge leaves the
  static one at B by R(1 - cos 11 deg) = 0.8 bitmap px = 0.2 px on the page; the crease stays whole with the body (the cut 10 px up:
  its top end reaches 8 px past the pivot — with the cut through the pivot its top turned with the arm, a second stroke); the
  forearm's upper edge lies UNDER the braid tip, so the body keeps a 14 px band there and the arm slides under the hair; the hole
  and the patch are hard partitions (a half-transparent silhouette pixel kept by the body and painted by a layer composites darker),
  the keep zones keep opaque pixels only. The sheets are RGBA with the mask in ALPHA: Chrome reads a raster mask's alpha
  (mask-mode match-source) — the first build's greyscale PNGs masked nothing and showed a turned ghost of the whole figure
  (masktest: an L PNG leaves the element whole, an RGBA one masks, also through var()). At rest the layers give the painting back
  (girl_rig.py's own composite of the sheets: 40 px of the figure over 8 levels, 9 over 24, all at the irises' rims). T2 (no
  data.girl_rig) keeps its one image and its code path; the module otherwise unchanged (girlHtml, the look variables, lookOn in
  stage 4's first tile, lookOff in the tap). style.css +82 KB (the seven sheets). The scratchpad's look_frames.py pauses the rig's
  animations at chosen times and shoots her box at 3x — how the frames here were looked at.
- Checked: scene_check.py T3 — the data; the five masked layers at her box's size, every window the same bitmap, the discs and
  irises placed, the pivot at the elbow (188.91,143.89 of her box), the lean's origin at her feet, all at identity before the
  tiles; .look in the frame the first tile pops, nothing moving before; the arm to -11.9 at 0.37 s, -7.1..-11.6 while it bobs, 0
  from 2.25 s to the cycle's end; the eyes at (2.26, 1.13) by 0.3 s and held, the lean 2 degrees by 0.6 s, neither past its mark;
  smooth — per frame the arm <= 1.19 degrees, an iris <= 0.29 px (the first cut had a 0.22 s saccade starting at 0.65 px a frame:
  eased both ends now), the lean <= 0.17 degrees, the arm never below 0; the lift's onsets 5000 / 5000 / 5000 ms apart (four
  glances before the tap); after the tap the class leaves in a rest phase, every transform identity around it, 700 ms after the
  tap = the running gesture's end; her pixels at rest (the rig paused 3 s into its cycle) vs the render: mean 3.97 levels, 1.22 %
  over 48 — the [t3-girl] numbers. 45/45 ALL PASS. Frames of the glance at 3x (0 .. 4.9 s, 6x zooms): the elbow's bottom and the
  crease unmoved, the junction's step under a third of a page px, the hand sliding under the braid, the shoes still through the
  lean, the eyes' strokes never overpainted; her box at rest vs before the glance (inside her silhouette): 180 of 292k px over 24
  levels, max 67 (the masked layers' edges). T2 on the shared module (no rig): 38/38 ALL PASS. word_sync_check T2 T3 OK.
  smoke.py 51/51 passed on the new build. Nothing in the dist changed but T3's card data, the scene module's girl markup + look
  control (app.js) and the appended rig CSS (style.css); no new asset files.
  `../_before_t3_look/` holds the [t3-girl] dist, build.py, README and scene_check.py.

Page 7 T3: the girl's glance every 7 seconds ([t3-look7], 2026-11-02)
- Asked: "the animation of the girl should repeat after every 7 seconds instead of 5 seconds; rest exactly the same."
- Built (build.py [t3-look7]): data.girl_look.every_ms 5000 -> 7000. The keyframes had been written as percentages of a 5 s cycle,
  so a longer cycle alone would have slowed the gesture by 40 %; they are now generated (_look_kf) from the gesture's own times in
  ms (the eyes 250 / 1750 / 2050, the lean 500 / 1700 / 2300, the arm 100 / 500 / 800 / 1100 / 1400 / 1650 / 2200) as percentages
  of every_ms: the gesture is the 5 s build's to the millisecond, back at rest by 2.3 s; only the rest after it grows (2.7 -> 4.7 s).
- Found on the way and fixed (a fault of [t3-look], invisible): on a COLD browser the first glance stuttered — a 83-117 ms frame
  as the arm began to lift, in 6 of 6 fresh browsers (a page without the glance: never over 17 ms). The trace: the GPU compiling
  shaders and re-rastering for the first frame that draws the masked layers tilted. Two changes: (1) the rig's three animated
  elements are composited from mount (will-change: transform; was only while .look) — the glance's start no longer switches how
  she is drawn (that switch had moved her edges by up to 46 levels at 2x, mean 0.47; now at most 1 level); (2) a warm-up: 560 ms
  after the mount (the slide-in is over, the bubble comes at 1 s — nothing moves) .warm tilts the layers by 0.001 degree / px
  for 150 ms (her pixels: at most 4 levels at 3x, mean 0.02), once her bitmap is drawn (if it is still loading, as soon as it is,
  unless the glance has begun). Result, fresh browsers: the first glance's worst frame 33-62 ms (one or two dropped frames)
  instead of 83-117 ms; later glances 17 ms. NOT removed entirely: what remains is raster work for the real motion's scale that
  an invisible warm-up cannot reach (it would need the lean built differently). A browser that has drawn the page once keeps
  its compiled shaders, so a returning child does not see even that.
- Checked: scene_check.py T3 47/47 ALL PASS (the cycle 7 s; the arm, eyes and lean on the gesture's old times; smooth; the lift's
  onsets 7000 / 7001 ms apart, each within the frame it was seen in — the first cut of this check failed on a cold-start frame
  that delayed the first onset's sample by 70 ms; the warm-up once at 539 ms for 150 ms, thousandths only; the composited layers
  from mount; the first glance's frames under 75 ms on the check's cold browser — 62; after the tap the class leaves in a rest
  phase, in the tap's own frame when the tap falls in one — the old check wanted a later frame; her pixels at rest vs the render
  mean 3.95 levels). T2 38/38 ALL PASS. word_sync_check T2 T3 OK. smoke.py 51/51 passed on the new build.
  The dist differs from `../_before_t3_look7/` (the [t3-look] 5 s build, build.py, README, scene_check.py) only in T3's every_ms,
  the three keyframe rules, the will-change rule, the .warm rule and the module's warm-up lines.

Page 9 G1: the girl stays still — a ball bounce was built and withdrawn ([g1-ball] -> [g1-still], 2026-11-02)
- Asked: "At Page 9 G1 when the options appear the girl standing should show an animation of playing with the ball and thumping
  the ball on the ground with this sound effect synced (freesound_community-bowling-ball-90863 (1).mp3), then looking back to the
  screen ... repeat after every 7 seconds". The ball hid her far arm, so the user chose (asked) to have what it uncovers PAINTED;
  girl_rig_g1.py built it (the ball as its own image, completed panel by panel from its white cap, a rest and a clean version
  crossfaded; the painted bodice / skirt / arm / cupped hand; the hands in front; the thump on each floor contact read off the
  ball's own animation clock). Then: "No remove the ball animation from page 9 G1, keep the page without any animation of the girl
  at this page; rest keep everything exactly the same." So nothing of it ships: build.py and scene_check.py are back to
  `../_before_g1_ball/` (the [t4-basket] state) and the dist's three files are byte-identical to that build's (checked with cmp);
  the copied sfx_g1_ball_thump.mp3 is gone from the dist. girl_rig_g1.py, g1_assets/girl_rig/ and g1_assets/sfx_g1_ball_thump.mp3
  stay on disk, unused; `../_before_g1_still/` holds the ball build (the dist's files, build.py, scene_check.py).

Page 8 T4: the girl looks into her basket as the options appear, every 7 s ([t4-basket], 2026-11-02)
- Asked: "At Page 8 T4 when the options appear then the girl standing should show an animation of looking inside the fruit basket
  by raising the fruit basket a little bit she is carrying it in a suitable animation and then looking back to the screen in the
  exact same position as shown and this animation should repeat after every 7 seconds. Perfect and smooth without any unclear and
  disturbed animation around and of the girl. Apply this at page 8 T4; rest keep everything exactly the same."
- The look (T4's data.girl_look on data.girl_rig "basket"; the module's .look, added as the FIRST tile pops — the stage-4 hook T3's
  glance uses): one 7 s cycle whose first 2.4 s is the move, in her 224x336 box — the basket with both hands rises 3.5 px (16
  bitmap px) over 0.65 s (eased both ends), holds to 1.75 s, is down by 2.35 s; her forearm (the viewer's left) SHEARED about the
  elbow's vertical line on the same stops, so its wrist end rises exactly with the hand (lockstep, measured 0.013 px); her head
  with both braids and the eyes dips 1.5 px from 0.15 s to 0.7 s, up by 2.25 s; her irises drop into the basket (0.33, 1.31 px)
  by 0.48 s, drift over the fruit (0.88, 1.31) by 1.3 s and are back as painted — looking at the screen — by 2.05 s, before the
  basket has settled; the rest of the cycle she is the painting; it repeats until the child's tap (lookOff waits for a rest
  phase, reading data.girl_look.anim's clock). The tiles, the blink, the explanation, the taps: unchanged.
- The rig (girl_rig_t4.py -> demo3_assets/girl_rig/, inlined as data URIs, masks once each via --m): .dsc-brig = the patch behind
  what the motion uncovers, the body (with the hole), the forearm, the elbow's fold (static, over the forearm: it tucks under the
  crease), the head group (the head above the jaw's cut WITH both braids and bobbles — no cut crosses any hair — and the eyes as
  girl_rig.py's: interior windows, sclera discs, completed irises), the basket with the fruits, the handle and both hands; the
  head group is under the basket, so the braid tip slides behind the handle. Segmentation: the dress as a FLOOD through its pinks
  (hue < -14: the sleeves' dark-magenta outlines are the dress's, the apple's red is not), its white work and the white-pink
  blends (else the basket's flood took the motif's rims and they rose with the handle as dotted ghosts); skin by saturation
  (0.40-0.61) — the basket's weave and handle (0.62-0.98) share its hue; her other arm, seen inside the handle's arc, its own
  static flood (seeded below the handle); the braid tip kept out of the basket by a polygon along the handle's outer edge; the
  moving masks take 2 px of the dress / her arm next to them (their outlines' blends: no line left behind). The patch: each
  uncovered band COPIED from the static picture just past it — below for the lift, above for the dip — by its thickness (one
  offset per band, so neighbouring columns agree), along the two measured slanted edges (the dress's right edge x = 0.385 y +
  416.1, her other arm's right edge), Poisson-matched to the static picture at every seam; a harmonic fill where nothing static
  is within 4 px (the head's top: clear). Tried and dropped on the zooms: a per-column mirror (it fragmented the bodice's motif
  and stair-stepped the pleats), a cut through the braids (it stepped their silhouette as the head dipped), box-shaped bobbles
  (they took the sleeves' corners; now six measured spheres). At rest the layers give the painting back within 8.4 levels (the
  model); in Chrome the irises re-sample against the plain image (273 px over 24 levels at 1x) exactly as T3's live rig does
  (256 px) — the plain image is never shown: every cycle returns to the rig's own rest frame. style.css +167 KB (the sheets).
- Built: build.py [t4-basket] — LOOK4 from rig.json (T4's data: girl_rig "basket", girl_look: every / active ms, anim, lift_px,
  dip_px, shear_deg, elbow_x, gaze), the module (the rig's markup for girl_rig "basket", the T3 markup untouched; lookOff reads
  look.anim || "dscLookArm"; the warm-up finds .dsc-gbody or .dsc-bbody), the CSS (the layers; dscBasketLift / Fore / Head / Eye
  from ms stops), `import math`. T3's data, markup and CSS unchanged (its glance runs as before).
- Checked: scene_check.py T4 52/52 (new [t4-basket] lines: the data, the rig at mount, .look at the first tile's pop, the warm-up,
  the lockstep, the lift / dip / gaze amounts and times, smoothness, the 7 s period, the cold start, the rest at the tap; a "by"
  time allows the one frame it is first seen in), T3 47/47, T2 37/37, G1 42/42, smoke.py 53/53, word_sync_check T2-G3 none off;
  frame seeks in Chrome at 3x (the animations paused and sought). `../_before_t4_basket/` holds the [t2-quiet] dist and tools.

Page 6 T2: no school sound, no pop of the girl, no wave ([t2-quiet], 2026-11-02)
- Asked first: "At page 6 T2 remove the sound effect and the pop animation of the girl synced with it; instead, before the options
  appear, the girl should look towards the screen and wave her one hand as if saying bye ... repeat every 7 seconds ... Apply this
  at page 7 T3 of this file". A wave was built on both girls ([girl-wave]: rigs, a palm swap on T2, T3's glance replaced). Then:
  "No remove this hand wave animation of the girl at page 6 T2 ... why you applied this hand wave at page 7 T3 also?? Keep the
  animation of page 7 T3 same as before, don't apply this hand wave there." So the wave is gone from both pages and the one part of
  the first ask that stands is T2 losing its school sound and its pop.
- Built: build.py = the [g3-scene] build.py (`../_before_wave/build.py`) with ONLY T2's data changed: no data.pic_sfx /
  pic_sfx_ms (sfx_demo1_school.mp3 stays in the dist, unused), data.girl_pop false. The module's own [t3-girl] path then skips
  stage 3: the girl stands still as painted, the slot's 7 s blink starts 0.3 s after the sentence's clip with the tiles popping in
  one by one (they came 0.3 s after the 2 s school sound before), the explanation and the rest unchanged. The dist's app.js and
  style.css are byte-identical to `../_before_wave/`'s; index.html differs in those three keys of T2's data only. T3 is exactly
  as before: its [t3-look7] glance at the tiles every 7 s.
- Checked: scene_check.py T2 37/37 (its config beat=False: the [t3-girl] no-sound / no-pop / still-girl line and the blink 0.3 s
  after the clip), T3 47/47 (the warm-up's window 0.4-1 s after the first sampled frame — 429 ms was seen on one run, as with the
  wave; a run before that had one frame with an iris step of 0.514 px against the 0.45 limit and passed on the re-run, the code
  byte-identical to the approved T3), smoke.py 53/53, word_sync_check T2 T3 none off.
  `../_before_t2_nowave/` holds the wave's state (the dist's three files, build.py, README, scene_check.py, smoke.py);
  girl_rig_t2.py and demo1_assets/girl_rig/ stay on disk, unused by the build.

Page 11 G3: the garden scene from Figma 716:1262, G1's pick with the "," in the sentence's own slot ([g3-scene], 2026-11-02)
- Asked: "https://www.figma.com/design/R6YdoMpD5l2tL0rcT8pXiE/FLN-by-MJ?node-id=716-1262 — at page 11 G3 make the exact same layout
  as this figma reference and follow the exact same flow as page 9 G1 for the correct answer as the (,) sign; rest keep the flow the
  same as page 9 G1; rest keep everything exactly the same."
- The frame (716:1262 "11 G3"): T2's card (96,106 1088x508) filled by a garden picture ("image 284", 1671x941 — T2's hallway
  bitmap's size, a different picture; drawn at -15,-120 1117x630 of the card, cover: the box's aspect is the bitmap's to 0.2%); the
  girl pointing at the flowers ("image 283", 1024x1536, at 138,135 218x328 of the card) on her ellipse (810:14, 147,433 172x38,
  #97CF28 at .4 — it reaches 8 px below her box); the sentence 807:6 "बाग में गुलाब    गेंदा और चमेली के फूल हैं ।" (Baloo 2 ExtraBold
  55 #012F76, centred in a 893 box at 98,36 of the card, a four-space run after गुलाब where the white slot 807:7 33x38 sits at 388,83
  — 2px dashed rgba(86,86,86,.85), 8px corners; the sentence already ending with its danda); the tiles । , ? (T2's order, faces and
  mark offsets) at 474.09 / 701 / 931.82, 467 over opaque #97CF28 ellipses (118x26 at y 566, on the grass); its own Swiftie
  716:1454 (not used: T1's standing Swiftie and chip, as T2-T4 / G1 / G2); a hidden title bar and a hidden "image 218".
- Built (build.py [g3-scene]): G3's card entry = G1's ([g1-scene] + [g1-quiet]: type PUNCT_PICK, data.scene, no_idle_vo) with
  data.variant "pick3" (card class dsc-v-pick3), the frame's slot size (data.slot_w 33 / slot_h 38), its sentence vo_g3_sent (the
  [vo-rec] recording, whisper word times — ten words, the danda one of them) with data.sentence.gaps [2] (the slot after गुलाब: T4's
  in-sentence mechanism — the word carries the gap, .dsc-gap, its width the variant's CSS; the slot's place too) and "," as
  data.mark — the middle tile the answer; the instruction line G1's vo_g1_intro as before; the [vo-rec] hooks on G3's data unchanged
  (the name vo_recap_alp_name, the praise vo_ok, hint 1 / 2; hint 3's line vo_g3_hint3 stays registered — unspoken since
  [hand-quiet]). In place of the [pick-fig] page on the PUNCT_DEMO module (frame 528:424's title bar, picture box, sentence bar,
  its per-side-dashed small slot (data.slots) and data.layout go with it; img_g3_flowers stays in the dist, unused). The flow is
  G1's to the letter — the module unchanged: the instruction line over the picture and the girl, standing; 0.5 s later the
  sentence rising whole with the small slot popping in (in its gap) and T1's text pop; the recorded clip with the words lit, once;
  0.3 s later the 7 s blink with the tiles popping in one by one, each the child's as it pops; a wrong tile's wiggle + the buzz +
  hint 1 / hint 2 / the hand; the right tile (",") pressed, its comma in the slot in that frame (its ink centred — the demos'
  centreInk) with the correct sound, the confetti and "शाबाश!", G4 1 s later; the chip says the instruction line again; no idle
  re-read. CSS .dsc-v-pick3: the picture -27,-132 1117x630 of the padding box (cover); the sentence centred on 533,71 (the
  box's centre 532.5,68: measured word by word against the render) with the gap after गुलाब 33 px (measured the same way); the
  slot 376,71 33x38; the tiles 366.09 / 593 / 823.82 at 349; the tile ellipses #97CF28; the girl 126,123 218x328 (cover), her
  ellipse 9,298 172x38 of her box at rgba(151,207,40,.4) (the first build had it at 21,310 — the card's 12 px added twice; scene_check's
  frame table caught the 12 px and it was fixed before the final run). Assets (from the Figma connector, downloaded into the scratchpad first):
  g3_assets/img_g3_garden.webp (image 284's fill, q90, 56 KB), img_g3_girl_point.webp (image 283's fill, q90, alpha exact, 176 KB);
  g3b_figma_render_1280x720.png = the frame's 1x export. Nothing else in the dist changed: the card's G3 entry + two image entries;
  style.css the .dsc-v-pick3 block; app.js two comments (the alias's and the module's). No page is on the PUNCT_DEMO module's tap
  mode any more (the module and its CSS stay; pick_check.py refuses every page now, kept for the record).
- Checked: scene_check.py G3 (new config on the pick-mode branches — G1's taps and checks with the "," the answer, the wrong tiles the
  first and the third; + the in-sentence slot's data): 43/43 (the final run; the first run's frame table had caught the girl's ellipse 12 px off — fixed, see above — and two check artifacts: the data line had expected no hint-3 line, but [vo-rec] keeps vo_g3_hint3 registered, unspoken; and the Swiftie had been looked for after the move-on, on G4, which has none). scene_check G2 (its next page now the G3 scene) 43/43..
  smoke.py 53/53 (the G2 -> G3 step expects the scene card with the gap; G3's taps on .dsc-tile; G3 -> G4 as before).
  word_sync_check G1 G2 G3 all OK. `../_before_g3_scene/` holds the [g2-scene] dist's three files, build.py, README, scene_check.py,
  smoke.py and pick_check.py.

Page 10 G2: the street scene from Figma 716:1058, G1's pick with the "?" ([g2-scene], 2026-11-02)
- Asked: "https://www.figma.com/design/R6YdoMpD5l2tL0rcT8pXiE/FLN-by-MJ?node-id=716-1058 — at page 10 G2 make the exact same layout
  as this figma reference and follow the exact same flow as page 9 G1 for the correct answer as the (?) sign; rest keep the flow the
  same as page 9 G1; rest keep everything exactly the same."
- The frame (716:1058 "10 G2"): T2's card (96,106 1088x508) filled by a street picture ("image 266", 1815x866 — the same SIZE as
  T4's park bitmap but a different picture; drawn WHOLE at -34,-5 1152.714x550 of the card, the box with the bitmap's aspect); the
  girl with the yellow bag, walking ("image 275", 1024x1536, at 934,227 236x354 of the STAGE — a child of the frame, not of the
  card, its last node; her box lies inside the card's padding box and her ink clear of the tiles, so she is drawn inside the card's
  clip as the other scenes' girls are) on her ellipse (750:2551, 969,534 145x38, #E99560 .41); the sentence 724:2257 "तुम कहाँ जा रहे
  हो" (Baloo 2 ExtraBold 55 #012F76, centred in a 479 box at 363,189); the white slot 724:2258 59x100 (T3's size) at 791,184 (2px
  dashed rgba(86,86,86,.85), 8px corners); the tiles । , ? (T2's order, faces and mark offsets) at 334.09 / 561 / 791.82, 426 —
  NO ellipses under them in this frame; its own Swiftie 716:1250 (not used: T1's standing Swiftie and chip, as T2-T4 / G1); a hidden
  title bar, a hidden "image 218", and a stray copy of the whole T3 frame parked inside at y -3415 (outside the frame's bounds —
  not drawn, not used).
- Built (build.py [g2-scene]): G2's card entry = G1's ([g1-scene] + [g1-quiet]: type PUNCT_PICK, data.scene, no_idle_vo) with
  data.variant "pick2" (card class dsc-v-pick2), the frame's slot size (data.slot_w 59 / slot_h 100), its sentence vo_g2_sent (the
  [vo-rec] recording, whisper word times) and "?" as data.mark — the third tile the answer; the instruction line G1's vo_g1_intro
  as before; the [vo-rec] hooks on G2's data unchanged (the name vo_recap_prashn_name, the praise vo_ok, hint 1 / 2; hint 3's line
  vo_g2_hint3 stays registered — unspoken since [hand-quiet], as on the demo-module page). In place of the [g2-girl] page on the
  PUNCT_DEMO module (frame 600:197's title bar, picture box, sentence bar and data.layout go with it; img_g2_girl_bag and
  img_g2_boy_bag stay in the dist, unused). The flow is G1's to the letter — the module unchanged: the instruction line over the
  picture and the girl, standing; 0.5 s later the sentence rising whole with the slot popping in and T1's text pop; the recorded
  clip with the words lit, once; 0.3 s later the 7 s blink with the tiles popping in one by one, each the child's as it pops; a
  wrong tile's wiggle (the pop-in kept first in its animation list) + the buzz + hint 1 / hint 2 / the hand; the right tile ("?")
  pressed, its mark in the slot in that frame with the correct sound, the confetti and "शाबाश!", G3 1 s later; the chip says the
  instruction line again; no idle re-read. CSS .dsc-v-pick2: the picture -46,-17 1152.714x550 of the padding box; the sentence
  centred on 495,118 (the box's centre 494.5,115: measured word by word against the render); the slot 683,66 59x100; the
  tiles 226.09 / 453 / 683.82 at 308; .dsc-tshade display none; the girl 826,109 236x354, her ellipse 35,307 145x38 at
  rgba(233,149,96,.41). Assets (from the Figma connector, downloaded into the scratchpad first): g2_assets/img_g2_street.webp
  (image 266's fill, q90, 37 KB), img_g2_girl_bag2.webp (image 275's fill, q90, alpha exact, 181 KB); g2b_figma_render_1280x720.png
  = the frame's 1x export. Nothing else in the dist changed: the card's G2 entry + two image entries; style.css the .dsc-v-pick2
  block; app.js two comments (the alias's and the module's).
- Checked: scene_check.py G2 (new config on the pick-mode branches — the same taps and checks as G1 with the "?" the answer, the
  wrong tiles the first two; the clip names in its sample now mapped from the page's own intro / sentence clips, since G2's intro
  line is G1's file; a frame without tile ellipses: .dsc-tshade display none): 43/43 in the final run (42 + one check artifact of its own at the time: the data line expected no hint-3 line; [vo-rec] keeps vo_g2_hint3 registered, unspoken — the check now expects it). scene_check G1 (its next page now the
  G2 scene) 42/42.. smoke.py 53/53 (the G1 -> G2 step expects the scene card; G2's taps on .dsc-tile; G2 -> G3 as before).
  word_sync_check G1 G2 all OK. pick_check.py refuses G2 now too (G3 is its only page). `../_before_g2_scene/` holds the [g1-quiet]
  dist's three files, build.py, README, scene_check.py, smoke.py and pick_check.py.

Page 9 G1: the sentence read once, no pop-in after a wrong tap's wiggle ([g1-quiet], 2026-11-02, after [g1-scene])
- Asked: "At page 9 G1 once the VO of the sentence is over then the VO and the highlight animation of the sentence should not
  repeat after once, and also when the user taps on any wrong option then why the incorrect option is showing an appearing
  animation every time the user taps on any wrong option? Fix this. Rest keep everything exactly the same." — and again, before
  the rebuild: "once the VO of the sentence is over with the highlight synced then the VO and the highlight animation of the
  sentence should not repeat again with the same highlight animation."
- The repeat was the engine's idle reminder (one per guided page, 7 s after the last quiet moment — armIdleVo): on the [g1-scene]
  page the tiles are the child's from the first tile's pop, so its 7 s of quiet ran out right as the slot's blink ended and
  state.replayAudio read the sentence again, words lit. Built: G1's data.no_idle_vo true and the engine's armIdleVo skips a page
  whose data says so (next to its type exclusions: SENT_PICK, LETTER_STORY, STAMP_DEMO) — the sentence's clip and its word light
  play ONCE on the page, full stop: the 🔊 chip, live while the tiles are the child's, says the instruction line vo_g1_intro again
  instead of the sentence (the module's pick mode: state.replayAudio = the intro line; as the chip does on the lesson's ordinary
  pages, which replay their prompt). G2 / G3 keep their idle reminder and their chip's sentence re-read (no flag, their own module). The pop-in: a wrong tile's wiggle (.dsc-tile.wiggle = animation wgNo)
  had REPLACED the tile's animation list, so as the wiggle's class left the list went back to dscTileIn and the pop-in ran again
  (the [t2-scene5] gotcha with the blink); the rule is .dsc-tile.in.wiggle{animation:dscTileIn .45s ease-out,wgNo ...} — the
  pop-in stays first and is never restarted (the press .in.on the same way). That fix went into the dist with [g1-scene]'s last
  rebuild, before the question was asked; the dist the question was asked on was the earlier one.
- Checked: scene_check.py G1 — the data flag; after each wrong tap both wiggled tiles at the identity transform through the second
  after the wiggle's class leaves; the sentence's clip started exactly ONCE on the page and no word lit after that reading (the
  chip's tap after hint 1 says the instruction line again, no word lit; the intro line twice: the page's and the chip's); the hand run
  waits 8.5 s of quiet with the tiles the child's first: the sentence's clip has sounded once, no word lit, nothing speaking, the
  idle ticker not running: 42/42 (final run). smoke.py 53/53; word_sync_check G1 OK. T2 / T3 / T4 / G2 / G3 untouched by this
  (the engine patch adds a data condition only): their [g1-scene] runs stand. `../_before_g1_quiet/` holds the [g1-scene] dist's
  three files and README, build.py with this entry's two code changes undone (its comments carry both entries), and scene_check.py
  with this entry's checks (they only add).

Page 9 G1: the room scene from Figma 715:856 on T2's module, the tiles the child's ([g1-scene], 2026-11-02)
- Asked: "https://www.figma.com/design/R6YdoMpD5l2tL0rcT8pXiE/FLN-by-MJ?node-id=715-856 — at page 9 G1 make this exact same layout;
  after the instruction VO in the bg, first the image inside the blue frame along with the girl, then the sentence along with the
  empty blank box, then the VO of the sentence with the exact same highlight animation as page 6 T2, and the exact same type of flow
  with the options as page 6 T2. But on G1 the correct option will not pulse and all three options stay tappable; a wrong option
  wiggles with the incorrect sound effect synced; for the first wrong attempt use the exact same feedbacks for the right and the
  wrong options as before on this page; when the correct option is tapped it also appears in the sentence synced with it, and the
  exact same confetti as before; rest exactly the same."
- The frame (715:856 "9 G1"): T2's card (96,106 1088x508, 12px #5A8FEE, 64px corners) filled by a room picture ("image 274",
  1829x860, drawn WHOLE at -3,-3 1095x514.872 of the card — the box has the bitmap's aspect, so no crop; it covers the #404040
  rectangle under it; a different room from T2's hallway); the girl with the ball ("image 273", 1024x1536, at 133,57 252x378 of
  the card, the frame's last node) on her ellipse (749:2547, 154,395 158x34, #E1B48E .5 in a .6 node); the sentence 714:845
  "पिंकी गेंद से खेल रही थी " (Baloo 2 ExtraBold 55 #012F76, centred in a 557 box at 368,81 of the card; its text ends in a space);
  the white slot 724:2228 53x90 at 899,80 of the card (2px dashed rgba(86,86,86,.85), 8px corners); the tiles । , ? (T2's order,
  faces and mark offsets) at 494.09 / 721 / 951.818, 397 (T2's row, T4's columns) over #E1B48E .6 ellipses (118x26 at y 496); its
  own Swiftie 715:1051 "Hello (2) 1" (not used — T1's standing Swiftie and chip, as T2 / T3 / T4); a hidden title bar and a hidden
  "image 218".
- Built (build.py [g1-scene]): G1's card entry keeps type PUNCT_PICK and phase "guided" (the engine's whole-stage frame, the
  answerable type, the round and its gate are keyed on them) and gets data.scene true + data.variant "pick" (card class
  dsc-v-pick); the PUNCT_PICK alias is now a dispatcher — a page with data.scene mounts PUNCT_SCENE, the others (G2, G3) PUNCT_DEMO's
  tap mode as before. The flow: the instruction line vo_g1_intro over the picture and the girl, standing from the first frame (T2's
  stage 1; the standing Swiftie and the chip with it); 0.5 s after it the white slot pops in with the sentence rising whole and T1's
  text pop (T2's stage 2); the clip vo_g1_sent with each word lit (the [word-sync] light); 0.3 s later T2's options flow — the slot
  blinks 7 s (the slow whole-box fades, 1.75 s cycles) while the tiles pop in one by one, 350 ms apart, each with T2's pop (no
  school sound / girl pop, as T3 / T4) — and the module's new pick mode: each tile is the CHILD's from the frame it pops in (.live,
  the page's drive off, Swiftie pointing), no explanation, no lit tile, no pulse, all three tappable. The feedback is the page's own
  as before (ported from PUNCT_DEMO's tap mode, the same engine calls): a wrong tile wiggles (wgNo, one --fx-beat, its colours
  unchanged) with the kit's wrong buzz (sfx_wrong_new.ogg) in that frame, the attempt counted, then the [vo-rec] hint ladder —
  hint 1 vo_build_hint1 / hint 2 vo_build_hint2 half a second after the wiggle; the 3rd wrong tap ([hand-quiet]) the pointing
  hand under the right tile, the other two dead and dim (.off at .6, the scene's dim), no line and nothing spoken again; [tap-lock]
  no tile answers while a feedback sound or line plays; the idle reminder (7 s of quiet) and the 🔊 chip read the sentence again,
  words lit, a tap cutting that reading short. The right tile presses (the demos' dmfTap — its colours kept: no green border, no
  glow, as the pick page before), its mark lands in the slot in that frame (its ink centred), the kit's correct sound, the confetti
  (confettiCannon, with its sound) and the happy Swiftie, "शाबाश!" (vo_ok) and PACE.tail (1 s) later the page moves on to G2;
  after the hand: no line, 1.7 s. The slot's box stays (as the pick page's did). The telemetry is unchanged (sendQuestionAnswered,
  answer_wrong, punct_build_done, the on_complete signal). CSS .dsc-v-pick: the picture -15,-15 1095x514.872 of the padding box;
  the sentence centred on 635.5,116 (the box's centre 634.5,113: Chrome's Baloo ink sat 1 px left and 1 px below the render's
  there, measured word by word — every word within 0.5 px now); the slot 887,68; the tiles 386.09 / 613 / 843.818 on T2's row (279);
  the tile ellipses rgba(225,180,142,.6); the girl 121,45 252x378, her ellipse 21,338 158x34 at rgba(225,180,142,.3); the pick's
  tile states .wiggle (wgNo) and .on (dmfTap). Assets (from the Figma connector, downloaded into the scratchpad first):
  g1_assets/img_g1_room.webp (image 274's fill, q90, 20 KB), img_g1_girl_ball2.webp (image 273's fill, q90, alpha exact, 195 KB);
  g1b_figma_render_1280x720.png = the frame's 1x export. Kept: img_g1_girl_ball and vo_demo1_purn registered and shipped (unplayed
  now), the [vo-rec] hooks on G1's data (mark_audio, ok_audio, hint1/2/3_audio) as they were. Nothing else in the dist changed:
  the card's G1 entry + two image entries; app.js the module's pick mode and the alias; style.css the .dsc-v-pick block.
- Checked: scene_check.py G1 (new config, pick mode: the data, T2's opening / sentence / blink / tiles checks, then the pick's — each
  tile live as it pops, the early taps ignored, the wrong taps' wiggle + buzz + hint lines, the [tap-lock] tap ignored, the chip's
  re-read, the press with the mark / correct sound / confetti / praise and G2 1 s after; a second run with three wrong taps — the
  hand under the right tile, the dead decoys, the guided tap without a line; the geometry and pixel diff vs the render):
  40/40 (42/42 in the final run with the later checks). scene_check T2 38/38, T3 47/47, T4 40/40 on the shared module (T4's next page now expected to be
  the G1 scene). smoke.py 53/53 (the T4 -> G1 step expects the scene card; G1's taps on .dsc-tile; the dev nav's T4 runs end at
  the G1 scene). word_sync_check T2 T3 T4 G1 all OK. pick_check.py refuses G1 now (G2 / G3 unchanged: 54 pass + the 2 pre-existing fails — the bar text 10 px low and the pixel diff — confirmed on the build from before this session).
  `../_before_g1_scene/` holds the [t4-scene] dist, build.py, README, scene_check.py, smoke.py, pick_check.py and word_sync_check.py.

Page 8 T4: the park scene from Figma 723:1575 on T2's module ([t4-scene], 2026-11-02)
- Asked: "https://www.figma.com/design/R6YdoMpD5l2tL0rcT8pXiE/FLN-by-MJ?node-id=723-1575 — at page 8 T4 make this exact same layout;
  first the image inside the blue frame along with the girl standing, then the sentence along with the empty blank boxes, then the
  VO of the sentence with the exact same highlight animation as page 6 T2, then the exact same flow with the options as page 6 T2;
  the VO इस वाक्य में कई सारे नाम एक साथ लिखे गए हैं । जब हमें इस तरह कई नाम लिखने हों तो उनके बीच अल्पविराम आता है । in between,
  and then the same flow as page 6 T2 for the (,) sign; rest exactly the same."
- The frame (723:1575 "8 T4"): T2's card (96,106 1088x508, 12px #5A8FEE, 64px corners) filled by a park landscape ("image 264", its
  fill 1815x866, drawn rotate(180) + flipY = MIRRORED, at -102,-124 1371x654 of the card — it covers the hidden "image 263" and the
  #404040 rectangle under it entirely); the sentence 728:2308 "मेरे पास आम    केला    सेब और संतरा है ।" (Baloo 2 ExtraBold 55
  #012F76, centred on 640.5, box 194,147 893 wide) with TWO white slots 37x42.606 at 495,188 and 645,188 (2px dashed
  rgba(86,86,86,.85), 8px corners) in its four-space runs; the tiles । , ? (T2's order) at 494.09 / 721 / 951.818, 447 (T2's faces,
  bases and mark offsets) over opaque #FEB564 ellipses (118x26 at y 546 — on the sandy path, as good as invisible); the girl with a
  fruit basket ("image 276", 1024x1535, 240,257 224x336 — the frame's last node) on her opaque #FEB564 ellipse (729:2321, 257,546
  190x47); its own Swiftie 723:1767 (not used — T1's standing Swiftie and chip, as T2 / T3); a hidden title bar.
- Built (build.py [t4-scene]): T4's card entry is a PUNCT_SCENE with data.variant "list" (card class dsc-v-list), in place of the
  [demo-fig] PUNCT_DEMO page (frame 523:320's title bar, picture box, sentence bar and second reading go with it). The flow: the
  picture and the girl, standing, from the first frame, alone for data.open_ms (1 s); then BOTH slots pop in with the sentence rising
  whole and T1's text pop (T2's stage 2; no bubble and no box sound); the RECORDED clip vo_demo3_sent with each word lit (the
  [word-sync] light); 0.3 s later T2's options flow — both slots blink together for 7 s (the slow whole-box fade, 1.75 s cycles)
  while the tiles pop in one by one, 350 ms apart, each with T2's pop; then the RECORDED explanation vo_demo3_explain (the [vo-rec]
  take of exactly the text asked; its whisper word times from vo_rec/transcripts.json) lighting the "," tile — the MIDDLE one — at
  "अल्पविराम" (7.06 s); after it the other two dim and dead, the "," pulses and is the child's (🔊 reads the sentence again); the tap:
  its border green, the kit's correct sound, the comma in the left slot at once and in the right one 0.3 s later
  (data.mark_stagger_ms — the [demo-fig] page's stagger), each box gone 0.45 s after its comma, and 1.2 s after the last one the
  round's gate ("चलिए, साथ में करें!") into G1, as before. Not carried over from T2: its intro line and its 2 s school sound with
  the girl's pop — they are T2's own content and no sound was given for T4 (T3 skips them the same way: data.girl_pop false, no
  pic_sfx). The module (shared with T2 / T3, unchanged for them): data.slots (n .dsc-slot sN, placed by the variant's CSS; one slot
  = the old markup), every slot popping, blinking and fading together, the marks landing in turn; data.sentence.gaps marks the words
  the slots follow (.dsc-gap: the gap's width is CSS); and at its end the next round's "shown" mark is cleared when the next page
  starts a new round — the [demo-fig] page did that so the gate follows T4 EVERY time it ends (the engine opens each round's gate
  once per load; without it the second run of T4 from the dev nav's list went straight to G1 — smoke.py caught it). CSS
  .dsc-v-list: the picture -114,-136 1371x654 (object-fit cover); the sentence centred on 533.5,76 of the padding box and its gaps
  33 px (both measured word by word against the render: every word's width already equal, the gaps first 7 px too wide, the line
  1 px left and 3 px high at the box's own centre); the slots 387 / 537, 70 37x42.606 white; the tiles 386.09 / 613 / 843.818, 329;
  the tile ellipses #FEB564; the girl 132,139 224x336, z-index 1, her ellipse 17,289 190x47 #FEB564. Assets (from the Figma
  connector, downloaded into the scratchpad first): demo3_assets/img_demo3_park.webp (image 264's fill mirrored, q90, 62 KB — placed
  as the frame places it, it matches the render pixel for pixel), img_demo3_girl_basket.webp (image 276's fill, q90, alpha exact, 169
  KB); demo3b_figma_render_1280x720.png = the frame's 1x export. Kept: vo_demo3_full / alp registered and shipped (unplayed now, as
  T3's old clips), img_demo3_fruits (T1B shows it). The [vo-rec] block's T4 hooks (mark_audio, explain_audio, again_audio) are gone,
  as T2's / T3's went. Nothing else in the dist changed: the card's T4 entry + two image entries; app.js the module's slot lines and
  the gate clearing; style.css the .dsc-v-list block (11 lines added, none removed).
- Checked: scene_check.py T4 (new config: no intro and no bubble — open_ms, then all slots and the whole sentence in one frame; both
  slots sampled every frame; the marks in turn; the gate): 40/40 ALL PASS (the slots and the sentence 988 ms after the first frame in one frame; the clip 492 ms after the rise, 0 words off; the blink 316 ms after the clip, 7 s, four fades, both slots identical in every frame; the tiles 350 ms apart with their pops; the "," lit 0.02 s before its cue; dim / pulse 316 / 300 ms; the commas at 0 and 300 ms after the tap, each box gone 450 / 466 ms after its comma; the gate 1202 ms after the last box; every box within 0.34 px of the frame; the sentence's and the three marks' ink centres within 0.5 px of the render; the girl mean 4.24 levels off the render; solid pixel diffs 0.002 %); T3 47/47 ALL PASS and T2 38/38 ALL PASS on the shared module.
  smoke.py 53/53 (the T3 -> T4 step is the scene; T4 runs to its pulsing "," tile, the tap lands the comma in both slots, the gate,
  G1; the dev nav's two T4 runs tap it too). word_sync_check T2 T3 T4 OK (T4: 9 words, the clip 0.5 s after the rise). demo_check.py refuses T4 now (no page uses the
  PUNCT_DEMO demo layout; G1-G3 are pick_check.py's). The slot-interior check samples columns where BOTH the render and the page
  have a dash top and bottom (the dashes' phase differs by design) and takes the render's white span there.
  `../_before_t4_scene/` holds the [t3-look7] dist, build.py, README, scene_check.py, smoke.py, word_sync_check.py and demo_check.py.

Pages 12 G4, 13 P1 and 14 P2: the user's redrawn pictures ([pics-pinki], 2026-11-02)
- Asked: replace the pictures at pages 12 G4, 13 P1 and 14 P2 with the user's three new ones, each at its place; everything
  else unchanged.
- Built: the three PNGs (also in Downloads: "Joyful Girl Flying a Colorful Kite.png" 1447x1087, "Girls Sharing a Storybook in
  the Park.png" and "Joyful Braided Girl in Stationery Shop.png" 1448x1086 — the same scenes, the girl redrawn as the braided
  girl in the pink dress of the other pages) are g4_assets/g4_kite_source.png, p1_assets/p1_book_source.png and
  p2_assets/p2_pencils_source.png (the earlier ones kept as *_v1_2026-10-25, P1's 10-28 pair as *_v2_2026-10-28), framed by
  g4_picture.py as before — P4's grey ring baked into the bitmap at 1058 px high, 1411 wide — into the same
  img_g4_kite_gry.webp / img_p1_book_gry.webp / img_p2_pencils_gry.webp. The kite PNG is a pixel narrower and a pixel taller
  than the others: g4_picture.py's new optional width (`python -I g4_picture.py <source> <out.webp> 1411`) makes it cover the
  same 1411x1058 frame, centred (the trim, about a pixel top and bottom, is under the 15 px ring), so its frame lands exactly
  where it did; P1's and P2's take the unchanged path. Each new bitmap's alpha is the old one's exactly (the frame's shape); the
  ring is within 0-2 levels of #DADADA but for the pixel or two where the lossy webp's blocks meet the picture. build.py gained
  only comments and a docstring line; the built dist differs from before in those three image files (index.html, app.js and
  style.css byte-identical).
- Checked: g4_check.py --page G4 / P1 / P2: 27 / 27 each (each page shows its own picture at its natural 1411 px width, 315
  high from y 146, centred; the pills, the taps and their sounds, the hints, the review and the reveal as before); no page
  errors. `../_before_pics_pinki/` holds build.py, README.md, g4_picture.py, the old sources + framed pictures and the dist's
  copies (its three files and the three pictures).

Page 11 G3: the rope-stretch sound and the eyes to the flowers, then to the child ([g3-rope] / [g3-screen], 2026-11-03)
- Asked: "At Page 11 G3 replace the plant grow sound with this sound effect (floraphonic-stretch-rubber-rope-foley-21-209731.mp3)
  and reduce this sound effect volume by 75%. Also the girl's eyes should look towards the flowers and then towards the screen
  instead of the current animation of the eyes of the girl."
- The sound: the user's file is ONE 33.8 s take of a rope stretching (48 kHz stereo; kept as g3_assets/sfx_g3_rope_source.mp3);
  the growth lasts 1.9 s, so the page plays the take's first 1.875 s — from its first sound (0.205 s in) to the quiet before its
  next creak (2.08 s), the last 0.13 s faded, 5 ms in — as g3_assets/sfx_g3_rope.mp3 (256 kbps, the file's own level: -27.3 LUFS,
  peak -5.2 dBFS; not raised). Of every 1.9 s window of the take, this one's loudness follows the old grow sound's best (r .69,
  80 ms RMS envelopes): the stretch swelling under the rose, creaks under the marigold and the jasmine, the last as the jasmine
  settles. data.grow.sfx_vol .25 (was the old sound at .9). It starts in the growth's first frame and has ended before the
  instruction line. The old sfx_g3_grow.mp3 stays in the dist, unused.
- The eyes: her painted irises sit at the right of her eyes already (towards her finger and the flowers), so the old glance — a
  2 px dip and back to the painting — barely showed and never looked at the child. girl_rig_g3.py now has two poses: the flowers
  (GAZE 4 / 6 bitmap px: a little down and to her left — they lie 7-20 degrees below her eyes; the old 10 down read as the ground)
  and the screen (SCREEN -12 / 0: both irises centred in their openings, eye1 2.6 px right of its centroid, eye2 2.6 px left). In
  page px (x 328/1536): gaze (0.854, 1.281), screen (-2.562, 0). The first glance, 150 ms into the growth: the rig fades in over
  0.15 s with the irises as painted, at the flowers by 0.6 s, held while the plants grow, at the screen by 2.25 s (before the
  instruction line, 2.7 s) and held; every 7 s after it: screen -> flowers (0.15-0.6 s) -> held to 1.8 s -> screen by 2.25 s.
  Between glances she looks at the child (the rig stays on). CSS: dscEyesOn once (both), dscEyesFirst once (both) then
  dscEyesLook from 7 s (infinite, a delay of one cycle); data.girl_look.hold puts .held on her with lookOn — .held is the screen
  pose as static style, so when lookOff takes .look away at the answer (in a rest phase, as before) the eyes stay on the child.
  app.js: one line (lookOn adds .held when look.hold; T3 / T4 have no hold).
- The rig, made ready for the screen pose: (1) an iris reaching the skin or just past it (r_out - r_if down to -1, the lower
  right of both eyes) now counts as touching the outline — those angles had fallen back to the opening's fitted curve 3-6 px
  inside and left a dark blob of iris rim at the lower right (and a notch at eye1's 348 degrees) once the iris moved left;
  (2) the iris's light anti-aliased rim within 1.5 px of the fit goes with the iris and is covered — it had stayed on the white as
  a dotted grey arc (levels 200-240) at the flowers pose (the old glance had it too). The rest composite is still the painting
  (max 3 levels), so the fade-in shows nothing.
- Checked: scene_check.py G3 52/52 (new: the data; the rope sound once at .25 in the growth's first frame, 1.875 s, ended before the
  instruction line, the old sound never; .look + .held 153 ms into the growth; the rig in by 148 ms and on in every later frame;
  the first glance at the flowers 0.6-1.8 s and at the screen 2.25-7.15 s; every later glance (4 before the tap) from the screen to
  the flowers and back; onsets 7.0 s apart; both irises together, inside the poses' box, at most 0.35 px per 60 Hz frame; after
  the tap the eyes stay at the screen to the page's end; the girl at rest = the frame's bitmap — the check pauses her animations at
  0 for the pixel comparison). The baseline before this change had 1 FAIL: the check had never been taught the [g3-grow] sound.
  smoke.py 53/53. Chrome close-ups at 2x (painted / flowers / screen / flowers / screen) in the scratchpad's chrome_eyes/.
  `../_before_g3_rope/` holds the dist's three files, build.py, girl_rig_g3.py, scene_check.py, README.md and the old rig sheets.

Page 15 L1: the letter page's new flow on Figma 792:1257 / 792:1245 / 792:1249 ([l1-fig], 2026-11-03)
- Asked: "remove the whole existing flow of the page and follow the exact flow": 792:1257 full screen with the healing-magic sound
  synced; then the VO ("पिंकी अपने दादा जी को ...") with the mild nostalgia piano; on "दादा जी" 792:1245 full screen and the
  grandfather's memory cloud appearing as now; on "पत्र" the same letter in the cloud with 792:1249 and the "aahaahaha" of the idea
  sound; then the same envelope-opening transition on the tap.
- Asked back (AskUserQuestion): "दादाजी" (0.84 s) and "पत्र" (1.94 s, both read off the clip's waveform; whisper had 0.98 / 1.74) are
  1.1 s apart while the cloud's entrance takes 2.3 s. The user chose "Letter after 1st sentence": the letter, the "aahaha" and
  792:1249 come at the END of the first sentence ("... चाहती है ।" ends at 4.26 s; "लेकिन" at 4.70), so the grandfather is seen ~3 s.
- The frames (get_metadata / download_assets): each is ONE picture larger than the frame — 792:1257 "image 280" at -262,-91
  1563x880, 792:1245 "image 277" at -231,-42 1516x853, 792:1249 "image 278" at -237,-38 1520x856 (cover). The three fills are NEW
  drawings (braided Pinki in a new room with a plant), not the old scene_a/b/c (22-42 levels apart): stored LOSSLESS as
  img_letter_scene_w / _t / _p.webp (1671/1672x941, round trip exact, 1.2-1.26 MB each); the frames' renders kept as
  letter_assets/fig_792-*_render.png (the checks). The three sounds are the page's own already: sfx_letter_magic = the
  healing-magic file's first 4 s (corr .996), bgm_letter_nostalgia = the piano file (corr .999), sfx_letter_idea = the idea file
  less 0.24 s of silence. New: sfx_letter_aha.ogg = the idea file cut 60 ms before its "aahaha" (2.63 s in the user's mp3) to its
  end (0.98 s, vorbis q5) — no seek inside the chime at play time. The zoom's backdrop is rebuilt from 792:1249's render as 610:6's
  was (Gaussian 7.5 px, 90 % over white: the old one's gradient energy fits sigma ~7-7.5): img_letter_blur_p.webp. The old
  scene_a/b/c, img_letter_blur and sfx_letter_idea stay in the dist, out of the card (not preloaded).
- The thought carried onto the new girl: her head's right edge at eye level (792:1245's braid x 737, 792:1249's 717 -> 730) and her
  right eye's height (y 240) against the old girl's (808, 245); her eye spacing 1.12x the old girl's: new = (730, 240) + 1.12 x
  (old - (808, 245)) — the cloud 790.58,-24.76 352.24 (its visible top 17 px inside the frame), the bubbles (737.5,237.5 9),
  (756.2,223.8 17.9), (781.5,202.1 29.1), the envelope icon centred at (967.44, 151.52), 211.68 wide (558:2's 189 x 1.12).
- The flow (LETTER_STORY rewritten up to the tap; the tap and everything after it verbatim): the magic sounds at mount and the
  writing girl comes in on its "playing" (opacity .9 s, a 1.04 -> 1 settle over 1.6 s, from white); the narration 1.2 s later
  (pace.vo_at) with the piano (fading to .2 over 1.2 s: the old .45 less the engine's own -7.4 dB duck of its bed under voice); on
  the narration's OWN clock (currentAudio.currentTime, rAF): at 0.84 s the thinking girl fades in (.65 s), the bubbles at +300 /
  +530 / +760 ms, the cloud's old entrance at +1000 ms; at 4.30 s the pensive girl (.35 s: only her face and hand change — .65 s
  showed both faces) and the "aahaha" clip; 60 ms into it the white cloud fades in OVER the grandfather (.5 s; same alpha, so no
  dip) and he goes from under it 520 ms later, while the letter grows in where it stands (about the box's centre, scale .5 -> a
  touch past -> 1 over .9 s, opacity .45 s); ready (pulse, tappable) once the narration has ended (+300 ms) AND the letter has
  grown. The two [vo-rec] patches that put the old scene after the narration are gone (the module plays it itself). Resting
  opacity 1/255 for the later pictures, the white cloud and the letter's wrapper (decoded with the first frame: [letter-idea]).
- Checked: letter_check.py rewritten for the flow (sections 1-4; 5-7 as before, with the new backdrop in the as-drawn envelope
  check and the 610:6 render comparison informative only — that frame shows the old room): 45/45 on the scratch build (the
  baseline had 41 + 1 FAIL: its page list predated T1B / T1C, fixed): the picture's first frame 139 ms after the magic's start; the
  narration 1191 ms after; "दादाजी" seen at 0.875 s on its clock; bubbles +300 / +533 / +750, the cloud +1000; the pensive girl at
  4.32 s with the "aahaha" in that frame; white + letter 66 ms into the clip, the grandfather off 533 ms later, no dip (cg 1 and
  cloud 1 in all 32 frames between); ready after the narration (11.37 s); 751 frames to ready, max gap 44 ms, mean 16.7; against
  the renders outside the thought: 3.17 / 3.13 / 3.09 of 765; the tap and the opening as before. Contact sheets in the scratchpad
  (l1run/sheet.png, l1mid/mid.png). On the live dist (both changes built): letter_check 45/45, smoke 53/53, scene_check G3 52/52,
  gate_check 13/13, stamp_check 108/108 — gate_check / stamp_check had each 1 FAIL from the same stale 15-page list (T1B / T1C),
  fixed to 17 like letter_check's. `../_before_l1_fig/` holds the dist's three files, build.py, letter_check.py, gate_check.py,
  stamp_check.py, README.md and smoke.py from before.

Page 15 L1: no "aahaha", the grandfather longer, the letter in the narration's last 2 s ([l1-late], 2026-11-03)
- Asked: "remove the aahahaha sound effect and keep the grandpa cloud for a few more seconds and the letter envelope in the cloud
  will appear in the last 2 seconds of the end of the VO."
- vo_letter_intro is 11.37 s; its speech ends at 11.07 s (ffmpeg silencedetect -45 dB: the rest is silence), so pace.letter =
  9070 ms on its clock (was 4300). The letter's moment is otherwise as before — the girl pensive (792:1249: in the user's [l1-fig]
  flow that picture came WITH the letter, so it moves with it), the white cloud over the grandfather, the letter growing in it —
  but now all in the cue's own frame, with no sound: sfx_letter_aha is out of the card, the module's preload and data.sfx, and
  pace.aha_lead is gone (the file stays in the dist, unused). The grandfather cloud now stands whole from ~3 s to 9.07 s on the
  narration's clock (it was gone at 4.3 s). Ready (pulse, tappable) as before: the narration over (+300 ms) and the letter grown.
- Checked: letter_check.py 47/47 (new: the moment = 2 s before the speech's end; pensive + white + letter in one frame at 9.08 s,
  the grandfather off 517 ms later; the grandfather whole in all 364 frames from 3.02 s to 9.08 s; no sound starting from 0.3 s
  before the moment to 1.5 s after, sfx_letter_aha never and not in the card; the page's sounds 5, not 6). The build changes only
  L1 (the card's letter / aha / aha_lead / asset, the module, three CSS comments). `../_before_l1_late/` holds the dist's three
  files, build.py, letter_check.py and README.md from before.

Page 16 L2: the stamp page on Figma 868:3 (the angled table, the bird) and 868:17 / 31 / 44 / 59 / 74 ([stamp-868], 2026-11-03)
- Asked: after L1's transition, L2 first shows 868:3 full screen; the bird comes in from left to right to its place with the
  entrance and sound effect of the girl and boy on the title page of https://mtg2a01l04s01-file6.vercel.app/; its GIF plays synced
  with the instruction VO; on "ठप्पा" both stamps glow at their boundaries with a very slight pulse; when the VO is over the bird
  leaves with the exact opposite animation and the same sound; the camera angle then shifts smoothly into 868:17 keeping the same
  screen; the sentence's VO with the same word highlight as now; the orange box blinks (appear / disappear) for 3 s; the correct
  stamp shows its guide drag; after the child's drop the flow continues as it is — and the same flow for 868:31, 868:44, 868:59,
  868:74 with their layouts. "All the animations should be perfect and smooth"; rest exactly the same.
- The frames (get_metadata + get_design_context + download_assets; build.py's card note [stamp-868] has every number): 868:3 = one
  picture of the card on the wood (the sentence painted into it, in perspective), its postmark at 30 %, the tray and the two
  standing stamps, the bird = a 36-frame GIF fill (60 ms, 2.16 s loop) drawn at 0,451 231x254 over its 50 % #E2771A ellipse.
  868:17..74 = the overhead table: the wood, the card (840x630 at 220,-30) and its postmark at 60 % (none in 868:74), the tray
  (346,524 588x196, 0 4 4 .5), the stamps seen from above (1254 px squares at 105 / 114 px, 0 4 100 4 .1), the sentence in Baloo 2
  ExtraBold (50 / 45 / 50 / 45 / 44 px — the lesson's own 'Story Baloo 2'; laid out in Chrome every row's ink lands on the render's,
  x to the pixel, headlines within 1 px: the scratchpad's text_probe.py), the boxes 90x90 #FD9337, 17 px corners, a 2 px dashed
  rgba(0,0,0,.85) stroke inside with the render's runs (per side 7 of the corner's dash, gap 5, 13, 6, 13, 5 — one dash wraps each
  corner: one SVG dasharray). The rounds' stamps in the frames' order: । ? / । , / । , ? (x3). No title bar (the bird says the
  instruction; the band's chip stays hidden, as on every band-less whole-stage page), no sign-off (868:74 has none).
- Assets: `make_stamp868_assets.py` (here) writes stamp_assets/img_stamp8_* from the Figma fills saved in the scratchpad, plus the
  frames' renders (stamp868_*_render.png, the checks) and stamp868_layout.json (the drawn boxes). 868:3's painted sentence is lifted
  out (a_text: the original pixels, opaque where the paper under them was filled with a smooth fit + the paper's own 0.55-level
  grain; 8x-contrast clean), so the live sentence can take over in the camera move. The bird's sheet: the GIF's 36 frames cut to their
  union box at 1.5x the drawn size, 6 x 6 cells of 330x378 (220x252 drawn: whole-px steps), lossy q90 (1.0 MB; lossless was 3.3 MB,
  q90 differs by 2.6 levels, its alpha exact). The two standing stamps' "ठप्पा" halos are baked (img_stamp8_a_glow_*: the stamp's
  alpha blurred into a gold glow, sigma 4.5 px at .95, under a 1 px bright rim). sfx_stamp_whoosh.ogg = the reference's
  assets/sfx/sfx_whoosh.ogg (0.556 s Opus) byte for byte. The old 565:28.. pictures stay in the dist, out of the card.
- The flow (STAMP_DEMO; data.pace): the angled table under L1's lifting veil; at 400 ms the bird's entrance = the reference's
  PVLanding.intro zoom() (its app.js): from 200 px out to the left, fading in over 15 %, a glide with a 6 px overshoot (cubic-
  bezier(.12,.62,.3,1)), leaning 5 -> 4 -> -3 -> 0 deg with a 2 -> 0 px blur, three white speed lines behind, seven dust puffs
  400·T ms in, T 2.2 = 1.5 s, on the whoosh at .75; the instruction (vo_stamp_intro, the recorded 6.41 s) 200 ms after it, the GIF on
  the clip's own clock (frame = ⌊t / dur x 3 x 36⌋ mod 36: three loops, ending on frame 0, the pose it came in with); "ठप्पा" = 5.14 s
  on the clip (the ठ's burst after the stop's silence 4.96-5.12, read off the waveform; whisper had 4.94) -> pace.thappa 5120: both
  halos fade up behind their stamps and both pulse twice by 4 % about the stamp's base (1.6 s, to the clip's end); 300 ms after the
  clip the exit = the entrance played backwards (WAAPI direction reverse: easing off its place, its overshoot, then out to the left,
  fading; the lines and the dust behind it), its whoosh mirrored too (it ends as the bird is gone); 250 ms later the camera move,
  2 s eased in and out, on the page's own frames: the card's corners glide from 868:3's trapezoid (the paper's edge lines fitted on
  the render: TL 256.76,9.92 TR 1040.76,8.88 BR 1092.25,520 BL 212.71,520) to 868:17's rectangle (260.24..1018 x 20.5..545.5) and
  each table is drawn through the projective map that takes its own card there (homog, matrix3d) — twice: its whole picture by the
  card's edge, its card's inside (clipped halfway to the dashed border) by that border's corners (fitted the same way: 868:3 insets
  its dashes 27 / 12 / 25 / 26 px, 868:17 20 / 19 / 19 / 17 — one map made the borders double mid-move) — the angled one fading
  over the overhead one (15..70 %); the trays and stamps change where they stand (the frames put them in the same spots; each
  standing stamp settles onto its base, its base block's centre ~6 px from the top-view stamp's); the live sentence takes over from
  the painted one in the first 12 % (the two still one) and glides from its ink box (343..869 x 224..279) to its own; then round 1's
  sentence is read (no rise: it is there) with the word light, the box blinks 3 s (stpBoxBlink: opacity 1 -> 0 -> 1, three times),
  .live, the guidance 0.5 s after. Rounds 2-5 as before: the clearing, the round's line, its stamps' pops, its sentence rising in and
  read, its boxes' 3 s blink, no guidance (its line after 7 s idle), the drops, the finale after round 5.
- Seen from above, a stamp is taken and judged by its centre (tips = half its box), lifted to 1.1 in hand / hovering, pressed at
  .96, the drop tolerance 60 px; the printed mark is centred across the box and stands on its row's baseline (the line box's top +
  the half leading + the font's 0.896 em ascent) — a box twice the text's height centred the mark where no typed mark would stand
  (868:74's comma box sits high: centred, the comma would read as an apostrophe).
- Smooth (measured bare in fresh browsers, `l2_jank.py` in the scratchpad: rAF times only, nothing read): the GPU's first blur passes
  (30-100 ms of dropped frames) are paid in the page's first 0.3 s under the veil (the bird's lean-blur run once, unseen); every
  picture is decoded at mount; the bird, its tilt and lines and the four move layers are promoted ahead (will-change); the layers the
  move fades in (the overhead tray and stamps, the live sentence) rest at opacity .005 (painted from the first frame, unseen); the
  glow is a picture's opacity, not an animated drop-shadow filter (that one dropped 2-3 frames as it ended). Cold runs then drop
  frames only in the first 0.35 s (under the veil); the old L2 as a control. Run the timing checks on a quiet machine: a busy
  desktop app (40 % of a core) made 150-4000 ms stalls in single runs that a re-run did not repeat.
- Checked: `python -I -X utf8 stamp_check.py ../HI02H12_L01_S01_dist/index.html out` (rewritten for the new flow, 111 checks): the
  intro (the angled view against 868:3's render, mean 4.3 of 765, the bird landed), the entrance's moves and whoosh, the GIF in every
  frame on the clip's clock (within one frame, all 36 shown, frame 0 at the end), the glow at 5.146 s, the exit (mirrored whoosh), the
  camera move (both tables' card corners and dashed borders on the same quad in every frame, the angled one fading, the sentence's
  hand-over), the overhead view after it against 868:17 (3.8 outside the box), round 1 (no rise, the word light, the box's 3 dips, the
  box against the render 3.9 / the box itself 9.3), the guidance (the ? centre on the box's within 4 px at 1.1), the wrong drops, the
  tap, the press (.96, on the box's centre), the mark across the box's centre and on the baseline, the chime, the confetti; every
  later round's beats, drops and marks, and its box moment against its render (frame < 6; every row's headline within 1 px, its ends
  within 3; every box < 20); the finale; the sounds stopped on leaving; a re-run measuring the frames bare; a mid-way exit with a
  stamp in hand. smoke.py's L2 step now reads the new state (the angled layers and bird gone, the tray and stamps in). A fresh clone
  of github.com/siddharthsharma-ctrl/Ek-aur-Anek was needed (the older scratchpad's copy had been emptied, only its folders left);
  its build is byte-identical outside L2. `../_before_stamp868/` holds the dist's three files, build.py and the checks from before.

Page 16 L2: the finale = the letter page's envelope transition backwards, then Figma 792:1253 with the gold glitter ([stamp-close], 2026-11-04)
- Asked: "after all the sentences are done with the stamps, the same transition screen of the letter envelope will be shown in the reverse
  order, as of closing this envelope, with the exact same paper sound effect as of the envelope opening transition screen, and after the
  envelope is closed this screen (Figma 792:1253) will come, with the exact same letter envelope golden effect as of now but on this
  image; rest exactly the same."
- 792:1253 (get_metadata / get_design_context / download_assets) = one picture: "image 295" at 0,-1 1280x721, its fill 1672x941 (the
  design context's imgImage295 = download_assets' rawImages[0], md5 eb12fc22...; rawImages[1] is a 418 px thumbnail of it) drawn cover:
  Pinki (the braided girl of L1's new frames) at her desk holding up the sealed letter. `make_stamp_close_assets.py` (here) makes, from
  the frame's downloads: img_stamp_final_pinki.webp (the fill, LOSSLESS at its native size, 1.27 MB, round trip exact), the backdrop
  of the closed envelope img_stamp_final_blur.webp (the render blurred as L1's img_letter_blur_p was made from 792:1249's: Gaussian
  7.5 px, 90 % on white — re-derived on that file, mean 0.9), stamp_assets/fig_792-1253_render.png (the checks), and it prints the
  landing numbers below.
- Gone: the old finale's 3 s dissolve into img_stamp_final and its "simple notification" chime (sfx_stamp_final) — out of the card,
  the files left in the dist. Kept as it was: the glitter (the soft gold glow + 16 sparks, its "notification 037" chime at .7, 1.3 s,
  0.7 s to the end screen), now over 792:1253's envelope: its box = the envelope outline's box 753..868 x 123..222 + the old margins
  12 / 14 / 12 / 12 = [741, 109, 139, 125].
- The flow (STAMP_DEMO finale(), from done_at after the last drop as before): the veil (#FDE9A8) falls over the table — this page's
  own .6 s ease-out lift at its start, backwards (ease-in; the class `fall` on the veil itself: on the page's root it re-styled the
  whole page) —; on its transitionend (the moment it really is full; a 1 s fallback) the finale's layer goes in under it: L1's own
  layers and rules (.ltr: 610:6's box at 71,-50 1138x758, the inside, the sheet, the body, the flap, the seal — L1's data.env, the
  same four lossless pictures) built in the state L1's transition ENDS in (classes zoom letter-in paper dive: the box at 5.2x about the
  mouth's centre on the frame's centre, the flap standing at 80 deg, the seal popped, the sheet 35 px up, its ruled lines gone) over
  792:1253's picture under its blurred room. Then L1's transition runs backwards, every step at the moment that mirrors L1's and on
  L1's curve mirrored in time (the .ltr-rev rules: cubic-bezier(a,b,c,d) -> (1-c,1-d,1-a,1-b), keyframes in reverse): L1's moment t
  after its tap comes at R0 + T - t after the full veil (pace.close = L1's pace, copied from L1's card data by build.py, + the lengths
  its CSS gives the veil / sheet / flap / seal / lines / backdrop; T = 3650 = L1's tap to its page change; R0 = close_hold 250 - 50:
  L1's veil was already full its last 50 ms) — at 250 ms the veil lifts (.5 s) as the view pulls back out of the envelope (1.7 s),
  the ruled lines coming back (1.2 s from 0.5 s in); the sheet sinks into the pocket (.9 s, 1400); the flap comes down (1 s, 1650) and
  the seal comes back (.35 s, 2300): closed, as drawn, full screen; then L1's zoom out of the cloud, backwards (1.2 s, 2650): the
  closed envelope shrinks into Pinki's raised hand as the room comes into focus (the blur's .9 s, ending with the landing at 3850):
  the box about the drawing's envelope's centre (592.47, 393.24 box px) carried straight onto the picture's envelope's centre
  (810.54, 172.47), turned -7.04 deg and scaled .12072 — layout.hand, from both envelopes' outlines fitted (a similarity on the four
  corners): the hearts land 0.46 px apart, the corners within 4 px (the two drawings' proportions differ, 1.66 / 1.50) —, the
  drawing's envelope dissolving into the picture's own as it lands (its box's opacity, 250 ms from 100 ms before); at 4250 the
  glitter; at 6250 the end screen. The finale: ~0.62 s of fall + 6.25 s (the old one 5.4 s).
- The sound: L1's paper crackle (sfx_letter_paper, its own file, at L1's .7). A sound cannot run backwards: it starts 420 ms into the
  flap's fall (pace.close_paper_at; 2070), so its burst (0.1-0.35 s into the clip) lands on the flap's fastest fall and the seal
  coming back. L1's tap pop is not replayed (it was the tap's); no other sound is added.
- Smoothness (bare rAF times, fresh browsers, variants interleaved: the scratchpad's jank_close.py): built as the veil began to fall,
  the layer's first paint (six large pictures, the box at 5.2x) cost 50-84 ms frames on the fall's first beats — built under the full
  veil those frames fall in its hold, unseen; a layer first made on its own beat (the seal's pop, the landing's dissolve) came with a
  50-67 ms frame — every part the finale moves later is a layer from the start (will-change on the box, the backdrop, the seal, the
  sheet and its lines). The layer goes in on the veil's transitionend, not on a timer: a transition starts in the frame that resolves
  its class change (30+ ms after the change on a busy frame), and a 600 ms timer showed the sheet through a veil still at 95 % for two
  frames. What is left seen: 33 ms frames in the finale's first ~0.3 s while the last round's confetti (the kit's 100 3-D pieces,
  unchanged) is still falling, and the glitter's first frame (up to 50 ms: the [stamp-final] effect unchanged, the old finale paid it
  too). L1's own opening, measured alongside: 50-67 ms at its tap, 33 ms at its flap.
- Checked: `python -I -X utf8 stamp_close_check.py ../HI02H12_L01_S01_dist/index.html out [--quick]` (new; 31 checks, ALL PASS with all
  five rounds played by drag and with --quick). L1's opening is traced first and the finale judged AGAINST IT, each property frame by
  frame on the document timeline from its own animation's start (Animation.startTime — the class-change moments lag it by 0-50 ms here,
  120-220 ms at L2's busy mount): the veil's lift = L1's veil coming down, the pull-back = L1's dive (scale 5.2 -> 1), the ruled lines,
  the sheet's sink, the flap (80 -> 0 deg), the seal (opacity and its 1.18 overshoot), the shrink (L1's zoom, normalised), the room's
  focus, the veil's fall = this page's own lift — every frame on L1's curve read backwards (worst 0.0004); every beat within 30 ms
  of its mirrored moment; the layer in on the fall's end (within 25 ms); the dived state as the veil lifts (5.2x, the mouth on the
  frame's centre within 1.5 px); closed as L1's zoom left it; the shrink's centre on a straight line (0.005 px); landed: centre 0.0 px,
  heart 0.51, corners 3.6 / 2.4, scale .12072, -7.04 deg; the dissolve only fading, 250 ms; the glitter's 16 sparks + glow on its box
  400 ms after the landing; the crackle once at .7 (420 ms into the fall), the chime once, no dissolve chime or tap pop; the old picture
  and chime never fetched; the hand-over 6250 ms after the full veil (within 60). Frozen through DevTools (Animation.setPlaybackRate 0,
  in runs of their own): the closed envelope IS the drawing as drawn (flat parts mean 3.05 of 765, 0 px over 40; the blurred room
  1.15) and the landed screen IS Figma 792:1253 (against its render: mean 3.0 over the frame, 2.55 over the envelope's box); the sheet
  fills 95-98 % of the screen at L1's 3.0 s moment mirrored; leaving mid-finale (to P2, the crackle sounding) clean; smooth as above.
  stamp_check.py's section 9 rewritten for the finale (its moment, the layer under the full veil, the steps' order, the sounds, the
  glitter, the landed screen against the render mean 3.11, the hand-over; its own-sounds count 24: the crackle and the glitter's chime
  in place of the two chimes) 111/111; smoke.py's L2 finale step (the envelope landed in her hand, 792:1253's picture at its native
  1672 px) 53/53; letter_check.py 47/47 (L1 untouched); gate_check.py 13/13. The build changes only L2 (its card data and asset rows,
  the finale's code, the finale's CSS); built into a scratch copy first, the live dist then built in place byte-identical to it.
- `../_before_stamp_close/` holds the dist's three files, build.py, stamp_check.py, smoke.py, gate_check.py, letter_check.py and
  README.md from before.

Page 15 L1: the room stays; the grandfather's picture leaves the SAME cloud, clean white, then the letter ([l1-cloud] / [l1-clean], 2026-11-04)
- Asked ([l1-cloud]): "when the image of the grandfather's cloud comes, after that the whole image should not change: the grandfather
  inside that cloud should disappear and the letter envelope should come in the same cloud, instead of changing the whole image into a
  new one and then appearing a new cloud with a letter envelope; keep the whole functionality exactly the same in this page." Then
  ([l1-clean], on the first take): "why is the cloud from which the grandfather disappeared not fully clean white before the letter
  envelope appeared in it? it seems that the letter envelope appeared on the grandpa's image. Fix this."
- Was ([l1-fig] / [l1-late]): at the letter's moment (9.07 s on the narration's clock) the picture of 792:1249 (the girl pensive — a
  different drawing of the room: the window, the plant, her pose) faded in over 792:1245, and a plain white cloud of the same outline
  (img_letter_cloud_white, its rim white too) came over the grandfather's cloud, his picture switched off under it 520 ms later, as the
  letter grew in it — in that same frame. The first take ([l1-cloud], in ../_before_l1_clean/) kept the room but painted out only the
  grandfather (his pastel glow, hearts and bushes stayed: "not clean white") and still started the letter in the very frame he began
  to fade (0.5 s), so the letter grew over him.
- Now: the room stays 792:1245 (the girl thinking) to the end — the pensive picture is off the page. At the letter's moment (9.07 s,
  as before) the grandfather's whole picture fades out of the same cloud (.5 s): img_letter_cloud_clean (make_letter_cloud_clean.py) is
  a PATCH of the cloud's own mist white (252,251,252: the median of the outer 8 px of its opaque body) over the whole of that body
  (alpha >= 250 — the grandfather, his glow, the hearts, the bushes), its alpha ramping 1 -> 0 over the cloud's alpha 250 -> 240 and 0 on
  the soft pink rim itself (measured free of the picture's colours), laid over the grandfather's cloud in the same box. So the cloud
  keeps its outline and rim (the rim never doubles: the patch is 0 there) and is left clean white; the grandfather's layer stays at 1
  under it (nothing swapped). Once it is clean, pace.env_after (700 ms) after the moment, the letter grows in it (the same .9 s growth,
  the same pulse, tap, zoom, opening, dive, veil, sounds); the page is still ready (pulsing, tappable) only when the narration has ended
  (+300 ms), at the same time as before. The zoom's backdrop is that room blurred: img_letter_blur_t, from Figma 792:1245's render by
  blur_p's recipe (Gaussian 7.5 px, 90 % over white; the recipe re-makes blur_p within WebP noise, mean 0.8 / 765). Re-make both:
  `python -I -X utf8 make_letter_cloud_clean.py [--debug <dir>]`.
- Code: the card (scenes w / t only, blur = img_letter_blur_t, cloud_clean in place of cloud_white, pace: no "white", env_after 700),
  the module (the scenes it builds = those the card names; the .ltr-cc layer; the letter's cue adds .clean, then .letter-in env_after
  later, no p-in / white / white2), the CSS (.ltr-scene.t alone; .ltr-cloud .ltr-cc / .clean in place of .ltr-cw / .white / .white2),
  LETTER_IMGS; img_letter_scene_p, img_letter_blur_p, img_letter_cloud_white (and the first take's img_letter_cloud_empty) are out of
  the dist (the first three kept in letter_assets/). L2's finale reuses L1's envelope CSS but none of these rules (its layer has no
  scene and no cloud): untouched.

Page 16 L2: the later rounds open without their instruction; it comes after 7 s idle ([l2-quiet], 2026-11-04)
- Asked: "after the first sentence is over, from the second sentence till the last sentence the instruction VO should not come in
  the beginning, but the instruction VO should come in the case of 7 seconds of inactivity from the user end."
- Was ([vo-rec]): each later round (2-5) opened with its own instruction (rounds[i].intro_audio: vo_stamp_intro, vo_g1_intro,
  vo_stamp4_intro, vo_stamp4_intro) and its stamps popped in 0.5 s after it; in those rounds (no guidance glide, [stamp-remind]) the
  idle reminder already said that same line after 7 s without a touch.
- Now: data.intro_on_idle — roundIntro skips the line, so a later round's stamps pop in the moment it is set (then its sentence, its
  boxes' blink, as before); the round's own line is said only by the idle reminder: 7 s after its boxes appear without a touch, and
  again after every further 7 s (never over a clip or with a stamp in hand). Round 1 (the bird's instruction at the page's start, its
  guidance glide on idle) is unchanged; the wrong-drop ladder (hint 2 / hint 3) and the praise unchanged.
- Code: one condition in the [vo-rec] roundIntro patch (`&& !d.intro_on_idle`) and SL["L2"]["data"]["intro_on_idle"] = True.
- Checked: letter_check.py ([l1-cloud] / [l1-clean]: the card, no pensive picture / white cloud ever, the cloud clean white
  0.45 s after the moment with the grandfather's layer, the cloud and the room at 1 in every frame, the letter's first frame 700 ms after
  the moment and 250 ms after the white is whole, unseen until then; the rim identical to the grandfather shot's, mean 2.2 / 765; the
  body off the envelope exactly the cloud's white, mean 0.0; the room still 792:1245; the zoom over img_letter_blur_t) 51/51 ALL PASS;
  stamp_check.py (its later-round opening check flipped: no line, the stamps pop in at once — 0-44 ms after the round is set — and the
  round's own line once, 7.0 s after its boxes appear) 111/111 ALL PASS; smoke.py 53/53; gate_check.py 13/13 ALL PASS. stamp_close_check.py
  (L2's finale, untouched) is timing-flaky on this machine: interleaved A/B with both builds in Temp (--quick), the pre-change build
  failed all its runs (setTimeout jitter 40 ms vs its 30 ms tolerance, 67-100 ms frame gaps), the new build passed 31/31 once.
  `../_before_l1_clean/` holds the [l1-cloud] dist, build.py, letter_check.py, stamp_check.py, make_letter_cloud_empty.py and its patch;
  `../_before_l1_cloud/` holds the dist's three files, build.py, README.md, letter_check.py, stamp_check.py, stamp_close_check.py,
  smoke.py and gate_check.py from before.

The second recorded VO batch in its places ([vo-rec2], 2026-11-05)
- Asked: "I have added the folder (voiceovers) which contains all the new VOs so now implement all these VOs to their respective
  places and it must be sync." The folder now holds 74 new wavs (24 kHz mono, dated 2026-11-05) = the 74 rows of the regenerated
  VO manifest (every clip the build plays), each named by its Audio ID, over the first batch's files (13 first-batch files that
  the new batch does not replace are still in the folder). Loudness -14.6..-20.5 LUFS, within 3.5 dB of the clips they replace:
  applied as recorded (no gain), like the first batch.
- Heard (faster-whisper small, as vo_rec.py): 73 of 74 are their manifest line (whisper's spelling aside). vo_g1_intro.wav is NOT:
  it says "वाह! क्या बात है!" (2.56 s; heard with and without the script as whisper's prompt) where the line is "यह वाक्य सुनकर
  देखिए और वाक्य में सही जगह पर विराम चिह्न लगाइए ।" — mislabeled; NOT copied into vo_rec/, the first batch's take of the line stays
  (G1-G3's instruction, L2 round 3's idle line): re-record it. Noted, not changed: P2's option 2 (no commas) is read with the
  same ~0.45 s pauses after लाल / नीली as option 1 (dandas); option 3 (commas) has shorter ones (~0.3 s) — the first batch read
  them the same way.
- Pipeline: the 73 wavs copied into vo_rec/ (cp -p, dates kept), the first batch's 1-4.wav / vo_story_s1.wav out of it (their
  roles — T0's four beats, T0B's two contrast sentences and the moral — are files of their own now), the new transcripts merged
  into vo_rec/transcripts.json; `python -I -X utf8 vo_rec.py` then build.py. vo_rec.py ([vo-rec2] in its docstring): RENAME / TRIM /
  the sent4 split idle (vo_stamp_sent5 is its own file); SKIP keeps only vo_g1_hint3; G1's sentence (now पिंकी) and the [recap-eg]
  examples applied (the recap_vo.py placeholders gone); T2's explanation and G1's sentence synced lines; KEPT_FIRST records
  vo_g1_intro; a clip the new manifest does not list keeps its last text (PREV_TEXTS). Two sync fixes in the alignment: every said
  word starts where its sound does — whisper puts a word's start inside the pause before it (the first word at 0.00 over every
  take's ~0.27 s of room tone; T1C's "तुम्हारा" at 1.22 s while the clip is quiet 0.87-1.50 s; G4's "पतंग" 0.47 s early, round 5's
  "आपकी" 0.47 s), so a start inside a quiet run (below -35 dB of the peak for >= 60 ms) moves to the run's end (267 starts moved;
  the first batch's lines had the same lead — they are re-aligned too); a bare mark keeps its time (it lights in the pause, by
  design); and said words left within 40 ms of each other by a joined word (round 2's "माने" for "माँ ने") share the span to the
  next word by their letters (a word with nothing free in front starts at the voice, never in the room tone); and an unspoken
  closing mark ("है ?" with no "?" heard) lights where the voice ends, not at whisper's end for the last word (T1C's "है" had
  been lit 30 ms: 2.62-2.65 with the voice running to 2.745; now "?" at 2.75).
- Everything timed on a clip re-read off the new recordings (derived.json "cues" / "gate_cue_ms" / "cel_bits", the onsets in
  "onsets"): onset() = whisper's start of the word moved to the end of the nearest quiet run (a pause or a stop's closure, below
  -30 dB of the peak for >= 30 ms) — it gives the hand-read values on the first batch's takes (L2 "ठप्पा" 5.14 s, L1 "दादाजी"
  0.84 s); speech_end() = ffmpeg silencedetect -45 dB (11.072 s on the first batch's L1 take, as [l1-late] measured):
  T0B: the explanation's "पहले" / "जबकि" 0.74 / 5.58 s, the moral's "विराम" 3.56 s (were 0.68 / 5.28 / 4.2);
  T2 / T3 / T4: the explanations' cue words from their words (T2 2.98 s, T3 / T4 from transcripts.json; T4's index 22 -> 24: whisper
  writes two dandas for its pauses);
  L1: pace.dada 860 (was 840), pace.letter = speech end 10.638 - 2 s = 8638 (was 9070);
  L2: pace.thappa 4250 (was 5120), pace.intro_ms 5480 (was 6407) — the GIF still loops three times over the clip, so it runs
  1.18x its own speed (was 1.01x);
  the gates: the user's recordings now play (vo_pt_tutorial / guided / practice are in the batch) in place of the reference's
  clips ([gate-ref-vo] copied those over every build — now only for a gate line with no recording), GATE_CAPTION_AT_MS 3570 / 3840 /
  1255 (the onsets of "चलिए" / "चलिए" / "अब"; the reference's clips: 3660 / 3940 / 1120); bird, lift, wipe, scrim, blur, hold untouched;
  the celebration: the user's vo_well_done (3.84 s) in place of the reference's ([cel-vo]), its beak bits by the [dun-chrome]
  detector (153 x 25 ms; the detector reproduces dun_assets/cel_bits.json bit for bit at 48 kHz) — the reference's clip + bits stay
  in dun_assets/ and are used again if the recording is ever taken out of vo_rec/.
- Built: index.html (the card's word times, cues, texts, end_anim.bits), app.js (the GATE_CAPTION_AT_MS line only), style.css
  identical. Registry texts now the regenerated manifest's (vo_landing "स्विफ़्टी", L1 "बातें", round 3 "हैं", sent4 / sent5 each
  its own half of the letter, "अंत में"). No played clip is TTS any more; 76 played clips, 82 recordings applied — the first batch's
  still in use: vo_g1_intro (above) and the registered-but-unspoken vo_g2_hint3 / vo_g3_hint3 (+ the unplayed demo extras).
  Audit (scratchpad audit_clips.py): every recording's built clip decoded against its wav (length within 60 ms, correlation > .98)
  and byte-identical to its *_assets copy — 82/82.
- Checks updated: gate_check.py / smoke.py read the caption cues from vo_rec/derived.json, letter_check.py its SPEECH_END.
  letter_check's two stand / tappable thresholds follow the clip (pace.letter - 3.2 s; the clip's length) instead of the 11.37 s
  take's numbers; gate_check expects the recorded vo_pt_practice's length; scene_check counts only its own page's tile pops (a slow
  poll had read the log after T3's first tile).
- Checked (final build): story 75/75, relisten 42/42, recap T1 44/44 / T1B 44/44 / T1C 43/43, scene T2 37/37 / T3 47/47 (one later
  run 46: a dropped frame in the glance) / T4 52/52 / G1 42/42 / G2 43/43 / G3 52/52, g4 G4 / P1 / P2 27/27 each, letter 51/51,
  stamp 111/111, gate 13/13, title 24/24, smoke 53/53; word_sync_check: all 15 lines of T0-G3 OK (no persisting mismatch, nothing
  lit without its clip); its five L2 rounds read BAD only because a round mounted first comes in through the [stamp-868] camera
  move with its sentence already on the card (no rise) — the pre-change build reads BAD the same way, and their highlights have no
  persisting mismatch. Runs made while the machine was loaded failed mount-time windows (first frame 0.9-1.3 s late) on T3 / T4 /
  recap / stamp / letter; each passed alone (T1B's sign timing also passes on the pre-change build). Run checks one at a time.
- `../_before_vo_rec2/` holds the dist's three files, build.py, vo_rec.py, README.md, every check script, every *_assets/*.words.json
  (words/), the replaced *_assets clips (assets_ogg/) and dist clips (Audio/), and the first batch's vo_rec/ (wavs, transcripts, derived).

The third recorded VO batch in its places ([vo-rec3], 2026-11-10)
- Asked: "I have added the folder [voiceovers_batch (32)] which contains all the new VOs so now implement all these VOs to their
  respective places and it must be sync" (the [vo-rec] / [vo-rec2] words). The folder (= ~/Downloads/voiceovers_batch (32).zip, in the
  dist folder as `voiceovers_batch (32)/voiceovers/`; the old `voiceovers/` folder was deleted by the user) holds 73 wavs, 24 kHz mono:
  70 of the 79 rows of the deck-first VO manifest of 2026-11-09 — all but the nine option read-outs of G4 / P1 / P2, which keep their
  second-batch takes — plus three oddly named files. Loudness -15.1..-21.6 LUFS, like the earlier batches: applied as recorded.
- The odd names: the zip's entries are stamped 05:34 except vo_landing.wav (10:33, replaced in place) and three files appended at its
  END: "vo_stamp3_intro .wav" (10:59), "vo_stamp3_intro  (1).wav" (11:00, byte-identical) and "vo_stamp3_hint2 .wav" (11:03) — later
  re-takes of those two lines whose names took a stray space. The re-takes are used (copied as vo_stamp3_intro.wav / vo_stamp3_hint2.wav);
  the batch's 05:34 takes of the two lines are not (both say the line too).
- Heard (faster-whisper small, prompted with the script as vo_rec.py does; 4 shards ~10 min; scratchpad hear3.py / cmp3.py): every file
  says its manifest line (whisper's spelling aside) except — checked again without the prompt —
  vo_demo2_explain (T3): "यह एक प्रश्न है, प्रश्न के अंत में प्रश्नवाचक चिह्न ..." where the script says "सवाल";
  vo_recap_prashn_when (T1C): "प्रश्न पूछने पर प्रश्नवाचक चिह्न ..." where the script says "सवाल";
  vo_g1_intro adds "और" ("वाक्य सुनिए और सही जगह पर ..."); vo_stamp1_hint3 drops "एक" ("यह प्रश्न है"). All four are said, not shown:
  applied, their registry texts = what is said (vo_rec.py SPOKEN). vo_g1_intro is the right line this time: KEPT_FIRST is empty.
  The recap's three "when" lines are the deck's full sentences now (3.8 / 6.8 / 4.2 s; were the short "बात पूरी होने पर" forms) — said,
  not shown, so they only lengthen T1 / T1B / T1C's spoken sequence.
- Pipeline: scratchpad merge3.py copied the 70 into vo_rec/ (dates kept) and merged their transcripts into vo_rec/transcripts.json;
  `python -I -X utf8 vo_rec.py`, then build.py. 89 recordings applied (70 new + the nine option takes + the registered-but-unplayed
  extras of the earlier batches: vo_recap_lead, vo_pick_hint1, vo_g2/g3_hint3, the demo conclude/full/again lines).
- The deck's lines the build had no place for (new in the 2026-11-09 manifest) now have theirs:
  G1-G3: hint 3 "यह सही चिह्न है, इसपर टैप कीजिए ।" (vo_build_hint3, data.hint3_audio on all three) is SAID with the hand at the 3rd wrong
  tap, 0.5 s after the wiggle as hints 1 / 2, as feedback (no tile answers while it speaks); after it nothing speaks, as [hand-quiet];
  G4 / P1 / P2: their own hint 1 (try_again: vo_g4_hint1, vo_p1_hint1, vo_p2_hint1 — P1 / P2 shared vo_pick_hint1 before) and hint 2
  (audio.hint2: vo_g4_hint2 / vo_p1_hint2 / vo_p2_hint2) — the 2nd wrong pill says hint 2 in place of reading the three pills out (the
  old deck's hint 2 was that production note; SENT_PICK keeps the read-out for a page with no hint 2); hint 3 + the hand unchanged;
  L2 round 3: its own line vo_stamp3_intro ("यह वाक्य सुनकर देखिए ...", the 7 s idle line since [l2-quiet]); was vo_g1_intro, whose words
  G1-G3 now say differently;
  T1: NO lead line — the deck removed "आपने देखा, वाक्य में विराम चिह्न कहीं गलत हो तो ..." (vo_recap_lead), the batch has none; T1 opens
  with its intro line (the clip stays registered, unplayed; one line in build.py brings it back).
- Sync: every synced line's word times re-derived from the new takes (T0's beats, T0B's sentences, the recap names / examples, T2-T4's
  sentences, G1-G3's sentences, L2's five rounds; the nine option lines unchanged). Cues re-read, now ALL at the cue word's sound onset
  (onset(): whisper's start moved to the end of the nearest quiet run):
  T0B: "पहले" 0.915 s / "जबकि" 6.19 / the moral's "विराम" 3.035 (were whisper's starts 0.84 / 6.18 / 3.14 — "पहले"'s sat in the pause
  0.78-0.92 before it); T3: the "?" tile at the LAST "प्रश्न…" word, 3.645 s (whisper 3.40, inside the pause 3.40-3.62: the word sounds
  from 3.65 — whisper writes "प्रश्न वाचक" as two words in this take, so build.py finds the last "प्रश्न…" word instead of asserting
  whisper's exact text); T4: the "," tile at "अल्पविराम" 7.105 s; T2: "पूर्णविराम" from its words.json (3.07 s);
  L1: pace.dada 875 (was 860), pace.letter = speech end 9.665 - 2 s = 7665 (was 8638); L2: pace.thappa 3810 (was 4250), pace.intro_ms
  4880 (was 5480); the gates: GATE_CAPTION_AT_MS 3725 / 3885 / 1220 (were 3570 / 3840 / 1255); the celebration's beak bits re-detected
  (153 x 25 ms, the clip 3.84 s).
- Built: index.html (the card: 7 new clips registered + their texts, registry texts now the 11-09 manifest's — L1's narration, round 2's
  hints, the recap "when" lines —, word times, cues, the data hooks above), app.js (three edits: the scene pick's hint 3 line, the sentence
  pick's hint 2 line, the gate cues), style.css identical. The unchanged build reproduced the pre-change dist byte for byte first (the
  Ek-aur-Anek clone in this session's scratchpad, 677222f — both older scratchpad clones had lost their HTML to a temp cleanup).
  The pages now play exactly the manifest's 79 ids (75 named by the slides + vo_landing + the three gate lines).
  Audit (scratchpad audit3.py): every applied recording's built clip decoded against its wav — 89/89 (length within 60 ms, corr > .998),
  *_assets copies byte-identical.
- T3's / T4's explanation data (text_hi, word_times, cue_word) are on the registry text's own words now: vo_rec.py aligns them like the
  synced lines (derived.json "explain"; whisper splits this take's words differently — "अंतमी प्रश्न वाचक" — and hears an extra "।" in
  T4's), build.py takes the cue index from that text ("प्रश्नवाचक" 8, "अल्पविराम" 23) and its time from the onset cue (3.645 / 7.105 s).
- Checks updated: recap_check (T1: no lead line, the intro first), scene_check (G1-G3: hint3_audio vo_build_hint3, and the third wrong
  tap says it once 0.35-1 s after the tap), g4_check (the 2nd wrong pill: the page's hint 2 line, the pill dead until it ends, no pill
  read out). stamp_check reads each round's line from the data. Two check bugs the new takes exposed: relisten_check crashed on a frame
  sampled before GOTO mounted T0B (no sentences: dropped, as recap_check does); letter_check wanted > 300 frames of the grandfather's
  stand — a fixed count from the longer takes (this take's stand is 4.65 s = 279 frames at 60 fps) — now >= 50 per second of the stand.
- Checked (final build, one at a time): story 74/75, relisten 43/43, recap T1 45/45 / T1B 45/45 / T1C 44/44 (its picture-curve check
  flaked once, then passed), scene T2 38/38 / T3 48/48 / T4 53/53 / G1 44/44 / G2 45/45 / G3 54/54, g4 G4 / P1 / P2 26/26 each,
  letter 52/52, stamp 112/112, gate 14/14, title 25/25, smoke 53/53; word_sync_check: all 16 lines of T0-G3 OK (no persisting mismatch),
  the five L2 rounds BAD only for the documented reason (a round mounted first has no rise). story's one FAIL = "no failed requests":
  Chrome aborts the 7.7 MB standard_background_music_2.mp3 load in that check's run — the PRE-CHANGE build (a temp copy with the old
  three files + clips) fails it identically (74 + the same request), so it is not this change.
- `../_before_vo_rec3/` holds the dist's three files, every tool script + README (tools/), every *_assets/*.words.json (words/), every
  *_assets/*.ogg (assets_ogg/), the dist's vo_*.ogg (Audio/) and the second batch's vo_rec/ (wavs, transcripts, derived).

T2-T4's blink twice, G1-G3's hint 2 lighting the signs, one wiggle on G4 / P1 / P2 ([blink-2], [hint2-lit], [wiggle-1], 2026-11-10)
- Asked: "1. At Pages 6 T2, 7 T3 and 8 T4 ... reduce the duration of the empty blank box blinking animation in the sentence to only 2
  time appear and disappear and after this no more appearing and disappearing animation of the blank box and then the VO should continue
  with the exact same flow. 2. At Pages 9 G1, 10 G2 and 11 G3 ... when the user attempts the wrong option for the second time then the
  VO about every sign comes but when each sign's VO plays then that sign in the options should get highlighted with the exact same
  orange shade and the pop highlight and hold animation of the options synced with the VOs for each option when its VO plays. 3. At
  Pages 12 G4, 13 P1 and 14 P2 when the user attempts any wrong option then the wiggle animation of that option should come only once
  instead of two time ... Rest keep everything exactly the same."
- [blink-2] T2 / T3 / T4: data.blink_ms 7000 -> 3500 with the same slow 1.75 s cycle (blink_cycle_ms) = TWO fades of the whole box
  (gone, back, gone, back: the module rounds blink_ms / cycle), then the box stays seen in its plain look; the explanation follows 0.3 s
  after the blink as before (stage 5, unchanged), so on these pages it now starts 3.5 s earlier; the tiles' pops (as the blink starts),
  T3's glance and T4's basket look (from the first tile, every 7 s) are untouched. G1-G3 keep their 7 s blink (not asked).
- [hint2-lit] G1 / G2 / G3: the 2nd wrong tap's hint 2 (vo_build_hint2, "वाक्य पूरा होने पर पूर्णविराम, वाक्य में रुकने पर अल्प विराम और
  प्रश्न पूछने पर प्रश्नवाचक चिह्न लगाते हैं ।") lights each sign's tile as it names it, in T2-T4's lit look — the tile's .lit: the mark the
  words' orange #E86A00 with its p2WordPop pop, the face's 3px #E86A00 border and its glow rgba(232,106,0,.45) 5px, eased in / out by
  the face's own .25 s transitions — and holds it until the line goes on to the next sign's part; one tile at a time:
  "।" from "पूर्णविराम" (2.075 s on the clip) to the second "वाक्य" (3.345), "," from "अल्प" (4.82) to "और" (6.11), "?" from "प्रश्नवाचक"
  (7.65) to the line's end (9.64). The moments are the words' SOUND onsets (vo_rec.py onset(); whisper's starts 1.92 / 3.12 / 4.66 /
  5.82 / 7.42 sit in the breath before each word — checked on the waveform: each onset is the voice's first loud window), kept in
  derived.json cues.build_hint2_s and put on the three pages as data.hint2_signs by build.py. The module (PUNCT_SCENE's pick, signLights)
  reads the clip's own clock every frame (+40 ms, as cueOn), so a line that ends, stops or is replaced takes its light with it; the
  right tap also drops any light. Hint 1, hint 3 (+ the hand), the taps' hold while a line speaks ([tap-lock]) are as before.
  Read as: highlighted while its part of the line is spoken from its name on (the T2-T4 explanation lights its tile AT the mark's
  name, the precedent the user asked to match); one at a time, so the "।" is not still lit while the line explains the comma.
- [wiggle-1] G4 / P1 / P2 (SENT_PICK): a wrong pill shook TWICE, measured (scratchpad wig_probe.py, every frame): the engine's
  wgNo (.wg-wrong, 0.4 s, with the buzz) and then — when .wg-wrong left at 640 ms — the engine's older buzzShake .4s on the "crossed"
  class the pill wears until its line ends (.wg-wrong's animation is !important; once it left, crossed's took over). The sentence
  picks' crossed pill no longer animates (style.css: `.stage.sent-page .opt-grid.sent-opts .opt-cell.crossed{animation:none}`), so
  the one wiggle is wgNo, in the tap's frame with the buzz, on every wrong tap (1st, 2nd and 3rd). CSS only.
- vo_rec.py --cues-only (new): every step but the re-encode, so the cue could be derived without making all 89 clips new files (the
  Ogg muxer's random stream serial); checked: every clip and words.json byte-identical after it, derived.json differing only in the new
  cue and its onsets.
- Built: index.html (T2-T4 blink_ms 3500; G1-G3 data.hint2_signs), app.js (signLights + its call on hint 2, "lit" dropped at the right
  tap; comments), style.css (the [wiggle-1] rule; a comment). Nothing else differs (diffed against ../_before_blink2/).
- Checks updated: scene_check (T2-T4: blink_ms 3500 — its fades / troughs / look checks follow the data; the look check's frame floor is
  the window's at 50 fps instead of the 7 s blink's 200; G1-G3: no tile lit before the answer EXCEPT hint 2's lights, and two new checks
  — every frame of hint 2 has the right tile lit, one at a time, each on / off within -0.06/+0.12 s of its cue, none after the line; and
  the lit look and the pop); g4_check (every wrong tap: wgNo alone on the tapped pill, moving only in its first 0.45 s, still to 0.95 s).
- Checked (one at a time): scene T2 38/38 / T3 48/48 / T4 53/53 (two fades over 3.5 s, troughs 1750 ms apart, the explanation 0.3 s
  after; T3's glance and T4's look still repeat before the tap) / G1 46/46 / G2 47/47 / G3 56/56 (each tile lit 8-20 ms before its cue
  — the module's 40 ms lead — and plain within ~11 ms of its off, never two, the look exactly T2-T4's, the mark's pop to 1.099; the
  picks' blink still 7 s = four fades), g4 G4 / P1 / P2 27/27 each (every wrong tap: wgNo alone, the pill moving 16-369 ms after the
  tap, then still), smoke 53/53.
- `../_before_blink2/` holds the dist's three files, build.py, vo_rec.py, scene_check.py, g4_check.py, README.md (tools/) and
  vo_rec/derived.json.

L2's stamp thud 40 % softer, its empty boxes smaller ([stamp-box], 2026-11-10)
- Asked: "In this file at page 16 L2 make the following changes: 1. Reduce the stamp thumping sound by 40%. 2. Reduce the size of the
  rounded square orange empty box in all the sentences of page 16 L2 such that when the correct stamp is placed there and when the empty
  orange box disappears then the space between the sentence and the correct symbol filled may get reduced by little bit and there must
  not be that much gap between the sentence and the correct symbol. ... Rest keep everything exactly the same in this file."
- The thud (sfx_stamp_press, the press of a right drop) plays at data.pace.thud_vol .54 — 40 % below the .9 it played at (the module
  reads pace.thud_vol, .9 without it). The file is untouched.
- Every box (all five rounds, nine boxes) is 60x60 with 11 px corners (were the frames' 90x90, 17 px — the corners scaled 60/90); its
  2 px dashes drawn as the frames draw theirs, one 13 px dash a side between the corner-wrapping ones (layout.box_dash from build.py's
  _dash8; the 90 box had two). Each box keeps its frame's LEFT EDGE (its gap after the word before it: 4-14 px, as drawn) and its
  vertical centre, so the printed mark — still on the box's centre and its row's baseline — lands 15 px nearer the word: the gap from
  the word's ink to the mark's ink is now 23-39 px (was 38-54). The two boxes BETWEEN words (868:31's "खिलौने [ ] पेन", 868:74's
  "आम [ ] केले") also have their room in the row 30 px narrower (sent.gap 90 -> 60, 97 -> 67), so the word after the comma comes 15 px
  nearer too: those rows re-centre (each end 15 px in), the box moves 15 px right with them, its gaps to both words kept (4 / 3 px,
  7 / 6 px). Drops are judged as before (the stamp's centre within 60 px of the box's centre); the stamp presses on the box's centre.
- Measured (scratchpad measure_gaps.py: each round mounted first, its sentence alone, ink columns over the row's line box): word ->
  box gaps identical to the old build's to 0.01 px; word -> mark 44.9 -> 29.9 (868:17 "हैं ?"), 43.1 -> 28.0 (868:31 ","), 52.5 -> 37.5
  (868:44 "।"), 37.9 / 39.0 -> 22.9 / 24.0 (868:59), 46.5 / 47.4 / 51.4 / 54.5 -> 31.5 / 32.4 / 36.4 / 39.5 (868:74).
- Built: index.html (L2's data only: the boxes, the two gaps, box_r, box_dash, pace.thud_vol — no other slide differs), app.js (the
  thud line), style.css (.stp-slot's border-radius + its comment). Nothing else differs (diffed against ../_before_stamp_box/).
- stamp_check.py updated: boxes 60x60 at the frames' left edges / vertical centres (+15 px for the two between words, their rooms
  60 / 67), box_r 11, the dash runs, pace.thud_vol .54 and EVERY thud played at .54; the render comparisons mask the frames' 90 boxes,
  judge each box as drawn (its fill, its dashes, no orange beyond its 60 px) and expect the two re-centred rows 15 px in at each end;
  the mark ink crops are the box's own size.
- Checked (one at a time, on the built dist): stamp_check 113/113 (every thud played at .54; each box drawn 60x60 at its place; the
  marks across the boxes' centres on their rows' baselines; the rows against the renders), smoke 53/53, gate_check 14/14.
- `../_before_stamp_box/` holds the dist's three files and build.py, stamp_check.py, stamp_close_check.py, smoke.py, gate_check.py,
  README.md (tools/).

L2's stamp sized to the box near it, tray drops not counted, the boxes on their lines ([stamp-fit], 2026-11-10)
- Asked: "At Page 16 L2 ... 1. When the stamp is dragged close to or hovered by dragging it on the empty orange boxes for the stamps then
  the stamp must adjust the size according to that empty orange box, right now it is looking big as compared to the orange blank box.
  2. If the stamps are accidently dropped or intentionally dropped at or very close to the stamp tray shown at the bottom of the page then
  it should not register as the wrong attempt, but it should reset to its original position, the wrong or right responce should only be
  registered on the drop of the stamps on anywhere on the whole page only. 3. ... the empty blank orange box is not aligned with the
  sentence at some places at page 16 L2, fix it and it should be aligned properly. ... Rest keep everything exactly the same."
- 1. A stamp's body at rest is 90 px (both pictures: 220/256 of the 105 px danda, 202/256 of the 114 px ?/comma = the frames' old 90
  box; layout.stamp_body). In hand it is 1.1 (lift_scale) as before until its centre comes within pace.fit_ramp (60) px of an empty
  box's drop zone (60 px round the box's centre, tol_x / tol_y), then it shrinks smoothly (smoothstep on the distance, the nearest empty
  box deciding) to the box's own size, which it keeps all over the zone: 1.1 x 60/90 (its body 66 px over the 60 px box), and grows
  back the same way when taken off — a function of where it is, so it never jumps (module sizeAt). The right drop snaps and presses at
  the box's size too (HOVER / PRESS: lift / press scale x box / stamp_body: .733 / .64 — the frames' stamp-to-box proportions); the
  return glide home grows it back to its tray size. The round-1 guidance (and hint 3's glide) moves the stamp the same way, frame by
  frame on the old path and curve (cubic-bezier(.45,0,.2,1), 1.5 s): lifted over its first 15 %, box-sized as it nears the box
  (guideGlide) — so a child taking hold of it mid-glide finds it at a drag's size (no jump). Flagged: the guidance was not named.
- 2. layout.tray_drop = the tray's drawn body (its picture's opaque part, 364..916 x 555..689) 30 px larger, down to the stage's bottom
  ([334, 525, 946, 720]): a stamp whose centre is dropped there (and not in a box's drop zone) glides home in silence — no buzz, no
  wiggle, no attempt counted (state.attempts and the hint ladder untouched). Anywhere else: as before (a box: right / wrong; off the
  boxes: the wrong buzz + wiggle). Taps (< 10 px) as before.
- 3. The frames' boxes sat from 6 px above to 28 px below their lines' letters (868:31's comma box 28 px low, 868:74's third 12 px,
  868:44's 9 px — the 90 px boxes had hidden it). Each box's middle is now on its row's letters: 0.3125 em above the row's baseline
  (a "?"'s ink middle in Baloo 2 ExtraBold; the danda's 0.320, the letters' headline-to-baseline 0.305 — layout.box_mid), in whole px
  (build.py _box8_y); the printed ? and । (still on the baseline) now stand centred in their boxes (within 1 px). y: 868:17 241 -> 244,
  868:31 308 -> 281, 868:44 247 -> 239, 868:59 208 / 281 -> 205 / 277, 868:74 60 / 150 / 263 / 437 -> 61 / 156 / 251 / 441. The x's
  (gaps after the words, 4-14 px as the frames draw them) are unchanged; 868:59's two boxes sit 4-5 px after "हैं" (the tightest).
- Built: index.html (L2's data only: nine box y's, layout.stamp_body / tray_drop / box_mid, pace.fit_ramp), app.js (the module: fit
  per box, sizeAt, onTray, guideGlide + its call in hint). style.css unchanged. Nothing else differs (diffed against ../_before_stamp_fit/).
- stamp_check.py updated ([stamp-fit]): the box y's from the rows' baselines; the guidance over the box at 1.1 x 60/90 and its glide on
  the size law (every frame past 15 % within .015); the grab mid-glide changes size only as the law does for that move; every drag frame
  of the run on the size law (811 frames: far, ramp, in zone — within .0001 measured); two drops of the । stamp in and just above the
  tray (round 1) silent (no play, no wiggle, attempts unchanged, home in ~0.4 s); presses at .96 x 60/90; the seven printed ? / । centred
  up and down in their boxes (within 2.5 px; measured 0 to -1 px).
- Checked (on the built dist): smoke 53/53, gate_check 14/14; stamp_check twice: 115 PASS each, every [stamp-fit] check passing, with ONE
  intro-timing check failing per run, a different one each time (the mount's first-frame / veil check; then a 50.2 ms frame gap vs
  50) — machine timing: the PRE-change build with the pre-change check failed the same mount check in this session.
- `../_before_stamp_fit/` holds the dist's three files and build.py, stamp_check.py, stamp_close_check.py, smoke.py, gate_check.py,
  README.md (tools/).

P2 in the reference G2's layout: the picture left, the sentences stacked right, one line each ([p2-side], 2026-11-15)
- Asked: "At page 14 P2 of this file make the layout of the whole page as 15 G2 page of this reference file
  https://hind-dear-story.vercel.app/ such that the image at the page 14 P2 should appear at the left side of this page layout and
  all of the options should appear at the right hand side of this page layout but there should not be any text below the image and
  all the options in the text should appear only in one line instead of the stacked format as of now. ... Rest keep everything
  exactly the same in this file."
- The reference's page 15 = G2, an EVIDENCE_QA row (read live: computed styles + boxes at 1333x750): a white passage card on the left
  (114.5,177.9 600x448: 4px white rim, 28px corners, 12/22 padding, shadow 0 5px 0 rgba(11,42,90,.10) + 0 10px 26px rgba(11,42,90,.12);
  inside, a 552x310 picture with 18px corners on #EEF6FF and the passage text under it), a 44px gap, and an option column 460 wide
  (20px inset) with three 420x88 boxes at y 234 / 358 / 482 (white, 2px white rim, 28px corners, 16px padding, the same shadow,
  Baloo 2 800 32px #0B3D8C); card and boxes centred on y 402. Its reveal points the hand into the right box's lower part
  (pointNudgeAt: top = box bottom - 56).
- Built (P2 only; data.layout "side" switches SENT_PICK to it, G4 and P1 keep P4's layout): the picture alone in G2's card (no text
  under it), the three sentences in G2's boxes stacked on the right, each on ONE line (no break: fitLines skips the side layout).
  The sentences keep their 28px (P4's size, as before): at G2's 32px the longest (491px at 28) would need a 598px box. So the boxes
  are 528 wide (the longest + G2's padding and rim) and the card takes the rest of G2's 1104px row: 492 wide, the picture 444x333
  (the user's 4:3 picture, G2's 4px overhang of the card's content). Kept from G2 exactly: the card's left edge (114.5) and middle
  (402), the 64px card -> box gap, the boxes' y's, height (88) and right edge (1198.5), every corner, rim, shadow and colour. The
  card frames the picture now, so P2 shows it bare: p2_assets/img_p2_pencils.webp = p2_pencils_source.png (1448x1086, WebP q90);
  img_p2_pencils_gry.webp (P4's baked grey ring) stays in p2_assets/ and the dist, unused.
- Adapted to the new layout (flagged): the picture's pops (the right tap's 1 s pop, the idle repeat's pop-and-hold) play on the whole
  card; the reveal hand sits as G2's does (its top 56px above the right box's bottom) instead of under the box, where it would cover
  the box below. Unchanged: the header (P4's band, chip, Swiftie — the same arrangement as G2's), every sound, line, timing, tap rule,
  the green ring, orange words, wiggle, grey decoys, the round gate after P2.
- Built: index.html (P2's data: layout, recall_image_id; the asset table's picture), app.js (SENT_PICK: side / popEl / fitLines /
  placeHand), style.css (the [p2-side] block after [sent-fig]), the new picture. The unchanged build reproduced the dist byte for
  byte first; the build in a temp copy and the dist are identical.
- g4_check.py updated: P2's places in G2's row (card, picture, boxes, one line each at 28px, no break), its 1448-wide picture, the
  pops read on the card, the hand's G2 place; new `--g2` compares P2 with the live G2 (card left edge + middle, card -> box gap, box
  y's / heights / right edge, and the card's / picture's / boxes' corners, rims, shadows, colours, the text's colour / weight / face).
  smoke.py's P2 step expects the side row (no break).
- `python -I -X utf8 g4_check.py ../HI02H12_L01_S01_dist/index.html out --page P2 --g2`
- Checked (on the built dist, one at a time): g4_check P2 --g2 28/28 ALL PASS (the live G2 comparison included), G4 26/26 and P1
  26/26 ALL PASS (unchanged), gate_check ALL PASS (13 checks: P2 -> gate -> L1 twice, L1 -> L2 -> end screen), smoke 53/53.
- `../_before_p2_side/` holds the dist's three files and build.py, g4_check.py, smoke.py, gate_check.py, README.md (tools/).
- The user committed and pushed this build as 0c9a7b2 (12:29) before the results line above was filled in (the committed README
  says RESULTS_PENDING); the dist in that commit is exactly the checked build.

P2's reveal hand taps instead of bobbing ([p2-tap], 2026-11-15)
- Asked: "At page 14 P2 of this file when the hand nudge appears after the third wrong attempt from the user then the hand nudge
  appears on the correct option at that time the hand nudge should show tapping animation insted of the current animation on the
  correct option. ... Rest keep everything exactly the same in this file."
- The tap = the reference G2's own (https://hind-dear-story.vercel.app/ page 15, its #nudgeHand read live after three wrong taps):
  the hand stands still; its finger presses down and in (nhTapNew: translateY 6px + scale .93 from 45 % to 62 % of a 1.3 s
  ease-in-out cycle) while three layers behind the fingertip — an outer ripple, an inner ripple and yellow sparks, G2's own SVG art
  (its :root --nh-ro / --nh-ri / --nh-sp) — open and fade on the same clock (nhRippleOuter / nhRippleInner / nhSparkPop, 1.3 s
  ease-out; this engine already carries those three keyframes with G2's exact values, but draws its own layers as CSS rings).
- Built (P2 only: data.hand_tap): the reveal hand is a box (.reveal-hand.rh-tap) holding the layer (.rh-fx, three <i> with G2's art,
  kept in p2_assets/g2_tap_fx.json) and the hand picture (.rh-img); the bob (guidedHandBob) is off. P2's hand keeps its 96px box and
  its [p2-side] place (top 56px above the right box's bottom, centred): G2's 86x108 hand draws the 75x94 art 0.8906 as large here
  (96/94 vs 86/75), so G2's layer (94.6px at -13.08,-31.48 of its box) and press (6px) are scaled with it: 84.255px at
  -1.948,-28.133 and 5.344px (rhTapP2 = nhTapNew at that size). Taps on any part of the hand count as the hand's (padTap now asks
  hand.contains). G4 and P1 keep the bob; the hand appears when it did, where it did, and is swept as before.
- Built: index.html (P2's data.hand_tap), app.js (SENT_PICK's reveal builds the tapping hand when data.hand_tap; padTap), style.css
  (the [p2-tap] block). Nothing else differs (diffed against ../_before_p2_tap/). The pre-change build.py in the backup was
  reconstructed by reversing the edits (scratchpad unpatch_build_p2tap.py) and rebuilds that dist byte for byte.
- g4_check.py: P2's hand traced every frame for 2.7 s (stands still at -56; the press 5.344px / .93 inside 45-62 % of each cycle, at
  rest at 0 / 100 %, two presses 1.3 s apart; the three layers' names, timing, G2's art, one start time with the press, the layer
  painted under the finger, invisible before 38 %; the layer's box); with --g2 the live G2's hand and P2's frozen at 11 points of the
  cycle: the press (scale, drop in hand-widths), each layer's opacity and growth, the layer's place on the drawn hand (-0.1521 /
  -0.3673 / 1.0999 hand-widths on both) and the art; G4 / P1: the hand still bobs. It now exits 1 on any FAIL (it exited 0 before).
- Checked (on the built dist, one at a time): g4_check P2 --g2 33/33 ALL PASS (the four tap checks + the frozen-cycle match with the
  live G2), G4 27/27 and P1 27/27 ALL PASS (their hands still bob), gate_check ALL PASS (13), smoke 53/53.
- `../_before_p2_tap/` holds the dist's three files and build.py (reconstructed), g4_check.py, smoke.py, gate_check.py, README.md (tools/).

G4 and P1 in P2's layout ([g4p1-side], 2026-11-15)
- Asked: "Apply the exact same layout as of page 14 P2 at pages 12 G4 and 13 P1 of this file the exact same layout. Rest keep
  everything exactly the same in this file."
- Built: G4 and P1 take data.layout "side" ([p2-side]) — the same places and sizes as P2: the picture alone in the 492x365 white card
  at x 114.5 (picture 444x333), the three sentences in 528x88 boxes stacked at x 670.5, y 234 / 358 / 482, each on one line at 28px,
  the row's middle on y 402; the picture's pops on the card, the reveal hand at the side row's place (top 56px above the right box's
  bottom). Their sentences are shorter than P2's, so their boxes keep more air; the boxes are the same width on all three pages.
  Pictures bare like P2's: new sent_bare_picture.py (the source's centred 4:3 band at 1448x1086, WebP q90; it reproduces P2's
  img_p2_pencils.webp byte for byte) -> g4_assets/img_g4_kite.webp (from the 1447x1087 g4_kite_source.png) and p1_assets/img_p1_book.webp;
  the *_gry.webp (P4's baked ring) stay in the asset folders and the dist, unused. P4's own layout (picture on top, three pills in a
  row) is now used by no page; its code and CSS stay.
- Not carried over (not layout): P2's tapping hand ([p2-tap]) — G4's and P1's reveal hands still bob. Everything else on both pages
  as before (header, sounds, lines, timings, tap rules, green ring, orange words, wiggle, grey decoys).
- Built: index.html (G4's and P1's data.layout + recall_image_id, the asset table's two pictures), app.js / style.css (comments only:
  the side row now names G4 and P1), the two new pictures. Diffed against ../_before_g4p1_side/.
- g4_check.py: G4 and P1 are checked in the side row (the same places check as P2, their 1448-wide pictures, the hand at the side
  row's place and still bobbing); --g2 works for them too; --ref (the P4 pixel match) is skipped for every page now. smoke.py's G4 / P1
  steps expect the side row.
- Checked (on the built dist, one at a time): g4_check G4 --g2 29/29 ALL PASS, P2 --g2 33/33 ALL PASS, gate_check ALL PASS (13),
  smoke 53/53; P1 --g2 28/29 — the one FAIL was the check's own precision: the bobbing hand, caught mid-bob, measured 96.00003 px
  tall against an exact == 96 (its place, -64 px, was inside the allowed -72..-52; everything else passed). The size test now allows
  0.01 px. (Superseded the same day by [g4p1-tap]: the hands no longer bob.)
- `../_before_g4p1_side/` holds the dist's three files and build.py, g4_check.py, smoke.py, gate_check.py, README.md (tools/).

G4's and P1's reveal hands tap like P2's ([g4p1-tap], 2026-11-15)
- Asked: "Apply the exact same animation of the hand nudge also as of page 14 P2 at pages 12 G4 and 13 P1 of this file. Rest keep
  everything exactly the same in this file."
- Built: G4 and P1 take data.hand_tap ([p2-tap]): after the 3rd wrong tap their hand stands at the side row's place (top 56px above
  the right box's bottom) and taps — the finger's press on the 1.3 s beat with G2's ripple + sparks round the tip — instead of
  bobbing; the same 96px hand, the same scaled layer as P2's. Nothing else changes: index.html (the two data.hand_tap), app.js /
  style.css (comments naming G4 and P1). Every page's hand that bobs now: none of the SENT_PICK pages; G1-G3 / T2-T4 (their own
  .dmf-hand) unchanged.
- g4_check.py: G4 and P1 now get P2's four tap checks (and the frozen-cycle match with the live G2 under --g2); the "hand still bobs"
  check is gone with no page left to use it.
- Checked (on the built dist, one at a time): on the [g4p1-tap] build itself g4_check G4 / P1 / P2 --g2 33/33 each ALL PASS (the tap
  checks + the frozen-cycle match with the live G2 on all three) and gate_check ALL PASS (13); its smoke run was stopped when the font
  change replaced the build — the final build's run below covers both changes.
- `../_before_g4p1_tap/` holds the dist's three files and build.py, g4_check.py, smoke.py, gate_check.py, README.md (tools/).

G4's and P1's sentences a little larger ([g4p1-font], 2026-11-15)
- Asked: "Increase the size of the font in the options at pages 12 G4 and 13 P1 of this file by a little more accordingly such that
  the whole layout of these pages looks perfectly fine. But rest keep everything exactly the same in this file." — then, before that
  was built in, three times more with "a little more than this" (44px, built); then three times "Decrease ... a little more than this"
  and once "... a very little more than this" (a half step).
- Built: G4's and P1's sentences 30px (were 28px; the steps went 32 -> 36 -> 40 -> 44px up, then 40 -> 36 -> 32 -> 30px down; 44 to 30
  reached the dist), in the same 88px boxes (a 36px line with 26px above and below). Measured: the longest is 267px on G4 and 303px
  on P1 of the boxes' 492px, so every sentence stays on one line with wide margins; nothing else moves (box, card and picture places
  unchanged). (44px is about the most these boxes hold comfortably; 32px is the reference G2's own option size.) P2 stays 28px (its
  491px sentence fills the box at 28). data.opt_px (30 on G4 and P1) -> the module sets --so-fs on the sentence column; the side
  row's sentence rule reads font-size: var(--so-fs, 28px).
- Built: index.html (G4's and P1's data.opt_px), app.js (one line), style.css (one rule). Diffed against ../_before_g4p1_font/.
- g4_check.py: the side-row places check expects each page's own size (G4 / P1 30px, P2 28px).
- Checked (on the final built dist, 30px, one at a time): g4_check G4 --g2 33/33, P1 --g2 33/33, P2 --g2 33/33 ALL PASS (places with
  each page's size, the tap, the live G2 row + hand), gate_check ALL PASS (13), smoke 53/53. The check runs for the 44 / 40 / 36 / 32px
  builds were stopped as each was replaced.
- `../_before_g4p1_font/` holds the dist's three files and build.py, g4_check.py, smoke.py, gate_check.py, README.md (tools/).

The title page without its title text ([title-off], 2026-11-15)
- Asked: "At the title page of this file remove the current title text of रुको सोचो चिन्ह लगाओ । from the image rest keep everything
  exactly the same in this file."
- The title was its own layer over the card's scene: <img class="sgf-title" src="assets/UI/title_art.png"> (the Figma frame 386:17's
  title art, 1339x248, at 251.58,12.02 593.83x109.99 in the card). The scene under it (title_scene.png) is plain sky there — checked
  before removing — so the layer is simply taken off the page: index.html loses that one <img>, style.css its .sgf-title rule (a
  comment in its place); app.js unchanged. title_art.png stays in title_assets/ and assets/UI, unused (put the <img> line back in
  build.py's new_gate to restore it). The engine's own text title #sgTitle stays hidden (.sg-content, as before). The scene, the
  three characters, their eyes and shadows, the light and dust, the sky, the bird, the chip and the play button are untouched.
- title_check.py: .sgf-title left the geometry list; the Figma comparison masks the title's box (the render still shows it); new
  check: no title element on the page and the title's box shows only sky (no pixel redder than blue). It FAILED on the build before
  the change (1 element, 35548 warm pixels), as it should. It now exits 1 on any FAIL.
- Checked (on the built dist): title_check 25 PASS (ALL PASS, incl. the new [title-off] check), smoke 53/53.
- `../_before_title_text/` holds the dist's three files and build.py, title_check.py, smoke.py, README.md (tools/).

A designed heading on the title page ([title-text], 2026-11-15)
- Asked: "https://mtcg2a04l02.vercel.app/ Take the reference of the title page of this file and add a this kind of heading title text
  to this file as रुको , सोचो , चिह्न लगाओ । in a suitable designer font and designer font colors suitable on this image but use the
  exact same text in the title that I have typed here, also dont use any animation on the font and the text on the title page and
  adjust the size of the title accoredingly such that the whole layout of this page looks perfectly fine. Apply this change to this
  file Rest keep everything exactly the same in this file."
- The reference's title is the engine's #sgTitle (.sg-title) styled by one rule (kept as served in title_assets/ref_mtcg_sg_title.css)
  plus a "tfx" letter-by-letter effect. Taken: the rule's look, static — Baloo 2 800 (the reference's baloo2-800.woff2 is
  byte-identical to the 'Baloo 2' 800 face already embedded in style.css), 64 stage px, line-height 1.15, #F85A00, letter-spacing
  .5px, the 14px word-spacing its page sets inline, and its 98-part text-shadow verbatim (a 48-step white ring, a 49-step #2F82DE 3-D
  edge, a soft rgba(0,40,120,.26) drop). Orange with a white rim reads strongly on this card's blue sky, the same pairing the
  reference uses on its scene. Left out: the tfx effect (no animation asked), so the heading has no animation or transition and the
  card around it has none either.
- Built: a new <div class="sgf-heading" role="heading" aria-level="1"> in the card right after the three characters (so it paints
  over the light and dust layer), with the ask's text exactly (U+0930 0941 0915 094B, space, comma, space, ... U+0932 0917 093E 0913,
  space, U+0964: the spaces before the commas and the । kept). Not #sgTitle: the engine fills that with the card title (रुको, सोचो,
  चिह्न लगाओ, without those spaces or the ।), and it stays hidden. The rule .sgf-heading counter-scales out of .sg-fig
  (scale(1 / --fig-s)), so every value is the reference's own stage px. Size: the reference's 64px suits the card: the line is
  753 px of the card's 1160 (it spans from above the purn viram to above the question mark), about 85 px tall painted; centred
  on the card; top 34 frame px puts its painted centre on the removed title art's centre (the original design's title place):
  27 px of sky above it, about 47 px clear of the characters. With no word-spacing the words and the commas ran together
  (चिह्न लगाओ touching), so the reference's 14px is kept. index.html +1 line, style.css +1 rule (and its comment), app.js unchanged.
  Diffed against ../_before_title_heading/.
- title_check.py: the [title-off] check keeps "no title art, #sgTitle takes no space" and drops "only sky in the title box"; new
  [title-text] checks: one heading in the card after the characters with the exact text; the reference look (font loaded, 64 stage
  px, colour, spacings, text-shadow equal to the reference rule's); one line, centred within 1 px, clear above the characters;
  painted (orange and white pixels in the screenshot); no animation or transition on it or the card; its box never moves through
  the welcome (150 samples). Its text box (+14 px) is masked in the Figma comparison.
- Checked (on the built dist): title_check 31 PASS (ALL PASS, incl. the six [title-text] checks); on the build before it those six
  FAIL, as they should. Its smoke run was stopped when [title-color] replaced the build minutes later (that build's run covers both).
- `../_before_title_heading/` holds the dist's three files and build.py, title_check.py, smoke.py, README.md (tools/).

The title heading in the picture's colours ([title-color], 2026-11-15)
- Asked (with a picture of the title: yellow letters, a thick dark-maroon outline, a white rim, a blue edge under it, a soft shadow):
  "Change the text font color at the heading title according to the background in this kind of colors for your reference but keep
  the art style , font , theme and text exactly the same as of now. Rest keep everything exactly the same in this file."
- Sampled from the picture (mean of each band): maroon #420202, blue #0345A1, white #FCFCFC; the fill down its danda: #FFE400 for
  the top fifth, #FDCC02 at half, #FDBD01 at 70 %, #FFAC02 at 95 %, then a thin orange-red bevel (#FD4402 > #D21B00) and a thin gloss
  line near the top of every stroke. The gloss and bevel are the picture's art style, so they were not taken; its colours were.
- Built (same font, size, text, place, rim and edge bands): the text maroon #420202 under a fill layer, .sgf-heading::after (the same
  line from data-text, background-clip:text), in a gradient laid on the letters' own rows: #FFE600 down to the top bar (14..21 px of
  the line box), #FFE200, #FDCC02 at the body's middle, #FDBD01, #FFAC02 at the baseline (54.5 px), #FF8A02 in the hooks below. A
  fill layer because on the text itself the shadows would paint over a clipped background. The outline: 3.5 px of maroon round
  every letter (the picture's 16 px on a 178 px danda = 9 % of the letter height, 3.6 px on ours), a 32 + 16 copy ring on the rim's
  own ellipse, first in the shadow list. (A -webkit-text-stroke was tried first: Chrome shadows only the letter shape, so the stroke
  covered all but 1 px of the white rim.) The white rim and the blue edge (now the picture's #0345A1, was #2F82DE) keep their bands
  outside it: 8 x 6.93 px rings plus a 24-copy fill ring at 5.98 x 5.18, the blue copies 4.8 px lower; the drop 3.03 px lower. 162
  shadows, generated (the generator reproduces the reference's 98 exactly). A 4.5 px outline was also tried: closer to the
  picture's weight, but it closed the letters' holes and the rims of चिह्न and लगाओ touched. aria-label carries the text once.
  index.html: the heading's two attributes; style.css: the heading rule and the fill-layer rule; app.js unchanged. Diffed against
  ../_before_title_color/.
- title_check.py: the style check is split. The type stays as in [title-text]. The colours: text #420202, the fill layer (data-text = aria-label = the text,
  same type and centring, the six gradient stops, clipped, transparent fill, no shadow), the 162-part shadow list (regenerated in the
  check, which first proves it reproduces the reference rule); painted yellow, maroon, white and deep-blue pixels; no animation on
  the fill layer either. The Figma mask widens to the text box + 18 px.
- Checked (on the built dist): title_check 32 PASS, 1 FAIL that was the check's own: it wanted the fill layer's height as the string
  "121.6px" and Chrome reports 121.594px (heights snap to 1/64 px), now compared within 1/64 px. Everything else passed: the colours,
  the 162-part list, the painted pixels, the Figma card (0.23 % off). On the orange [title-text] build the new colour checks FAIL,
  as they should. The smoke run was stopped when [title-stroke] replaced the build (that build's run covers both).
- `../_before_title_color/` holds the dist's three files and build.py, title_check.py, smoke.py, README.md (tools/).

A lighter outline on the title heading ([title-stroke], 2026-11-15)
- Asked: "Reduce the weight of the stroke on the text at the heading title text of this page rest keep everything exactly the same
  in this image"
- "The stroke on the text" = the dark maroon outline drawn on the letters (the white rim and the blue edge lie outside it and were
  kept). Tried side by side: 3.5 (as was), 2.5 and 2.0 px. Built 2.5 px: clearly lighter, with the picture's bold sticker look kept
  (2.0 px is the next step lighter). The white rim (4.5 x 3.9 px band) and the blue edge (4.8 px drop) keep their bands, so they
  sit 1 px nearer the letters: rings 7 x 6.07 px plus the fill ring at 4.98 x 4.31; the drop 0 10.17px 12px. Colours, fill, font,
  size, text and place unchanged. Only the heading's shadow list (and a comment) changed in style.css; index.html and app.js are
  unchanged. Diffed against ../_before_title_stroke/.
- title_check.py: the expected list is _colored(2.5, ...).
- Checked (the 2.5 px build): title_check 33 PASS (ALL PASS); on the 3.5 px build only the outline check FAILs, as it should. Its
  smoke run was stopped when the second ask replaced the build (below).
- The same ask again, word for word, with 2.5 px already in the dist (viewed locally: the colours and the 2.5 px outline were not yet
  committed; 4cca83b holds the orange [title-text] heading) -> one step lighter: 2.0 px (the step offered). Rim and edge keep their
  bands, 0.5 px nearer again (rings 6.5 x 5.63 px plus the fill ring at 4.48 x 3.88; the drop 0 9.73px 12px).
  title_check: _colored(2.0, ...).
- Checked (the 2.0 px build, on the built dist): title_check 33 PASS (ALL PASS; the Figma card 0.23 % off, as before); on the 2.5 px
  build only the outline check FAILs, as it should; smoke 53/53.
- `../_before_title_stroke/` holds the dist's three files and build.py, title_check.py, smoke.py, README.md (tools/);
  `../_before_title_stroke2/` the same for the 2.5 px build (before the 2.0 px step).

The title heading without its outline ([title-stroke-off], 2026-11-15)
- Asked: "Remove the strokes on the text at the heading title text of this page rest keep everything exactly the same in this image."
- "The strokes" = the maroon outline the last two asks thinned (3.5 -> 2.5 -> 2.0 px); the white rim and the blue edge were kept.
  Without the outline the rim and edge sit on the letters again, in their own bands: the heading's text-shadow is the reference
  rule's own 98 parts (as in [title-text]) with the picture's blue #0345A1 (white ring 4.5 x 3.9 px, blue copies 4.8 px lower, drop
  0 8px 12px). The text's own colour under the fill layer is now the fill's middle gold #FDCC02 (it was the outline's maroon, which
  would leave a dark hairline at the letters' edges); gold and transparent were tried side by side and look the same. The fill
  (#FFE600 > #FDCC02 > #FFAC02 > #FF8A02), font, size, text and place are unchanged. The letters read on the white rim through the
  gradient's gold-to-orange lower half; their bright-yellow tops are softer than with the outline. style.css: the heading's colour,
  its shadow list and a comment; index.html and app.js unchanged. Diffed against ../_before_title_stroke_off/.
- title_check.py: the expected list is the reference's 98 with blue #0345A1, the text colour #FDCC02; the painted check wants no
  maroon pixels left (and yellow, white and deep blue present).
- Checked (on the built dist): title_check 33 PASS (ALL PASS; 0 maroon pixels); on the 2.0 px build the three changed checks FAIL, as
  they should. Its smoke run was stopped when [title-dark] replaced the build (that build's run covers both).
- `../_before_title_stroke_off/` holds the dist's three files and build.py, title_check.py, smoke.py, README.md (tools/).

A darker, readable title heading ([title-dark], 2026-11-15)
- Asked: "Make the text at the title page a little darker in color so that it is clearly readable to the user right now it is not
  readable."
- Why it was hard to read: with no outline the letters sit straight on the white rim, and the yellow fill had only 1.27 : 1 (tops)
  to 2.36 : 1 (hooks) against white. Three darker versions of the same gradient were tried side by side (contrast against white):
  v1 #FFC400 .. #F56A00 (1.6 .. 3.0, tops still faint), v2 #FFA800 .. #E25400 (1.9 .. 3.8), v3 #FF9500 .. #D04500 (2.2 .. 4.6, back
  toward the earlier orange). Built v2: clearly readable, still the picture's gold-to-orange (amber tops, orange feet); v3 is the
  next step darker.
- Built: the fill layer's gradient, same stops on the same rows: #FFA800 (to the top bar), #FF9C00, #FB8500 (the body's middle),
  #F57500, #EE6500 (the baseline), #E25400 (the hooks); the text's own colour under it the new middle #FB8500. Rim, blue edge, drop,
  font, size, text and place unchanged. style.css: those two values and a comment; index.html and app.js unchanged. Diffed
  against ../_before_title_dark/.
- title_check.py: the six new stops and the text colour; the painted check counts gold-to-orange letter pixels; new check: every
  fill colour at least 1.9 : 1 against white and the darkest at least 3 : 1.
- Checked (on the built dist): title_check 34 PASS (ALL PASS; contrast 1.93 .. 3.82 : 1; the Figma card 0.23 % off, as before); on
  the yellow build the colour, painted and readability checks FAIL (1.27 .. 2.36 : 1), as they should; smoke 53/53.
- `../_before_title_dark/` holds the dist's three files and build.py, title_check.py, smoke.py, README.md (tools/).

The symbols fly into the title ([title-fly], 2026-11-15)
- Asked, with Figma FLN-by-MJ 956:2: "At the title page of this file use this configuration and the placement of the animated symbols
  as shown in this figma reference and add an animation ... At the completion of the background VO at the title page the blue
  colored symbol will slowly fly at the end of the title text and will get merged into the art style and the color of the title font
  text, and the green colored symbol will also slowly fly to the title text ... and will get merged and integrated at the places of ,
  symbol in the title page text where as the purple colored symbol standing at the center will be observing both these symbols
  flying and getting merged in the title heading text."
- The frame: the same pictures (byte-identical to title_char_*.png), scene, background and Swiftee; the three characters in new
  places - the green comma left (177,201 82x123), the purple question mark centre (488,147 120x180), the blue danda right (818,133
  208.527, its picture 208.071 turned .13deg) - with the frame's new ground shadows (ellipses 3761 / 3762 / 3763 -> title_shadow_1..3.svg
  replaced) in the frame's layer order. The comma's picture now sits in a wrapper (.sgf-commaw) so its live-eyes canvas flies with it.
- The animation (title_assets/cover_fly_js.js, once per load, ~8.5 s): it starts when the welcome line has been heard and has ended -
  the moment the play button pops in (the cover block's reveal() dispatches "sgwelcomedone"; a button forced in by a check does not).
  0.5 s later the blue danda crouches, lifts off (its shadow fades) and flies slowly (3.6 s) in an arc out to the right and in to the
  end of the heading, shrinking; over its last fifth it fades into the heading's own । - a copy of the heading clipped to that glyph,
  growing in at 1.7x round it and settling to exactly 1x on it (the title's font, gold fill, white rim, blue edge), with a soft glow
  and a few sparkles; the copy then fades away over the identical glyph beneath. Then the green comma (4.2 s) rises, splits in two
  halfway (a twin hidden exactly under it, with a copy of its live eyes, and a small puff) and each half settles into one of the
  heading's commas the same way. The purple question mark stays where it stands and watches: its eyes follow the flying symbol
  (glancing from one half of the comma to the other), curious at each lift-off, surprised at the first landing, happy at the end;
  the flying symbols look at the title. Afterwards the two are gone from the ground and the question mark stands alone.
- Not changed: the heading itself (text, colours, size, place; no animation of its own - its , , । are there all along and the symbols
  merge into them), the play button (it appears at the same moment as before), Swiftee, the chip, the sky, the flare and the dust.
- The eye rig (cover_eyes_js.js): SGEyes.faceLook(name, target, ms) / faceRelease(name) give one face its own target for a while;
  debug() names each face; build.py names the faces.
- title_check.py: title_assets_figma_render_1280x720.png is 956:2's render now (386:17's kept as ..._v1_386-17.png); the new places;
  the heading is found as .sgf-heading:not(.sgf-hclone); new [title-fly] checks in the autoplay run (the samples run on to the end of
  the flight): nothing moves while the welcome plays; the flight starts within 1.2 s of its end and runs to the end; three flights
  (danda -> ।, comma -> 2nd comma, twin -> 1st comma); each glyph clone's last frame exactly on its glyph, clipped, hidden from readers;
  the glyph boxes on the painted letters (within 2 px); the question mark looks right at the danda and left at the comma's halves,
  the danda up at the title; at the end the two are hidden, the question mark in place, no clone or sparkle left; the heading's
  box and pixels the same before and after the flight.
- Checked (on the built dist): title_check 42 PASS (ALL PASS; every element within 0.28 px of 956:2's places; the Figma card 0.28 %
  off; the glyph boxes 1.26 px from the painted letters; the heading 0 pixels changed by the flight); on the old build the place and
  Figma checks FAIL (worst 720.89 px, 8.78 % of the card off) and its autoplay part stopped (no comma wrapper; the sampler now
  tolerates that); smoke 53/53. Close-ups of both merges looked right (the danda turning gold on the ।; the comma splitting and its
  halves turning into the two commas).
- `../_before_title_fly/` holds the dist's three files and build.py, title_check.py, smoke.py, README.md, the old Figma render
  (tools/) and the old cover_eyes_js.js + title_shadow_1..3.svg (tools/title_assets/).

The title heading one step darker again ([title-dark2], 2026-11-15)
- Asked (the [title-dark] ask again, after [title-fly]): "Make the text at the title page a little darker in color so that it is
  clearly readable to the user right now it is not that much readable."
- Built: [title-dark]'s v3, the step offered then - the fill one family darker on the same rows: #FF9500 (to the top bar), #FA8200,
  #F27000 (the body's middle), #E86000, #DE5200 (the baseline), #D04500 (the hooks); the text's own colour under it #F27000. Against
  the white rim the letters sit on: 2.2 .. 4.6 : 1 (was 1.9 .. 3.8; the feet now past the 4.5 : 1 of ordinary text). Rim, blue edge,
  drop, font, size, text and place unchanged; the [title-fly] glyph clones copy the heading, so the symbols land in these colours.
  style.css: those two values and a comment; index.html and app.js unchanged. Diffed against ../_before_title_dark2/.
- title_check.py: the six new stops and the text colour; readability now wants every stop >= 2.2 : 1 and the darkest >= 4.5 : 1; the
  painted counts and the glyph-ink test take the deeper orange.
- Checked: smoke 53/53 on its dist. Its own title_check run stopped at the painted check (a broken line in title_check.py, from this
  step's edit: a trailing comment had swallowed the maroon count - fixed); its colours were then measured in the later runs on builds
  carrying them: 2.2 .. 4.63 : 1. Superseded the same day by [title-dark3].
- `../_before_title_dark2/` holds the dist's three files ([title-fly]'s build) and build.py, title_check.py, smoke.py, README.md (tools/).

The symbols' flight inside the welcome ([title-fly2], 2026-11-15)
- Asked: "At the title page of this file the animation of the blue and green symbols should happen completely before the VO of the
  title page is completed and only after that the play button should appear in the same way as of now."
- Was ([title-fly]): the flight began at the welcome's end, when the play button popped in (~8.5 s after it).
- Now: it begins as soon as the welcome is really sounding - the cover block's existing "heard" test (the line's clock past 0.25 s)
  dispatches "sgwelcomestart" with the ms left in the clip - and the whole flight, the last glyph copy faded, is fitted into what is
  left less 0.7 s. vo_landing.ogg is 7.09 s and its speech ends at ~6.65 s (loudness profile; whisper's last word 6.68 s), so on this
  line it starts ~0.3 s in and is all over by ~6.4 s. The natural timeline (lead 0.2 s, the danda 3.6 s, the comma 4.2 s, starting
  when the danda is 62 % of its way - the two now overlap during the danda's approach) is scaled by f = left / natural, kept within
  .6 .. 1 (here f ~ .84: the danda ~3 s, the comma ~3.5 s). The question mark watches the danda until it settles, then the comma.
- The play button: unchanged - it still pops in at the welcome's end with the same reveal/breathing; reveal() now also waits for
  "sgflydone" should a flight ever still be running then (never on this line). The [title-fly] "sgwelcomedone" event is gone.
- Unchanged: the paths, the merges into the heading's glyph copies, the sparkles, the split, the eyes, the heading, everything else.
- title_check.py: the [title-fly] "nothing flies while the welcome plays / starts at its end" checks are replaced by [title-fly2]'s:
  nothing moves before the line sounds; the flight starts within 1.2 s of the line's first sample and is over while the line still
  plays (before the button); the button appears only after, never during the flight or the line. The heading's before shot is the
  still page (autoplay blocked) at the same viewport.
- Checked: on [title-fly2]'s own build (v3 colours) title_check 41 PASS - every [title-fly]/[title-fly2] check passes, only the colour
  and readability checks FAIL against [title-dark3]'s expectations; the flight began 0.32 s into the line (f .838), was over 0.73 s
  before the button. On [title-dark2]'s build (the old timing) the [title-fly2] start/end and button checks FAIL (its flight began
  7.3 s after the line's first sample, after the line), as they should. On the final dist: see [title-dark3].
- `../_before_title_fly2/` holds the dist's three files ([title-dark2]'s build) + the build.py and cover_fly_js.js that rebuild them
  byte for byte (tools/; see its NOTE.txt).

The title heading darker again ([title-dark3], 2026-11-15)
- Asked: the [title-dark2] words again ("Make the text at the title page a little darker in color so that it is clearly readable to
  the user right now it is not that much readable.").
- Built: one more family darker on the same rows: #F08400 (to the top bar), #EA7300, #E06200 (the body's middle), #D45500, #C84900
  (the baseline), #B83C00 (the hooks); the text's own colour under it #E06200. 2.6 .. 5.7 : 1 against the white rim (was 2.2 .. 4.6).
  Still orange (burnt-orange feet); rim, blue edge, drop, font, size, text and place unchanged; the glyph clones follow. style.css:
  those two values and a comment; index.html and app.js unchanged.
- title_check.py: the six stops and the text colour; readability every stop >= 2.6 : 1 and the darkest >= 5.5 : 1; the painted and
  glyph-ink pixel tests take the deeper orange.
- Checked (on the built dist, with [title-fly2]): title_check 43 PASS (ALL PASS; contrast 2.62 .. 5.7 : 1; the flight began 0.47 s
  after the line's first sample and was over 0.71 s before the play button, which came at the line's end; glyph boxes 1.26 px; the
  Figma card 0.28 % off); smoke 53/53. A side-by-side crop of v3 and v4 shows the deeper orange.
- `../_before_title_dark3/` holds the dist's three files ([title-fly2]'s build) and build.py, title_check.py, smoke.py, README.md,
  title_assets/cover_fly_js.js (tools/).

The "?" in Noto Sans Devanagari on pages 1, 7, 10, 13 and 16 ([q-noto], 2026-11-15)
- Asked: "At Pages 1 T0, 7 T3, 10 G2, 13 P1 and 16 L2 use the question mark only of Noto Sans Devanagari font instead of Baloo 2
  font (only for question mark) at its respective places on these pages with the font style and the size accordingly at these pages."
- Found in the live pages (Chrome's platform font for each "?" character, every page driven to where its "?" shows): T0 beat 3's
  caption "पिंकी ने पूछा, “क्या, उसे जाने दूँ ?”" (Baloo 2, declared 600 = the embedded 700 face, 31 frame px); the "?" landing in the
  slot on T3 and G2 ('Story Baloo 2' 800, 55px); the "?" in P1's three option sentences (Baloo 2 800, 30px); L2's stamped "?" in
  rounds 1, 4 (both boxes) and 5 (the second box) ('Story Baloo 2' 800, the sentence's size). Already Noto: the tiles' "?" on T3 / G2
  ('Story Noto Marks' SemiBold 64px) and T1C's two (the frame's). Not text: the stamps' "?" on L2 are drawn pictures (left as they are).
- Built: as T1C's ([recap-prashn]): the "?"-only Noto face first in each of those elements' font lists (unicode-range U+3F, so every
  other character stays Baloo), at the element's own size, in the weight its Baloo shows: ExtraBold where the text is 800 ('Story
  Noto Q', the variable 100-900 subset, at the rule's 800), Bold on T0 ('Story Noto Q 700': the same file with its weight pinned at
  700 — the caption declares 600 but shows Baloo's 700 face; Noto SemiBold looked thinner than the letters beside it). Scoped to the
  five pages by the page's id on #slideHost (data-slide, set by a mountSlide wrapper before each page mounts); both faces are loaded
  at once, so the modules' centreInk (a canvas reading the element's own font list) measures the Noto "?" — the landed / stamped
  marks stay centred on their boxes by their ink. style.css: the [q-noto] block (one @font-face + four rules); app.js: the wrapper +
  the font loads; index.html unchanged.
- Effects measured (old build vs new, every text piece's layout box on T0, T0B, T1C, T2, T3, T4, G1, G2, G3, G4, P1, P2, L2): only the
  "?"-holding pieces changed width (T0's "?”" 26 -> 28 px, the landed "?" 27 -> 31, P1's "?" words +0 / +1 px with a 1 px shift of
  the words after them; the stamped "?" 25 -> 28); no height or line changed anywhere; T1C, T2, T4, G1, G3, G4 and P2 identical (P2 /
  G4 compared sentence by sentence: their options are shuffled). The landed "?" ink sits within 0.3 / 0.7 px (T3) and 0.5 / 1.2 px
  (G2) of the slot's centre in Noto (the face loaded before the tap; the canvas measures Noto's own "?").
- Checked: story_check.py 74/75 (the one FAIL = the music bed's aborted request under file://, there before), scene_check.py T3 47/47
  and G2 46/46 (the landed mark's family = 'Story Noto Q'), g4_check.py --page P1 30/30, stamp_check.py 116/116 ([stamp-fit] 3.5 px for
  the "?"), smoke.py 53/53, title_check.py 44/44.
- `../_before_q_noto/` holds the dist's three files and build.py, smoke.py, README.md and the page checks story_check.py,
  scene_check.py, g4_check.py, stamp_check.py, recap_check.py (tools/).

L1's hand nudge on the pulsing envelope; the title page's star burst no longer shrinks back ([l1-nudge] + [sky-burst-fix], 2026-11-15)
- Asked: "1. At Page 15 L1 when the envelope of the letter starts pulsating in the cloud like dialogue box then in the case of 5 seconds
  of inactivity from the user end the exact same hand nudge should come with the same tapping animation on the envelope of the letter as
  previous pages. 2. If the user clicks on the animatied stars, circles in white color moving in the background of the title page, then
  why the colorful stars and the shapes are shrinking back? after the user's click. Fix this issue."
- 1. [l1-nudge] Once the envelope pulses in the cloud (.ltr.ready: the narration over and the letter grown in), 5 s (pace.nudge_ms) with
  no tap anywhere brings the earlier pages' tapping hand onto it: the very element of P2's / G4's / P1's reveal hand in its rh-tap form
  (div.reveal-hand.rh-tap: nudge_hand_new.svg, the finger pressing on a 1.3 s beat with G2's outer ripple, inner ripple and sparks round
  the tip), drawn by the same CSS rules — their selector widened from ".stage.sent-page" to ":is(.stage.sent-page, .stage:has(.ltr-env-pos))"
  (same specificity, same order: the sentence pages' hands are unchanged) — and placed as theirs is: centred on the envelope's box
  (.ltr-env-grow, which does not pulse), its top 56 px above that box's bottom edge, so the fingertip is in the envelope's lower part.
  A tap anywhere before then starts the 5 s again; once there the hand stays, tapping, until the envelope is tapped (a tap on the hand
  is the envelope's tap); the envelope's tap takes it away at once and the letter opens as before. No sound with it (none was asked).
- 2. [sky-burst-fix] Two copies of the sky-burst live on the title page: the base game's own (it claims the tap first) and the animation
  kit's (from the reference's sky block). The base game's gives each particle its gravity drop as --g; the kit's @keyframes sgSpark —
  which wins, coming later in style.css — reads --gy. Undefined, it made the last keyframe's transform invalid, so it fell to "none":
  every particle flew 30 % of the way out, then glided back to the tapped star at full size ("shrinking back"). The kit's keyframe now
  reads either (var(--gy, var(--g, 0px))): the particles arc out, fall a little and shrink to .3 as they fade, where they are — the
  burst the kit describes. (Its flash, sound, colours, sizes and timing unchanged; the block file stays verbatim, build.py patches it.)
- Built: style.css (the eight reveal-hand selectors + a note; the one keyframe value) and app.js (L1's nudge in the LETTER_STORY module);
  index.html unchanged. Diffed against ../_before_l1_nudge/.
- New check: l1_nudge_check.py (no input: no hand before 4.8 s, the hand at 5 s, the rh-tap element and animations, 96 px, its place,
  it stays, a tap on it opens the letter and it goes, on to L2; a tap elsewhere at 3 s -> the hand at 8 s; the envelope tapped at 2 s ->
  no hand; P2's hand's computed look unchanged). title_check.py: the burst's particles' distance grows and they end smaller (never back).
- Checked: l1_nudge_check.py ALL PASS 15/15 (the build before: no hand, its A checks FAIL as they should); title_check.py 44/44 with the
  new burst check (the build before FAILs it: the particles go back); letter_check.py 51/51 (a first run under load timed out, rerun
  clean), smoke.py 53/53, stamp_check.py 116/116, gate_check.py 13/13, scene_check.py T3 / G2, g4_check.py P1 / P2 all pass.
- `../_before_l1_nudge/` holds the dist's three files and build.py, README.md, smoke.py, letter_check.py, title_check.py,
  story_check.py, scene_check.py, stamp_check.py (tools/).

The whole lesson optimised: lighter media, every asset preloaded behind a loading bar, no media wait that can hang ([optimize], 2026-11-15)
- Asked (a pasted six-part brief): media to efficient formats (every output smaller than its source, every reference updated); preload
  every asset behind a themed progress bar before the start button; an event, an error path and a watchdog for every media-driven
  state; GPU compositing pitfalls; remove unused code and files, keep dev tooling / design docs / backups off the deploy; verify like a
  user over HTTP (throttled too), every page, zero JS errors / 4xx / 5xx; report before / after sizes.
- Built as a post-build step, optimize.py (build.py runs it last, step 8; it also runs alone: python -I -X utf8 optimize.py <dist>),
  its parts in optimize_assets/, cached by content (optimize_assets/cache/; every output is remembered by its hash and never taken for
  a source again). build.py first puts the dist back as it expects it (optimize.restore: the converted originals and the quarantined
  files, some of which it asserts), then builds as before; a second rebuild was checked to give a byte-identical dist (205 files):
  1. Media, used only where the result is smaller than its source: the 8 MP3s in use -> Ogg Opus (the 240 s music bed at 64k stereo,
     the effects 96k stereo / 64k mono: 8.05 -> 2.46 MB, the bed 7.5 -> 2.3 MB); 87 Ogg files re-encoded to Opus (the recorded voice
     lines above 100 kb/s at 64k mono, Vorbis effects where smaller: 4.99 -> 3.34 MB, timelines unchanged); the 11 PNGs in use -> WebP
     (q85 with lossless alpha for the cover's scene, sky and three characters; lossless, pixel-exact for the three eye-rig sheets, G3's
     two eye sheets and the 245 px standing Swiftie, where q85 / q92 kept under 35 dB on the visible pixels): 5.07 -> 0.42 MB; the boot
     loader's GIF -> animated WebP (lossless, its 1.66 s timeline exact): 317 -> 218 KB; the 19 inline PNG masks in style.css ->
     lossless WebP and the inline pop in app.js -> Opus (204 -> 58 KB). Left as they were: every WebP (the lossless room / letter pictures were stored that way at the user's "don't degrade"
     request; the reference's animations are lossy WebP already), the SVGs, the font, Opus at or under ~100 kb/s, and two Vorbis effects
     whose Opus came out bigger (bgm_letter_nostalgia, sfx_stamp_glitter). Sources that left the dist are in optimize_assets/originals/.
     The cover against the old build, every animation frozen: PSNR 44.7 dB inside the card (mean 1.7 levels), the heading identical.
     Browser support (noted in preload_head.js): Ogg Opus and WebP play in Chrome / Edge / Firefox and in recent Safari.
  2. Unused files: 150 assets moved to optimize_assets/quarantine/ (nothing deleted; unused_assets.txt says why for each): 97 named
     only in the card's asset registry (earlier pages' and the old modules' lines and pictures — no slide and no code asks for them;
     their registry entries leave the dist's card too), 41 named nowhere (earlier designs, the reference engine's retired GIFs and art,
     sounds later changes took off the page), 12 freed by the dead code / dead references below. optimize.py stops the build if one is named again.
     Not preloaded (optimize_assets/preload_exclude.txt, they load when needed): the header bird's onerror stand-in and the three
     still faces used only with prefers-reduced-motion.
  3. Dead code (js_prune.py, css_prune.py, by static proof): the 66 slide modules no slide of the card uses and the 34 functions
     nothing calls any more (app.js 780 -> 490 K chars); the style rules whose selectors need a class / id that appears nowhere in
     the markup, the card or the code — classes the code builds count as present (any literal that runs into + or ${...}: a
     prefix ending in - / _ covers any continuation, a bare word a numeric one: 'sfig-img b' + k -> b1) — 861 rules, 53 unused @keyframes,
     14 unread custom properties (style.css 757 -> 583 K chars, after the inline PNGs); checked against Chrome's CSS rule coverage of
     the old build under the whole check suite (below). Dead references: the gate's <img> no longer starts with peeking.webp (2.8 MB fetched on every load and never shown:
     the gate sets its own bird first), nor the end screen's with sw_lg_celebrating_anim.webp (hidden by the sprite runner in the same
     task); the engine's hint card (#hintOverlay: its only user, showBox, went with the dead modules) and the reference landing's hidden
     title / subtitle / concept strip (.sg-content; boot()'s one unguarded write to #sgTitle made null-safe) leave index.html
     (DEAD_BLOCKS); the two hint pictures of an element that does not exist; the engine's
     phaseBlurTransition and CELEBRATION.mount, replaced at load, are one-line stubs, and fingerCount (a counting game's landing:
     its hand_1..5.png never shipped) returns its numeral. The stamp page's unused slot <img> has no src=""
     (it fired an image error). <link rel="icon" href="data:,">: the browser's /favicon.ico request 404'd on every load.
  4. Preload (preload_head.js at the top of app.js, the manifest of every asset with its bytes on disk and audio length): on the
     cover the play button's place shows a loading bar in the button's own colours (preload.css, the markup next to #sgBtn); the cover's
     own big files first (the bird's wave animation, the welcome), then smallest first (the cover's pictures in the first second), five
     at a time, streamed so the bar moves by real bytes (refined by Content-Length, never backwards); a failed, stalled (15 s without a byte) or over-long transfer counts as done and keeps the file's
     own URL. The play button appears only when the bar is full AND the welcome has been heard (as before); a tap / key / click before
     that waits and then starts. A fetched file lives on as a blob: URL — img.src / audio.src / new Audio() / fetch() of that file get
     the blob (a cache-buster query gets a fresh blob URL, which restarts an animation as before); while a file is still on its way, a
     restart URL of a picture and a sound that wants no data yet (the music bed, preload="none") wait for it (no second download), and
     a sound wanted now plays from its own URL as before (Chrome refuses play() on an element without a source); .src / .currentSrc
     still read the file's own URL; a blob that fails reverts to the file's URL once and plays on. Every picture is also loaded once by its URL, so CSS / inline styles / HTML strings find it in the
     image cache. Under file:// nothing is fetched or patched: the bar never shows, the page runs exactly as before.
  5. Watchdogs (preload_tail.js): every clip play() starts has its "ended", its error (the engine's silent beat) and a watchdog (not
     started 9 s + its length after it was asked for, or 3.5 s past its length: "ended" is dispatched, so the page moves on); the cover
     treats a welcome that failed or hung as heard, so its button can never be held back; the symbols' flight wait has a 9 s cap.
  6. Deploy: ../../.vercelignore (the repo root) uploads only vercel.json and the dist (no review deck, VO manifest, raw recordings,
     _reskin_tools, _before_* backups): today's deployment carries every file of the commit (2,947 files, 537 MB); after, 206 files,
     24.15 MB.
- Sizes (the dist as deployed, old -> new): audio 15.18 -> 6.15 MB (MP3 8.24 -> 0, Ogg 6.94 -> 6.15), images 37.08 -> 16.78 MB (WebP
  26.92 -> 16.75, PNG 6.43 -> 0, GIF 3.69 -> 0, SVG 0.04 -> 0.03), code 1.76 -> 1.14 MB (gzip 683 -> 501 KB), total 54.09 -> 24.15 MB
  (355 -> 205 files); what a player downloads before the button: 198 files, 22.87 MB + the code.
- GPU: measured on every page (CDP LayerTree): at most 35 MB of layer textures (the cover's sky stars, all on screen), 12-27 MB
  elsewhere; the overlays not in use are display:none (the engine already did that); the only 3-D faces (the confetti pieces) carry
  their own backface-visibility and have no filtered / animated children — nothing to fix there.
- New checks: optimize_check.py (A: throttled 8 Mbit/s — the bar's progress, the button hidden till 100 %, monotonic, smallest-first,
  the cover in the first second, the start, zero errors; B: every page over HTTP — pictures decoded, no media error, blob-served,
  screenshots; C: blocked / stalled / revoked files, a welcome that never loads, file://; D: layers per page); http_serve.py (Range,
  Content-Length, Vercel's caching) and http_run.py (any check unchanged, over HTTP; --after-preload makes it wait for the full bar
  first, as a child must); optimize_sizes.py (this report). title_check.py reads the bird's src property (the file's own URL also
  when it is played from a blob); scene_check.py's rig checks accept the masks as PNG or WebP data URIs.
  scene_check.py / story_check.py: the converted sounds' names (.ogg).
- Checked: optimize_check.py 23/23 — A (throttled to 8 Mbit/s / 80 ms): the bar from 1 % to 99 % with the button hidden, 100 % with all
  198 files (23.98 MB) in, never backwards, the button only after it, the cover's two own files first then smallest first, the cover's
  pictures in 1.1 s, the play button starts the lesson, no error / 4xx / 5xx / failed request; B: all 17 pages over HTTP, every shown
  picture decoded, 114 sounds / pictures served from blobs, none reverted, no error; C: three blocked files, a stalled one (aborted at
  15 s), a revoked blob (the sound and the picture go back to their URLs and play / show), a welcome that never loads (the watchdog
  ends it, the button comes at ~18 s), file:// (no bar, no fetch); D: at most 35 MB of layer textures on any page. The whole check
  suite on file://, new against old: the same passes — smoke 53/53, title 44/44, story 75/75 (the old build's one FAIL, the music bed's
  aborted request, is gone), relisten 42/42, recap T1 / T1B / T1C 44 / 44 / 43, scene T2 37, T3 47, T4 52, G1 45, G2 46, G3 55, G4 / P1 /
  P2 30 each, letter 51/51, nudge 15/15, stamp 116/116, gate 13/13 — stamp_close_check 30/31 (its frame-smoothness check, which the old
  build missed too); word_sync_check's five L2 lines are "not OK" in both (stale since L2's later rounds). Over HTTP (http_run.py,
  each check after the full bar, as a child): the same passes, stamp_close_check 31/31, title_check 44/44 measured from the first frame
  with the preloader running; letter_check misses its entrance sync by 30-140 ms in 2 of 2 runs (the girl-writing picture's first
  frame 228-440 ms after the shimmer starts, the check allows 300; the old build over the same local server 173-223 ms): its large
  lossless pictures now decode at the mount from memory instead of while they download (frame gaps the same in both builds, the
  largest 67-83 ms, no long task) — on file:// 51/51. CSS: Chrome's rule coverage of the old build under 20 checks (699 selectors
  matched): of the 861 rules removed, only .hint-overlay ever matched anything (its markup removed on purpose). The cover, frozen,
  against the old build: PSNR 44.7 dB inside the card. Two rebuilds: a byte-identical dist.
- `../_before_optimize/` holds the dist's three files and build.py, scene_check.py, story_check.py (tools/); NOTE.txt says where the
  converted / quarantined assets are kept.

The title's , , । appear only when their symbols land ([title-punct], 2026-11-16)
- Asked: "In this file at the title page before the green and the blue symbols fly and gets integrated at the title heading text
  before that the symbols in the title heading text should not be visible at their places and when the green and the blue symbols
  fly at their respective places in the title heading text and when they get integrated then only the original title font and text
  colored symbols should be visible in the title heading text. Apply this change at the title page of this file. Rest keep
  everything exactly the same in this file."
- Was ([title-fly]): the heading's , , । were visible all along; each flying symbol's glyph clone landed on, and faded over, them.
- Now: the heading reads "रुको  सोचो  चिह्न लगाओ" until the flight - its three glyphs are cut out by an even-odd clip-path, one hole
  per glyph = exactly its landing clone's region (ink box + 14 px each side, 12 above, 24 below: the glyph's own white rim, blue edge
  and soft drop reach 9 / 8 / 17 px; the next letters' paint starts 1-3 px outside the hole). From the first paint the holes come
  from the CSS (.sgf-heading.sgf-punct-off, numbers measured in Chrome, the same at every viewport); when the flight starts
  cover_fly_js re-measures them (= the CSS's) and sets them inline. When a symbol's clone has settled at exactly 1x on its glyph
  (its animation read, >= 95 %; waited for on a slow device), its hole closes - the title's own glyph is there, pixel for pixel the
  clone - and the clone fades away over it as before. The । at ~6.0 s, the two commas together at ~8.4 s; then no clip at all.
  If no flight runs (a welcome that failed or hung: the play button comes without one) or it fails, the heading is whole at once.
- Unchanged: the flight, its timing, paths, merges, sparkles, split, eyes, the play button, the heading's text / font / colours /
  place, its aria-label (screen readers still get the whole text), everything else. index.html: one class on the heading;
  style.css: one rule + comment; app.js: cover_fly_js.
- title_check.py [title-punct]: the holes on the glyphs' measured ink boxes (0.01 px); with every moving layer stopped, inside the holes
  not a pixel of the heading, outside them the whole heading pixel for pixel, no heading paint across a hole's edge; through the
  welcome (a recorder on the heading's class / style) three holes until the flight, each closed only once its clone has settled,
  the । first, then the commas, no clip at the end; a play button with no flight shows the heading whole; the [title-fly]
  before/after comparison leaves the holes out and checks the glyphs inside them after the flight.
- Checked: title_check 48/48 (ALL PASS); the [title-punct] checks pass in every run (0 px off outside the holes, 0 inside, edge ring <= 2 levels;
  closes at 6.06 / 8.45 / 8.46 s, clones at progress 1); also at 1280x720 and 1024x768. The one older check "[title-fly] the question
  mark watches" FAILs in some runs on BOTH builds (the danda's "looking up" share of 0.6 s..2.4 s: old build 0.54-0.70, new 0.59-0.74
  per frame against its 0.6 bar) - pre-existing flakiness, not this change. Unchanged tools rebuilt the old dist byte for byte first.
- `../_before_title_punct/` holds the dist's three files (commit ecb387a) and build.py, title_check.py, README.md, cover_fly_js.js (tools/).

G1-G3's new instruction take, said again after 7 s of quiet; G4's right sentence a new take ([pick-vo] + [pick-idle], 2026-11-16)
- Asked: "1. At Pages 9 G1, 10 G2 and 11 G3 of this file replace the instruction Vo in the background with this Vo
  "C:\Users\25606\Downloads\vo_1  (1).wav" and at these pages in the case of 7 seconds of inactivity from the user end this instruction
  Vo should repeat. 2. At Page 12 G4 of this file replace the correct option Vo with this Vo "C:\Users\25606\Downloads\vo_2 .wav"
  whenever it is used as per the responce from the user end and follow the exact same flow of hints and feedbacks as of now. ... Rest
  keep everything exactly the same in this file."
- Heard first (faster-whisper, as vo_rec.py): vo_1 = "वाक्य पढ़िए और सही जगह पर विराम चिह्न लगाइए" (4.16 s; the old take said "वाक्य
  सुनिए और ...", 4.32 s); vo_2 = "लड़की पतंग उड़ा रही है" (2.44 s; the old take ended "... पूर्णविराम", 3.4 s).
- The IDs stay: vo_g1_intro (G1-G3's data.intro_audio and 🔊 chip) and vo_g4_o1 (G4's right sentence) now ARE the new takes —
  vo_rec/vo_g1_intro.wav and vo_rec/vo_g4_o1.wav replaced (cp -p), their transcripts.json entries made with vo_rec.py's own settings,
  only these two clips encoded (vo_rec.py's encode settings: Opus 96k 48 kHz, into g1_assets/ and g4_assets/), vo_rec.py SPOKEN = the
  words said, and vo_rec.py --cues-only re-derived the timings against a scratch copy of the dist's Audio folder (a baseline run first
  reproduced every words.json / derived.json byte for byte). G4's sentence lights its words on the new clip (लड़की 0.435, पतंग 0.90,
  उड़ा 1.26 — whisper joined "पतंग उड़ा", split by letters as before —, रही 1.62, है 1.90, the danda as the voice ends 2.075).
- G4's flow is unchanged: the new sentence take sounds where the old one did, after a right tap ("शाबाश! यह सही वाक्य है ।" then the
  sentence, words lit); the hints (hint 1, hint 2, hint 3 + the tapping hand) and the guided tap (no line) as before.
- [pick-idle]: G1-G3 data.idle_intro_ms 7000 — the PUNCT_SCENE pick's idleIntro: once the tiles are the child's, the instruction line
  again after every 7 s of quiet (no touch anywhere, nothing sounding); a touch or any sound restarts the count; it repeats while the
  child does nothing; not while the pointing hand shows (the chip's rule since [hand-quiet]: after the 3rd wrong tap only hint 3
  speaks) and never after the answer; a tap cuts it short and answers. The engine's one-shot reminder stays off (data.no_idle_vo).
  The sentence and its word light still play once ([g1-quiet]). Emits idle_vo_replay like the engine's reminder.
- Not changed: the VO manifest xlsx in the dist still lists the old words for vo_g1_intro and vo_g4_o1.
- scene_check.py (G1-G3): [g1-quiet]'s "8.5 s of quiet: nothing re-read" became [pick-idle]'s: the line 7 s after the page fell quiet
  with its tiles live, again 7 s after it ended, a touch on the picture 3 s into the next quiet restarts the count, only that line,
  the sentence once; and with the hand: 8 s of quiet, no line.
- Checked: the dist's two clips decode to the new takes (correlation .998, same lengths); dist diff vs the backup = the two clips, the
  card's idle_intro_ms x3 / G4 o1 word times / two registry texts, the preload manifest's two sizes, the module's idleIntro.
  scene_check G1 46/46 (idle gaps 7.05 / 7.10 / 7.12 s), G2 47/47 (7.06 / 7.13 / 7.08), G3 56/56 twice (a first run failed only its
  eye-smoothness frame limit, 0.455 px vs 0.45 — the reruns 0.35); g4_check G4 30/30 (all six words lit on the new clip); smoke 53/53.
- `../_before_pick_vo/` holds the dist's three files ([title-punct]'s build), the tools, the two old takes + transcripts.json /
  derived.json (vo_rec/), and the old encoded clips / words.json (g1_assets/, g4_assets/).

The title page in order: the welcome alone, the symbols' flight, a badge pop as EACH symbol lands, the title's golden shine with the last, then the play button ([title-seq] + [title-seq2] + [title-seq3], 2026-11-18)
- Asked: "At the title page of this file First of all the Vo should play in the bg and after the VO is over then the green and the blue
  flying animation should take place and ehen these green and blue symbols gets integrated and placed then this
  "C:\Users\25606\Downloads\vadim_makes_sound-achievement-badge-pop-sound-3-547866.mp3" sound effect should come along with the golden
  sparkels animation in the heading title text synced and only after this the play button should appear at the title page of this
  file. ... Rest keep everything exactly the same in this file."
- Was ([title-fly2]): the flight ran INSIDE the welcome (from its first sounding 0.25 s, fitted to end before the speech) and the play
  button came at the welcome's end.
- Now: 1. the welcome plays alone - nothing moves, no button. 2. When it is over (the cover block's reveal() at the line's end
  dispatches "sgwelcomeend"; once, and only after a welcome that really sounded - a failed / hung one still gives the button at once
  with the heading whole) the danda and the comma fly exactly as before, at the pace they have had since [title-fly2] (T.pace .84 of
  the natural timeline = its fit on the 7.09 s welcome; nothing is fitted now): ~6.1 s. 3. The moment the last symbol is placed (the
  two commas' clones settled, the heading whole again) the user's sound plays (title_assets/sfx_title_badge.mp3, bytes as given, 1.49
  s; optimize.py makes the dist's copy Opus, 22 KB; its own Audio element at .65 - the file peaks at +3.2 dB in float, -1.3 dB at .65,
  about the welcome's loudness - not the engine's voice player, so the welcome's state is untouched) and the golden sparkle runs on
  the sound's own clock (its "playing" event; the file's pop: onset ~20 ms, peak ~60 ms, a shimmering tail ~-30 dB at 0.4 s, gone
  ~1.2 s): a gold glow behind the words and a gold wash over the letters (a copy of the heading with a gold fill: bright gold tops to
  amber feet, .8) both peaking at 70 ms and fading with the tail (1.1 s / 1 s); a white-gold gleam (a copy of the heading whose fill
  is one band, swept by background-position) crossing the letters left to right 60-900 ms; gold four-point stars - 56 px on the
  three new symbols and five 40-48 px over the words at the pop, then 24 on the letters as the gleam reaches each, smaller as the tail
  fades, each twinkling (grow, turn, shrink) in 420-600 ms; 18 gold specks rising. All gone by ~1.46 s. 4. At the clip's end (1.52 s)
  the layers are removed, the flight is "done" ("sgflydone") and only then the play button pops in (as before: sgBtnReveal, then
  the breathing). The button's wait for the flight is capped at 16 s (was 9).
- How (title_assets/cover_fly_js.js, build.py): the sparkle's layers are built while the comma flies, invisible (opacity 0, the band
  off the letters), so at the pop only the animations start; every one is pinned to the clip's own time zero (startTime), so a late
  first frame skips ahead and the light never trails the sound. The stars and the specks are drawn on ONE canvas (sprites made once,
  each frame computed from the clip's clock with the same keyframes and easings): as 50 elements (clipped gradient shapes with
  glows) they were 50 composited layers and the frames stalled 0.5-0.7 s in the test Chrome (where the flight itself runs ~30 fps);
  on the canvas the sparkle paces like the flight (41-43 frames in 1.5 s, worst gap 133-150 ms, as the flight's 117-150). The heading
  itself still never animates. A muted lesson (the engine's mute) or a refused sound: the sparkle runs on its own clock.
- [title-seq2] (asked right after, the first build seen: "Noo at the title page each time the green and the blue symbol gets integrated
  play the sound effect"): the badge pop - with its golden sparkle, kept synced to it - now comes at EACH integration: when the blue
  danda's । is placed (sparkle("blue"), ~3.25 s into the flight: its 56 px stars on the new ।), and again when the green comma's two
  halves are placed (sparkle("green"), ~2.4 s later: stars on the two new commas); the play button after the second, as before. The
  two never overlap (a sparkle lasts 1.52 s; should a second start early, the first is ended at once). The layers are built once and
  reused, the stars made afresh for each; each sparkle's animations are cancelled at its end (back to the layers' invisible look).
  During the blue sparkle the commas are not placed yet: the heading's two gold copies take the heading's own clip of the moment
  (its two comma holes), so the gold never shows a comma before it lands ([title-punct] kept). The same Audio element plays twice
  (a restart while still sounding would start the light at once, since it gives no new "playing").
- [title-seq3] (asked next: "The whole title heading text should show shine animation only after the green symbols get integrated
  not at the time of blue one. Rest keep everything exactly the same in this file."): the blue landing keeps the badge pop ALONE - no
  glow, wash, gleam, stars or dust (the flight's own soft landing glow at the danda stays, as it always was); the whole title's shine
  comes only with the green landing's pop, unchanged (stars on the two new commas, then over the words). sparkle("blue") = the sound
  and its record only (g.shine false); the layers, prepared ahead, are first animated at the green pop.
- Checks: title_check.py [title-seq] replaces the three [title-fly2] checks - the welcome alone (no flight, no button while it
  sounds); the flight within 1.2 s after its last sounding sample, at .84; the badge played once within 60 ms of the last glyph's
  return and the sparkle on its "playing" (40 ms); one glow and one wash peaking at 70 ms, the gleam 60-900 ms, 30+ stars all on the
  heading (the first by 30 ms), 10+ specks, the canvas painted at the start and 300 ms in, every layer pinned to the clip's time zero
  (1 ms), the layers built ahead; the layers gone and the flight done 1.45-1.8 s after it, the button within 0.4 s of that and never
  before. smoke.py and story_check.py wait for the button's .ready before tapping it (they tapped at the welcome's end).
  [title-seq2]: two plays (within 60 ms of the । coming back, then of the last comma), each sparkle on its own "playing" (40 ms), the
  first over before the second; one snapshot per sparkle (the recorder keys on each new wash animation) with the checks above plus
  its 56 px stars on the symbol(s) just placed (at their ink's centre) and, for the blue one, the copies clipped with the heading's two
  comma holes (= the CSS's); the canvas sampled ~0.15 and ~0.45 s in (its first frames hold only tiny stars). The sampling loop now
  runs 20 samples past the flight's end (the button's breathing starts ~0.9 s after it comes). optimize_check A: "the play button
  comes at the welcome's end" became "comes 5.5-11 s after the welcome's end with the flight done (both sparkles), the files still
  loading".
  [title-seq3]: the blue landing's record has no shine and no stars and the recorder takes ONE snapshot, at the green pop.
- Checked: the unchanged tools first rebuilt the dist byte for byte (git clean). Then title_check 50/50 (ALL PASS: badge 3-6 ms after
  the last glyph, sparkle 0.7-1.1 ms after the sound's "playing", button 78 ms after the sparkle), smoke 53/53, story_check 75/75,
  __OPT__. Frames rendered at fixed times after the pop (the sparkle held, every layer set to that time): the letters flash gold
  with the glow at 70 ms, stars on the three new symbols, the gleam crossing सोचो at 450 ms and the । at 800 ms, nothing left at
  1.45 s. The layers built ahead paint nothing (all at opacity 0; everything else hidden: 2 stray pixels).
- `../_before_title_seq/` holds the dist's three files ([pick-vo]'s build) and build.py, title_check.py, README.md, cover_fly_js.js
  (tools/).

[no-translate] + [play-wait] (2026-11-27, one message: "1. When any user opens the vercel link of this file in any other device then At the
title page of this file the translate pop up should not come. 2. when the user tapps on the speaker button icon at the title page of this
file then at tht time when the vo is played, the play button at the title page should stop the pulsating animation and should get grey
and white disabled and it should become untapable during that vo is being played and once the vo is over then it should again get enabled
and start the exact same pulsting animation as before.")
- [no-translate]: the page's head (build.py, the html template) says "do not translate": `<html lang="hi" translate="no">` and
  `<meta name="google" content="notranslate">` - the meta Chrome / Edge / Android Chrome read before offering "Translate this page?", and
  the standard attribute. lang stays "hi" (the Devanagari fonts and screen readers go by it). The pop-up itself is browser UI: no
  automated test can show it; the check proves the served bytes and the DOM.
- [play-wait]: a new IIFE after the cover's (build.py, rep1 after the bird's click line) + one CSS rule. While the line a press on the
  speaker chip (or the bird, whose tap is vo.click()) starts is sounding, #sgBtn carries .sg-wait and `disabled`:
  `.start-gate .sg-fig .sg-btn.ready.sg-wait` = background-image btn-play-waiting.svg (the reference kit's own waiting art: the same
  116-unit disc as btn-play.svg, grey face #E9E9EE..#C6C6CE, grey triangle #8B8B95, white rim), animation none (it stands at scale 1),
  pointer-events none + cursor default (a tap falls through to the card, as the reference's waiting button let it); specificity 0,5,0
  beats .sg-breathe's animation (0,4,0) and the vo-lock rule's pointer-events:auto (0,4,1). At the line's end the class goes and
  .sg-breathe's sgBtnPulse 1.4 s starts afresh from 0 % - the same rule as before. Driven off isPlaying (setPlaying -> body classes,
  a MutationObserver): the hold comes when the line is on and ends wherever it ends (natural end, stopAudio, a failed clip's silent
  beat). GOTCHA found by the check: when the welcome autoplayed, the cover's FIRST gesture is the engine's once-only landing fallback
  (window pointerdown -> playLanding) - a first tap on the chip replays the line on its pointerdown, the chip greys (pointer-events none)
  under the finger, and usually no click ever reaches it. So the hold arms on the chip's pointerdown AND its click (and the bird's
  pointerdown), and comes only once a line is on (a press that plays nothing holds nothing; an arm expires after 1.5 s). Not armed:
  a tap elsewhere on the cover (that first-gesture fallback can replay the welcome too: unchanged), the gate's lines after the play tap.
  The grey art is loaded with the gold one by an unseen 1x1 px ::after layer on the ready button: a background swap to a file the page
  has not used yet paints NO button until it arrives (online, max-age=0: a revalidation round trip at the first tap). The file was in
  optimize_assets/unused_assets.txt (quarantined): that line is removed, so the dist ships it and the preloader lists it (200 files).
- Checks: play_wait_check.py (new; file:// and http_run.py) - [no-translate] the served head + the DOM; A the button as before (gold,
  sgBtnPulse 1.4s infinite, tappable), the grey art's layer present (over HTTP: fetched with the gold one), never held through the first
  welcome; B the chip as the first gesture (line started on pointerdown) -> held at once: .sg-wait + disabled, btn-play-waiting.svg,
  animation none, pointer-events none, scale exactly 1 for 1 s, painted grey inside the disc (no gold, no navy), a real tap and a
  click() launch nothing, the line goes on; C its natural end frees it within 60 ms (measured 0 ms: same mutation), gold, tappable,
  sgBtnPulse restarted (currentTime < 400 ms), scale back to 1.04, never held without a line; B2 the chip again (line on its click) the
  same; H a press that slides off plays nothing and holds nothing; D the bird holds it, stopAudio frees it; E the play tap opens the
  lesson, no hold through the gate; G autoplay blocked (a phone): the first tap plays the welcome, then the chip's click holds it.
  Checked: the unchanged tools first rebuilt the dist byte for byte (git clean; the Ek-aur-Anek clone re-cloned, 677222f). Then
  play_wait_check 39/39 over file:// and 39/39 over HTTP (http_run.py: the grey art fetched with the gold one), title_check 51/51,
  smoke 53/53; a second rebuild gives the same three files. The dist diff = the head's two changes, the IIFE, the two CSS rules and
  btn-play-waiting.svg in the preload manifest (+ the file).
- `../_before_play_wait/` holds the dist's three files ([tab-pause]'s build) and build.py, README.md, title_check.py,
  unused_assets.txt (tools/).

[chip-wait] + [chip-explain] + [chip-hold] + [no-tap-sfx] + [stamp-hold] (2026-11-27, one message, five items: "1. At pages 6 T2, 7 T3 and
8 T4 ... the speaker button should only get enabled after all the VOs are over of the page work flow and when the user taps on the speaker
button icon on these pages then the vo about the correct option which is showing highlight and the pulsating animation should play instead
of the sentence vo and the synced highlighted animation. 2. At Page 9 G1, 10 G2 and 11 G3 ... the speaker button should only get enabled
after all the VOs are over of the page work flow and ... when the speaker button is tapped and the vo starts playing at that time no options
should be tapable ... once that vo is over only then the options should become tapable. 3. At pages 12 G4, 13 P1 and 14 P2 ... remove the
sound effect synced with the image animation on the correct option tap i.e of the girl child laugh, pencils and the book ... 4. At Page 16
L2 ... once the wrong attempt gets registered then the wrong stamp will reset its location. from there. 5. At Page 16 L2 ... if a vo or
automatic animation is being played then at that time the user should not be able to drag any stamp or tap anything during that time.")
All in one build.py section (after [play-wait]), rep1 patches + three card keys dropped; no CSS change.
- [chip-wait] (T2-T4, G1-G3: PUNCT_SCENE): the engine greyed the 🔊 chip (.vo-disabled: opacity .58, pointer-events none, aria-disabled)
  only while a line SOUNDED, so in the gaps between the page's lines (the intro -> the sentence, the blink and the tiles' pops, the
  explanation's lead-in) it looked live although it took no tap (state.demoRunning). The module now puts .chip-wait on its chip as it
  mounts, and syncSpeakerDisabled counts .chip-wait as disabled (one engine line), so the chip wears the same .vo-disabled look from the
  page's first frame; .chip-wait goes when the page's lines are over: T2-T4 in arm() (after the explanation: the right tile lit, pulsing,
  the child's), G1-G3 in the first armTile (the first tile the child's, 0.3 s after the sentence's clip). After that the engine's usual
  rule again: greyed while any line sounds (a hint, the chip's own line), live otherwise.
- [chip-explain] (T2-T4): the chip's line is now the page's explanation (data.explain.audio: vo_demo1_explain "सरल वाक्य में बात पूरी होने
  पर हम पूर्णविराम का प्रयोग करते हैं ।", vo_demo2_explain, vo_demo3_explain) instead of the sentence with its word light; no word is lit,
  the right tile stays lit and pulsing. A tap on the tile during it still cuts it and answers (as it cut the sentence; not asked).
- [chip-hold] (G1-G3): chipAudio = the line the chip started (the instruction, vo_g1_intro); pickTap returns while it sounds (no wiggle,
  no buzz, no attempt, no mark), as it already did for the feedback lines (fbAudio). NOT held: the 7 s idle repeat of the same line
  ([pick-idle]: a tester found taps dead during the repeating instruction before - [tap-lock]'s narrowing), so a tap there still cuts it
  and answers.
- [no-tap-sfx] (G4, P1, P2): data.tap_sfx (G4 sfx_g4_giggle, P1 sfx_p1_book, P2 sfx_p2_pencils + its tap_sfx_from) dropped from the card:
  [g4-giggle]'s hook never fires; the picture's pop (p2-pop), the 1 s hold, the ding, the confetti and the lines are untouched. The three
  files are quarantined (optimize_assets/unused_assets.txt, their .mp3 names: the list is applied before the Opus conversion) and their
  stale .ogg removed from the dist: the preload is 197 files (was 200). To bring them back: remove the three lines + the build.py loop.
- [stamp-hold] (L2): a stamp is taken (pointerdown) only while the page is quiet - stampBusy() = a line sounding (isPlaying: a round's
  sentence, the 7 s reminder, hint 2 / 3, शाबाश), a feedback sound (sfxBusy: the wrong buzz, the chime between boxes), the guidance glide
  (hinting), the boxes' blink (a .stp-slot.blink: 3 s as a round opens), or a stamp on its way home after a drop (settling: a wrong drop
  holds for P.wiggle + P.reset = 950 ms, the wiggle where it fell + the glide home; a tray drop for P.reset; a touch for 220 ms). So a
  wrong stamp can be taken again only from its place in the tray (item 4: before, it could be caught mid-wiggle or mid-glide and dropped
  again). A wrong drop's release is scheduled after its hint timer (same delay, FIFO timers), so hint 2 / 3's line has begun before the
  stamps are free: a quick grab can no longer skip it. Before (item 5), the stamps were the child's from the blink's first frame, and a
  grab during the guidance stopped it where it was; now the guidance runs to its end. Pointer moves / ups of a refused press do nothing.
- [no-tap-pop] (a follow-up the same day: "At pages 12 G4, 13 P1 and 14 P2 of this file remove the pop type of animation of the images on
  these pages on the correct responce from the user"): SENT_PICK's ok() no longer adds .p2-pop (p2BirdPop1s: 1 s, up to 1.045 and back)
  to the picture (the side row's card) on the right tap - first try or the guided tap. The instruction's own pop-and-hold (.p6-pop, with
  the 5 s idle repeat) is untouched; one already running as the right tap comes finishes on its own (ok() used to cut it for .p2-pop;
  cutting it with nothing after would snap the picture from 1.03 to 1). The .p2-pop CSS stays (speakPrompt still names the class).
  The dist diff: that one line of app.js. `../_before_no_tap_pop/` = the [chip-wait] build + its build.py / README.md (tools/).
- Checks: chip_wait_check.py (new, all eleven parts; file:// or http_run.py). scene_check.py's T2-T4 chip step now expects the explanation
  (no word lit, the sentence's clip once); stamp_check.py presses the gliding stamp (refused: the guidance runs to its end), takes it after
  the guidance, waits for hint 2's line before its tap, for the chime before a round's next box, and for the blink + guidance before the
  re-run's exit grab; smoke.py's stamp drops wait for a quiet page (and retry if the guidance began first); g4_check.py's "no tap sound"
  covers all three files.
  Checked: CHECKS_PLACEHOLDER
- `../_before_chip_wait/` holds the dist's three files ([play-wait]'s build) and build.py, README.md, unused_assets.txt (tools/).

[chip-grey] (2026-12-02: "In this file whereever the speaker button is present, and when the vo is being played then during that time the
speaker button remains disabled but during that disablity of the speaker button icon the button icon should also become grey and white
disabled, right now the speaker button is still looking blueish and white when disabled. Fix this issue in the whole file. Rest keep
everything exactly the same in this file.") CSS only, one build.py section after [prompt-hold]; the dist diff is the block at the end of
style.css (app.js, index.html and every asset byte-identical).
- What it looked like: T0, T0B, T1, T1B, T1C (the story card's chip) and T2-G3 (the scenes' chip) had only the engine's .vo-disabled fade
  (opacity .58, no grey) = a pale blue chip; the cover's chip (.sg-vo-off before the play button is ready, .vo-disabled while its line
  sounds) and G4 / P1 / P2's header chip were greyscale but at opacity .5, so the sky / the bar behind showed through blue.
- Now every disabled chip is SOLID grey and white: G4's own grey (grayscale(1) brightness(1.2): the blue face -> ~#909090..#717171, the
  rim and the speaker stay white) at opacity 1. The same selectors at the same weight / !important as the old fades, so nothing about WHEN
  a chip is disabled changed ([chip-wait], [chip-lock], [play-wait], the engine's syncSpeakerDisabled), nor its place, size, tap rules,
  or its arcs' blink while its own line plays; a live chip is untouched (its blue, its shadow). Hidden states are kept: L1 / L2's bar chip
  stays at opacity 0 (the bar's (0,6,0) rule beats the new (0,2,0) one); the [band-chip] grey level is --chip-op:1 (its entrance keyframe
  ends there; still unseen until its bar is in).
- Check: chip_grey_check.py (new): the cover (off / live / tapped / after) and every page with a chip, every frame for 14 s: disabled =
  opacity 1 + grayscale, live = no grey; the pixels (face neutral grey, rim + speaker white; live face blue); L1 / L2's chip unseen.
  chip_wait_check.py's T2-T4 "mid-demo greyed" step now expects opacity 1 + grayscale (it asserted the old .58) and checks every greyed
  frame before the tile's pulse is solid grey, and the live frame has no grey filter.
  Checked: CHIPGREY_PLACEHOLDER
- `../_before_chip_grey/` holds the dist's three files (the [prompt-hold] / [bird-back] build) and build.py, README.md (tools/).

Rebuilding after a card/content change
1. Edit the ORIGINAL card in `../_before_reskin/index.html` (the build always starts from there),
   or edit `build.py` for chrome/CSS changes.
2. Clone the reference next to this file (or pass its path):
   `git clone https://github.com/siddharthsharma-ctrl/Ek-aur-Anek ref/Ek-aur-Anek`
3. `python -I build.py [ref/Ek-aur-Anek] [../HI02H12_L01_S01_dist]` — its last step is optimize.py ([optimize]): it needs ffmpeg on the
   PATH (Opus) and Pillow + numpy (WebP, the PSNR guard); conversions come from optimize_assets/cache/ when nothing changed (~30 s).
   T3's girl rig: after a NEW girl bitmap (demo2_assets/img_demo2_girl_ask.webp) run `python -I girl_rig.py [--debug <dir>]` first — it
   re-cuts demo2_assets/girl_rig/ (the mask sheets, the irises, rig.json) that build.py inlines ([t3-look]); its printout gives the
   elbow's pivot / keep circle, each eye's iris and interior, and the rest composite's distance from the painting (should be ~0).

Checking it (needs Python 3.12, `pip install playwright`, and Chrome installed)
- `python -I shoot.py ../HI02H12_L01_S01_dist/index.html shots --gate` — screenshots of every screen.
- `python -I smoke.py ../HI02H12_L01_S01_dist/index.html` — drives the start button, the story page's आगे, the Figma pages
  through the gate into G1 and on through G2, G3 (wrong + right tiles), G4, P1 and P2 (wrong + right pill), P2's gate, L1 (the
  letter page to its pulsing envelope, then the tap), to the end screen (its validator clean), and the dev nav; prints PASS/FAIL
  per step.
- `python -I -X utf8 letter_check.py ../HI02H12_L01_S01_dist/index.html out` — the letter page beat by beat (see its section).
- `python -I -X utf8 stamp_check.py ../HI02H12_L01_S01_dist/index.html out` — the stamp page beat by beat; `python -I -X utf8
  stamp_close_check.py ../HI02H12_L01_S01_dist/index.html out [--quick]` — its finale against the letter page's own opening, read
  backwards ([stamp-close]).

- `python -I -X utf8 optimize_check.py ../HI02H12_L01_S01_dist/index.html out` — [optimize]: the loading bar on a throttled network,
  every page over HTTP, the failure paths (blocked / stalled / revoked files, a welcome that never loads, file://), layers per page;
  `python -I -X utf8 http_run.py <check.py> ../HI02H12_L01_S01_dist/index.html [args]` runs any check above over HTTP (the online path:
  the preloader and its blob URLs); `python -I -X utf8 optimize_sizes.py <old dist> ../HI02H12_L01_S01_dist [<repo>]` — sizes.

- `python -I -X utf8 play_wait_check.py ../HI02H12_L01_S01_dist/index.html out` — [play-wait] / [no-translate]: the title page's
  speaker chip holding the play button (grey, still, untappable) for exactly its line, and the do-not-translate head.
- `python -I -X utf8 chip_wait_check.py ../HI02H12_L01_S01_dist/index.html out [T2,T3,T4,G1,G2,G3,G1idle,G4,P1,P2,L2]` — [chip-wait] /
  [chip-explain] / [chip-hold] / [no-tap-sfx] / [stamp-hold]: the T2-G3 chip greyed until the page's lines are over, its line (the
  explanation on T2-T4), no tile tap during it on G1-G3, no tap sound on G4/P1/P2, no stamp taken on L2 while anything plays.
- `python -I -X utf8 chip_grey_check.py ../HI02H12_L01_S01_dist/index.html out [cover,T0,...,P2,L1,L2]` — [chip-grey]: every disabled
  speaker chip solid grey and white (opacity 1, grayscale), every live one blue, L1 / L2's bar chip unseen.

In the browser: open `index.html?dev=1` for the slide-jump bar (bottom-right) and the signal banner;
`index.html?slide=N` mounts slide N directly.
