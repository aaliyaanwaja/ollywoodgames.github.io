#!/usr/bin/env python3
"""Store screenshots, generated from the real game so they can be regenerated whenever the art or the levels change.

    npm run screenshots                      (= python3 scripts/make-screenshots.py)
    python3 scripts/make-screenshots.py --only 1,6        just those numbers
    python3 scripts/make-screenshots.py --store ios       just one store
    python3 scripts/make-screenshots.py --sheet           also write an overview sheet per store (not for upload)

Writes:
  app/store/screenshots/android/NN-name.png   1080 x 1920, 24-bit PNG, no alpha   (Google Play phone, 9:16)
  app/store/screenshots/ios/NN-name.png       1320 x 2868, 24-bit PNG, no alpha   (App Store, iPhone 6.9-inch)
  app/store/screenshots/index.json            file, caption, alt text, size and measured pitch centre of every image
  app/store/screenshots/preview-*.png         with --sheet: the set at listing size and at search-result size

Design (v2, 3 Dec 2026; reasons in docs/marketing/2026-12-03-screenshot-redesign.md, research in
docs/marketing/2026-12-03-screenshot-research.md). It follows the v6 gameplay-clip frame the owner approved:
  - Caption on top: Anton, solid ink on plain paper, centred, no shadow, no offset print, nothing behind the letters.
    Every caption is two short lines. One type size for the whole set (the hero is larger), fitted to the longest line.
  - The game below it, full width between two ink rules: the pitch only. The top bar (pause, chips, clock) and the
    PASS / SHOOT button are not in the picture. Under the pitch, the "CONTROL THE n" pill from the v6 clips names the
    player you are controlling, so the steps read as one move played one player at a time.
  - Screenshot 1 is the hero: the tagline bigger, plus one line that says how the game plays, and the wordmark under
    the pitch. Its caption block is still no more than a fifth of the height (Google's limit for taglines).
  - Menu screens (fixture list, season report) are shown whole, as a plate with the game's ink border, on felt green.
  - No "Plate n of 8" strip and no ticket-stub number any more.

The pitch is centred, and measured
  The game's camera is fixed per level and, when the view cannot hold the whole cloth, it centres on the move rather
  than on the pitch (one-man-team/js/render.js, computeView). At the old 390 px-wide viewport the pitch in "Third-man
  run" sat 38 px left of centre (out of 1080) and in "The dropping nine" 70 px left. The pitch scenes are now captured
  at 520 x 768 CSS px: wide enough that the camera holds the whole cloth and centres it itself, at the same scale as a
  phone. The image is then cropped around the pitch's centre line, which is found in the pixels (the penalty-area and
  goal-area lines, which are symmetrical about it), and the finished image is measured again: the run fails if the
  pitch is more than 2 px off centre. The measurement is written to index.json.

How it works
  1. The real page (one-man-team/index.html, exactly what ships) is opened in headless Chromium at a phone viewport.
  2. Time is taken over with Playwright's clock, so the game only advances when this script says so. The bots from
     tools/bots.js and the scripts in tools/scripts/ (the same ones that prove every level can be beaten) play the
     game to a real moment, found by asking the simulation a question ("is the pass on its way?"), not by sleeping.
  3. The capture is cropped (pitch scenes) or shown whole (menu scenes), never drawn over.

Screenshots 1-5 and 10 follow one move, fixture 47 "Third-man run" (four players: 5, 6, 9, 11). Screenshot 6 is fixture
9 "The dropping nine" (the 9 is a decoy). Both are chosen by NAME, so reordering packs does not move them; override
with OMT_SHOT_MOVE and OMT_SHOT_DECOY. Google Play takes eight; the App Store takes ten, so iOS adds the season report
and the full-time replay.

Sizes were checked against the stores' own help pages on 21 Nov 2026 and 3 Dec 2026 (see app/store/release-checklist.md
and docs/marketing/2026-12-03-screenshot-research.md).
Needs: python3, playwright (chromium), Pillow, numpy, node."""
import argparse, asyncio, base64, io, json, os, re, subprocess, sys, tempfile
import numpy as np
from playwright.async_api import async_playwright
from PIL import Image

APP = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
ROOT = os.path.normpath(os.path.join(APP, '..'))
GAME = os.path.join(ROOT, 'one-man-team')
OUT = os.path.join(APP, 'store', 'screenshots')

PAPER, INK, INK_SOFT, CHALK = '#F2EAD8', '#14213D', '#4A5573', '#FBF8F0'
TOMATO, MUSTARD, FELT = '#E4572E', '#F2B705', '#2F7D4F'

# ---- output sizes. Every length below is in "u", 1/1080 of the output width, so both stores share one design.
#      `dpr` is the capture's pixel ratio: high enough that the pitch is scaled down, never up. ----
STORES = {
    'android': dict(w=1080, h=1920, dpr=2.5, count=8, max_text=0.198),   # Google: text no more than 20 % of the image
    'ios':     dict(w=1320, h=2868, dpr=3.0, count=10),
}
PITCH_CSS = (520, 768)      # pitch scenes: wide enough that the camera centres the whole cloth (see the docstring)
MENU_CSS = (432, 768)       # menu scenes: a 9:16 phone
# The replay has no button bar, so its canvas is taller and the camera zooms in on the move. 88 CSS px less height gives
# it exactly the in-play canvas (594 px tall), so it gets the same whole-cloth, centred camera as the other pitch scenes.
REPLAY_CSS = (520, 680)
CROP_TOP = 22               # CSS px cut from the top of the game canvas: keeps a strip of the table above the cloth
# Layout on a 1080 x 1920 page, in u. The pitch fills the width; on the taller iPhone page the spare height goes to the
# caption and the pill (same proportions), not to a bigger pitch, so the pitch never runs off the sides.
LAYOUT = {
    'hero':  dict(band=470, foot=190),     # the text itself stays under a fifth of the height (checked)
    'pitch': dict(band=300, foot=230),
    'menu':  dict(band=300),
}

MOVE = os.environ.get('OMT_SHOT_MOVE', 'Third-man run')
DECOY_MOVE = os.environ.get('OMT_SHOT_DECOY', 'The dropping nine')

# n, file name, kind, caption (two lines), pill under the pitch, alt text (140 characters or fewer; checked)
# pill: an int is "CONTROL THE n" (the shirt number of the live player, checked against the level), a str is shown as is.
HERO_LINES = ['Play the pass, rewind, run onto it.', 'The last player scores.']
SHOTS = [
    (1, 'goal', 'hero', ['Control every player.', 'One at a time.'], None,
     'The last player scores on a felt pitch with confetti, and the runs of his three earlier team-mates are drawn in chalk'),
    (2, 'pass', 'pitch', ['First,', 'play the pass'], 5,
     'The first player, a centre-back, aims a pass into space, with the aim line and the landing ring on the pitch'),
    (3, 'rewind', 'pitch', ['Rewind. Run onto', 'your own pass'], 6,
     'A second player runs onto the pass while the first player replays his recorded part'),
    (4, 'defenders', 'pitch', ['Defenders react', 'to every run'], 9,
     'The target man takes the ball in midfield while the defenders, who are never recorded, close in on him'),
    (5, 'shot', 'pitch', ['The last player', 'scores'], 11,
     'The last player lines up a shot at goal, with the runs and passes of his three earlier team-mates drawn on the pitch'),
    (6, 'decoy', 'pitch', ['Decoy runs drag', 'defenders away'], 9,
     'A decoy, the false nine, drops deep and drags a defender out of the back line while the ball is still at the back'),
    (7, 'career', 'menu', ['60 fixtures.', 'Eight seasons.'], None,
     'Fixture list of ticket stubs with the stars earned, the next fixture flagged and the next season locked'),
    (8, 'practice', 'pitch', ['Learn it in', 'four short drills'], 'Drill 1 of 4',
     'A practice drill: the coach explains how to aim a shot away from the goalkeeper'),
    (9, 'season', 'menu', ['Finish a season', 'to open the next'], None,
     'End of season report with a rosette, stars won, fixtures won and the season table'),
    (10, 'replay', 'pitch', ['Watch the whole', 'move back'], 'Full-time replay',
     'The full-time replay of the move, with the runs of all four players drawn on the pitch in chalk'),
]

# ---------------------------------------------------------------------------------------------------------------
# driving the game
# ---------------------------------------------------------------------------------------------------------------
def node(code):
    return subprocess.check_output(['node', '-e', code], cwd=ROOT).decode().strip().split('\n')[-1]

def bot_scripts():
    """{ level name: [script per round] } from tools/scripts, keyed by name so that pack order does not matter."""
    return node("const {SCRIPTS}=require('./tools/load.js');const o={};OMT_LEVELS.forEach((l,i)=>{if(SCRIPTS[i])o[l.name]=SCRIPTS[i]});console.log(JSON.stringify(o))")

BOTS = open(os.path.join(ROOT, 'tools', 'bots.js')).read() \
    .replace("const { FB } = require('./load.js');", "").replace("module.exports = { makeBot };", "window.makeBot = makeBot;")

# Wraps every bot so the script can see the simulation (__shot.S) and the bot's last input (__shot.q).
# The game asks for a bot per (level index, round); for a practice drill the "level" is 'p0'..'p3'.
HOOK = """
window.__shot = { S: null, q: null };
window.__li = name => { const i = OMT_LEVELS.findIndex(l => l.name === name); if (i < 0) throw new Error('no level called ' + name); return i; };
// practice drill 1 (Shoot): a striker with the ball in front of goal. Aim at the corner away from the keeper.
const DRILL = { p0: [{ kickAt: [21.6, 0], power: 0.85 }] };
__omt.setAuto((li, r) => {
  const name = typeof li === 'number' ? OMT_LEVELS[li].name : li;
  const sc = typeof li === 'number' ? (SCRIPTS[name] || [])[r] : (DRILL[li] || [])[r];
  if (!sc) { if (typeof li === 'number') throw new Error('no bot script for ' + name + ' round ' + r); return null; }
  const f = makeBot(sc);
  return S => { const q = f(S) || {}; __shot.S = S; __shot.q = q; return q; };
});
"""
QUIET = dict(sound=False, haptics=False, cover=True, practised=True, seenHow=True, seenDecoy=True)

class Game:
    """One page with the game in it and time under control."""
    def __init__(self, browser, css, dpr, scripts):
        self.browser, self.css, self.dpr, self.scripts, self.errors = browser, css, dpr, scripts, []

    async def open(self, save):
        w, h = self.css
        self.ctx = await self.browser.new_context(viewport={'width': w, 'height': h}, device_scale_factor=self.dpr, has_touch=True, locale='en-GB')
        self.page = p = await self.ctx.new_page()
        p.on('console', lambda m: self.errors.append(m.text) if m.type == 'error' else None)
        p.on('pageerror', lambda e: self.errors.append(str(e)))
        await p.clock.install(time=1795000000000)
        await p.add_init_script("try{localStorage.setItem('omt.v1', %s)}catch(e){}" % json.dumps(json.dumps(save)))
        await p.goto('file://' + os.path.join(GAME, 'index.html'))
        await p.evaluate("document.fonts.ready.then(() => 1)")
        await p.add_script_tag(content='(function(){' + BOTS + '})(); window.SCRIPTS=' + self.scripts + ';' + HOOK)
        await p.clock.pause_at(1795000002000)
        await self.run(300)
        return self

    async def run(self, ms):
        await self.page.clock.run_for(ms)

    async def until(self, what, pred, max_ms=45000):
        """Advance one frame at a time until the JavaScript expression is true."""
        t = 0
        while t < max_ms:
            if await self.page.evaluate('(() => { const S = __shot.S, I = __omt.info(); return !!(' + pred + '); })()'): return
            await self.page.clock.run_for(16); t += 16
        raise RuntimeError('never reached "%s" (%s); game is at %s' % (what, pred, json.dumps(await self.page.evaluate('__omt.info()'))))

    async def start(self, level, to_round=0):
        """Open a level's briefing, kick off, and let the bots play until the given round is in play."""
        await self.page.evaluate('__omt.start(__li(%s))' % json.dumps(level)); await self.run(300)
        await self.page.click('#go'); await self.run(50)
        await self.until('round %d of %s under way' % (to_round + 1, level), "I.round === %d && I.state === 'play'" % to_round)

    async def live_number(self):
        """Shirt number of the player being controlled now."""
        return await self.page.evaluate("(() => { const S = __shot.S; return S && S.live >= 0 ? S.level.att[S.live].num : null; })()")

    async def capture(self, path):
        await self.page.screenshot(path=path, animations='disabled')
        # a missing local file, or the Daily Move fetch from the live site when the machine is offline, is not a game error
        bad = [e for e in self.errors if 'ERR_FILE_NOT_FOUND' not in e and not e.startswith('Failed to load resource: net::ERR_')]
        if bad: raise RuntimeError('console errors while capturing: %s' % bad[:3])
        return await self.page.evaluate("(() => { const r = document.getElementById('cv').getBoundingClientRect(); return [r.top, r.bottom]; })()")

    async def close(self):
        await self.ctx.close()

def season_save(names):
    """Every fixture already won, with a mix of stars, so that winning the last fixture of a season ends that season."""
    pattern = [3, 2, 3, 2, 3, 3, 2]
    return dict(QUIET, done={n: {'stars': pattern[i % len(pattern)], 'time': 0, 'retries': [2, 5, 0, 7, 3][i % 5]} for i, n in enumerate(names)})

def career_save(names):
    """A believable early career: the first few fixtures won with a mix of stars, the next one waiting, the rest locked.
    No `time` is stored, so the game shows these stars as given instead of regrading them."""
    stars = [3, 2, 3]
    done = {names[i]: {'stars': s, 'time': 0, 'retries': 0} for i, s in enumerate(stars) if i < len(names) - 1}
    return dict(QUIET, done=done)

AIMING = "S && __shot.q && __shot.q.charging && S.ball.owner === S.live && S.status === 'play' && I.state === 'play'"

async def scene(n, g):
    """Drive game `g` to the moment for screenshot n. Returns the shirt number of the live player (or None)."""
    p = g.page
    if n == 1:      # the goal: last player has scored, GOAL stamp and confetti, earlier runs on the cloth
        await g.start(MOVE)
        await g.until('the goal', "I.state === 'goalhold'"); await g.run(620)
    elif n == 2:    # round one: the centre-back is aiming his pass, aim line and landing ring on the cloth
        await g.start(MOVE, 0)
        await g.until('the holder aiming', AIMING); await g.run(96)
        await g.until('still aiming', AIMING, 16)
    elif n == 3:    # round two: the first player replays his pass, the live one runs onto it
        await g.start(MOVE, 1)
        await g.until('the recorded pass on its way', "S && S.live === S.level.order[1] && S.ball.owner < 0 && S.ball.lastKicker >= 0 && S.liveKickTick < 0")
        await g.run(620)
        await g.until('still on its way', "S.ball.owner < 0 && S.liveKickTick < 0", 16)
    elif n == 4:    # round three: the target man has the ball in midfield; the defenders close in
        await g.start(MOVE, 2)
        await g.until('the target man on the ball', "S && S.live === S.level.order[2] && S.ball.owner === S.live"); await g.run(120)
    elif n == 5:    # last round: the finisher has the ball and is lining up the shot
        await g.start(MOVE, 3)
        await g.until('the finisher aiming', "S && S.live === S.level.order[3] && (" + AIMING + ")"); await g.run(64)
        await g.until('still aiming', AIMING, 16)
    elif n == 6:    # a decoy round: no ball for the live player, and his marker comes with him
        k = await p.evaluate("(() => { const l = OMT_LEVELS[__li(%s)]; return l.order.findIndex(a => l.att[a].role === 'decoy'); })()" % json.dumps(DECOY_MOVE))
        if k < 0: raise RuntimeError('%s has no decoy' % DECOY_MOVE)
        await g.start(DECOY_MOVE, k)
        await g.until('the decoy round', "S && S.role === 'decoy' && S.live === S.level.order[%d]" % k)
        # the decoy's whole round is his run (about a second); late in it his marker has followed him out of the middle
        await g.run(int(os.environ.get('OMT_DECOY_WAIT', '850')))
        await g.until('decoy still running', "S.role === 'decoy' && S.status === 'play' && I.state === 'play'", 16)
    elif n == 7:    # the fixture list
        await p.evaluate('__omt.home()'); await g.run(400)
        # scrolled just far enough to put the title at the top (the strip above it carries an in-game joke about the
        # price, and Google asks for no price wording in listing graphics)
        await p.evaluate("(() => { const s = document.getElementById('scroll'), m = document.querySelector('.mast-main'); if (s && m) s.scrollTop = Math.max(0, s.scrollTop + m.getBoundingClientRect().top - s.getBoundingClientRect().top); })()"); await g.run(100)
    elif n == 8:    # the first practice drill, with the coach talking: reached the way a player reaches it, from Options
        await p.evaluate('__omt.home()'); await g.run(300)
        await p.click('#bOpt'); await g.run(300)
        await p.click('#oPrac'); await g.run(400)        # the drill starts at once: there is no briefing page
        await g.until('the striker aiming', AIMING); await g.run(96)
        await g.until('still aiming', AIMING, 16)
    elif n == 9:    # the end-of-season report: win the last fixture of season one, then press the sheet's own button
        last = await p.evaluate("(() => { const s0 = OMT_LEVELS[0].season, k = s0 ? OMT_LEVELS.findIndex(l => l.season !== s0) : 4; return (k > 0 ? k : OMT_LEVELS.length) - 1; })()")
        await p.evaluate('__omt.start(%d)' % last); await g.run(300)
        await p.click('#go'); await g.run(50)
        await g.until('the result sheet', "I.state === 'goal'"); await g.run(1500)
        await p.click('#nx'); await g.run(900)
        await g.until('the season report', "I.state === 'season'")
    elif n == 10:   # the full-time replay, before the result sheet comes up: every run drawn, the ball on its way in
        await g.start(MOVE)
        await g.until('the replay', "I.state === 'replay'"); await g.run(int(os.environ.get('OMT_REPLAY_WAIT', '4200')))
        await g.until('still the replay', "I.state === 'replay'", 16)
        # the "Tap to skip" chip is a control, like the PASS button, which is left out of every pitch screenshot
        await p.add_style_tag(content='#skip{visibility:hidden !important}'); await g.run(16)
    return await g.live_number()

# ---------------------------------------------------------------------------------------------------------------
# finding the pitch's centre line in a capture
# ---------------------------------------------------------------------------------------------------------------
def _groups(xs, gap=3):
    out = []
    for x in xs:
        if out and x - out[-1][-1] <= gap: out[-1].append(x)
        else: out.append([x])
    return [float(np.mean(g)) for g in out]

def pitch_centre(im, rows=None):
    """x of the pitch's half-way line (the long axis), from the chalk lines between the goal line and the edge of the
    penalty area: penalty area, goal area and touchlines are all symmetrical about it. Each pair of lines proposes a
    centre; the one that the most lines agree with wins. `rows` limits the search to a band of the image (y0, y1)."""
    a = np.asarray(im.convert('RGB')).astype(int)
    y0, y1 = rows or (0, a.shape[0])
    a = a[y0:y1]
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    green = (g > r + 25) & (g > b + 5)
    white = (r > 200) & (g > 200) & (b > 185)
    W = a.shape[1]
    cloth = np.where(green[:, int(W * .2):int(W * .8)].mean(1) > .5)[0]
    if len(cloth) < 50: raise RuntimeError('no pitch found')
    top, bot = cloth.min(), cloth.max()
    across = [top + y for y in np.where(white[top:bot].mean(1) > .25)[0]]
    lines = [int(v) for v in _groups(across)]
    if len(lines) < 2: raise RuntimeError('pitch lines not found')
    found = None
    for h0, h1 in zip(lines, lines[1:]):          # each band between two lines across the pitch (the goal line, the
        if h1 - h0 < 60: continue                 # edges of the goal area and the penalty area, the cloth's border)
        v = _groups(np.where(white[h0 + 15:h1 - 15].mean(0) > .5)[0])
        for i in range(len(v)):
            for j in range(i + 1, len(v)):
                c = (v[i] + v[j]) / 2
                votes = sum(1 for x in v if any(abs(2 * c - x - y) <= 3 for y in v))
                # four lines agreeing (penalty area and goal area); or the two touchlines (a pair spanning most of the
                # width), for when the GOAL stamp and confetti cover the penalty area; or, under the drills' close
                # camera, the only two lines in the band, which are the sides of the penalty area
                if not (votes >= 4 or (votes >= 2 and (v[j] - v[i] > 0.7 * W or len(v) == 2))): continue
                if found is None or (votes, v[j] - v[i]) > (found[0], found[2]): found = (votes, c, v[j] - v[i])
    if not found: raise RuntimeError('pitch centre not found (lines across at %s)' % lines)
    return found[1]

def crop_pitch(raw, canvas, dpr, stage_w, stage_h):
    """The pitch part of a capture (no top bar, no button), cropped around the pitch's centre line to the stage's shape
    and scaled to it. Returns (image, centre found in the capture, crop left)."""
    im = Image.open(raw).convert('RGB')
    t, b = round((canvas[0] + CROP_TOP) * dpr), round(canvas[1] * dpr)
    cx = pitch_centre(im, (t, b))
    ch = b - t; cw = round(ch * stage_w / stage_h)
    left = round(cx - cw / 2)
    if left < 0 or left + cw > im.size[0]: raise RuntimeError('capture too narrow to centre the pitch (centre %.1f, crop %d of %d)' % (cx, cw, im.size[0]))
    out = im.crop((left, t, left + cw, b)).resize((stage_w, stage_h), Image.LANCZOS)
    return out, cx, left

# ---------------------------------------------------------------------------------------------------------------
# the page around the capture
# ---------------------------------------------------------------------------------------------------------------
def font_face(family, weight, file):
    data = base64.b64encode(open(os.path.join(GAME, 'fonts', file), 'rb').read()).decode()
    return '@font-face{font-family:"%s";font-weight:%d;src:url(data:font/woff2;base64,%s) format("woff2")}' % (family, weight, data)

# the D4 Two-tone wordmark exactly as the game draws it (one-man-team/js/brand.js, generated by tools/make-brand.py)
def _wordmark():
    src = open(os.path.join(GAME, 'js', 'brand.js'), encoding='utf-8').read()
    svg = re.search(r"line: '(<svg.*?</svg>)'", src).group(1)
    return re.sub(r' style="[^"]*"', '', svg, count=1)
WORDMARK = _wordmark()

FONTS = font_face('Anton', 400, 'anton-latin-400-normal.woff2') + \
    font_face('Barlow Condensed', 600, 'barlow-condensed-latin-600-normal.woff2') + \
    font_face('Barlow Condensed', 700, 'barlow-condensed-latin-700-normal.woff2')

def png_url(im):
    buf = io.BytesIO(); im.save(buf, 'PNG'); return 'data:image/png;base64,' + base64.b64encode(buf.getvalue()).decode()

def geometry(store, kind):
    """Band (caption), stage (game) and foot (pill / wordmark) heights in output px. On a page taller than 9:16 the
    stage keeps the Android shape and the spare height is shared between band and foot in the Android proportion."""
    W, H = store['w'], store['h']; u = W / 1080.0
    L = LAYOUT[kind]
    if kind == 'menu':
        band = round(L['band'] * H / 1920.0)
        return dict(band=band, stage=H - band, foot=0)
    stage = round((1920 - L['band'] - L['foot']) * u)
    rest = H - stage
    band = round(rest * L['band'] / (L['band'] + L['foot']))
    return dict(band=band, stage=stage, foot=rest - band)

def pill_html(pill):
    if pill is None: return ''
    if isinstance(pill, int):
        return '<div class="pill"><span>Control the</span><b class="disc">%d</b></div>' % pill
    return '<div class="pill text"><span>%s</span></div>' % pill

def page_html(store, kind, lines, stage_img, pill=None, size=None, sub_size=None):
    """The whole image as one HTML page at 1 CSS px = 1 output px. `u` is 1/1080 of the width."""
    W, H = store['w'], store['h']; u = W / 1080.0
    G = geometry(store, kind)
    px = lambda v: '%dpx' % round(v * u)
    if kind == 'menu':
        # the menu capture whole, as a plate with the game's ink border and hard ink shadow, centred on felt
        mt, mb = round(44 * u), round(64 * u)
        ph = G['stage'] - mt - mb; pw = round(ph * MENU_CSS[0] / MENU_CSS[1])
        stage = '<div class="stage felt"><div class="plate" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx"><img src="%s" alt=""></div></div>' % (
            (W - pw) // 2, mt, pw, ph, stage_img)
    else:
        stage = '<div class="stage"><img src="%s" alt=""></div>' % stage_img
    foot = ''
    if kind == 'hero': foot = '<div class="foot">%s</div>' % WORDMARK
    elif kind == 'pitch': foot = '<div class="foot">%s</div>' % pill_html(pill)
    sub = '<p id="sub">%s</p>' % ''.join('<span>%s</span>' % l for l in HERO_LINES) if kind == 'hero' else ''
    return """<!DOCTYPE html><html><head><meta charset="utf-8"><style>
%(fonts)s
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:%(W)dpx;height:%(H)dpx;overflow:hidden;background:%(paper)s}
body{position:relative;color:%(ink)s;font-family:"Barlow Condensed",sans-serif}
.band{position:absolute;left:0;right:0;top:0;height:%(band)dpx;display:flex;flex-direction:column;align-items:center;justify-content:center;
  padding:0 %(side)s;text-align:center}
h1{font-family:"Anton",Impact,sans-serif;font-weight:400;font-size:%(size)s;line-height:1.06;letter-spacing:.01em;text-transform:uppercase;white-space:nowrap;color:%(ink)s}
h1 span{display:block}
#sub span{display:block}
#sub{margin-top:%(subgap)s;font-weight:700;font-size:%(subsize)s;line-height:1.1;letter-spacing:.03em;text-transform:uppercase;white-space:nowrap;color:%(ink)s}
.stage{position:absolute;left:0;right:0;top:%(band)dpx;height:%(stage)dpx;border-block:%(rule)s solid %(ink)s;overflow:hidden;background:%(felt)s}
.stage>img{display:block;width:100%%;height:100%%}
.plate{position:absolute;border:%(pb)s solid %(ink)s;border-radius:%(pr)s;overflow:hidden;box-shadow:%(ps)s %(ps)s 0 %(ink)s;background:%(paper)s}
.plate img{display:block;width:100%%;height:100%%}
.foot{position:absolute;left:0;right:0;top:%(foottop)dpx;height:%(foot)dpx;display:flex;align-items:center;justify-content:center}
.foot svg{display:block;height:%(wmh)s;width:auto;color:%(ink)s}
/* the "CONTROL THE n" pill from the v6 clips (clipwork/ctl): paper, ink edge, hard ink shadow, the shirt in a tomato disc */
.pill{display:flex;align-items:center;gap:%(pg)s;height:%(ph)s;padding:0 %(pr2)s 0 %(pl)s;background:%(paper)s;border:%(pbw)s solid %(ink)s;
  border-radius:%(ph)s;box-shadow:%(psh)s %(psh)s 0 %(ink)s}
.pill.text{padding:0 %(pl)s}
.pill span{font-weight:700;font-size:%(pf)s;line-height:1;letter-spacing:.03em;text-transform:uppercase;color:%(ink)s;padding-top:%(pt)s}
.disc{display:flex;align-items:center;justify-content:center;width:%(dd)s;height:%(dd)s;border-radius:50%%;background:%(tomato)s;
  box-shadow:0 0 0 %(r1)s %(mustard)s,0 0 0 %(r2)s %(ink)s;font-family:"Anton";font-weight:400;font-size:%(df)s;line-height:1;color:%(paper)s;padding-top:%(dpt)s}
</style></head><body>
<div class="band"><h1 id="cap">%(lines)s</h1>%(sub)s</div>
%(stage_html)s
%(foot_html)s
</body></html>""" % dict(
        fonts=FONTS, W=W, H=H, paper=PAPER, ink=INK, felt=FELT, tomato=TOMATO, mustard=MUSTARD,
        band=G['band'], stage=G['stage'], foot=G['foot'], foottop=G['band'] + G['stage'],
        side=px(40), size='%dpx' % (size or round(100 * u)), subsize='%dpx' % (sub_size or round(50 * u)), subgap=px(20),
        rule=px(5), pb=px(5), pr=px(14), ps=px(12), wmh=px(84),
        pg=px(24), ph=px(132), pl=px(48), pr2=px(18), pbw=px(6), psh=px(9), pf=px(70), pt=px(4),
        dd=px(94), r1=px(8), r2=px(12), df=px(64), dpt=px(2),
        lines=''.join('<span>%s</span>' % l for l in lines), sub=sub, stage_html=stage, foot_html=foot)

BLANK = 'data:image/png;base64,' + base64.b64encode(b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01\x08\x06\x00\x00\x00\x1f\x15\xc4\x89\x00\x00\x00\rIDATx\x9cc\xf8\x0f\x00\x00\x01\x01\x00\x05\x18\xd8N\x00\x00\x00\x00IEND\xaeB`\x82').decode()

async def fit(browser, store, shots, hero):
    """The largest caption size at which every caption of the group fits the width (with the side margin) and the band
    (with a top and bottom margin). One size for all the step captions; the hero gets its own, and its explaining line
    is sized with it."""
    W = store['w']; u = W / 1080.0
    page = await browser.new_page(viewport={'width': W, 'height': store['h']})
    size = round((132 if hero else 118) * u)
    while size > 40:
        ok = True
        for n, slug, kind, lines, pill, alt in shots:
            sub = round(size * 0.56) if hero else None
            await page.set_content(page_html(store, kind, lines, BLANK, pill, size, sub))
            await page.evaluate("document.fonts.ready.then(() => 1)")
            m = await page.evaluate("""(() => { const b = document.querySelector('.band').getBoundingClientRect();
              const els = [...document.querySelectorAll('#cap span, #sub span')].map(e => { const r = document.createRange(); r.selectNodeContents(e); return r.getBoundingClientRect(); });
              const top = Math.min(...els.map(r => r.top)), bot = Math.max(...els.map(r => r.bottom)), w = Math.max(...els.map(r => r.width));
              return { w, top, bot, bt: b.top, bb: b.bottom }; })()""")
            if m['w'] > W - 2 * round(56 * u) or m['top'] < m['bt'] + round(30 * u) or m['bot'] > m['bb'] - round(30 * u) \
               or ('max_text' in store and m['bot'] - m['top'] > store['max_text'] * store['h']): ok = False; break
        if ok: break
        size -= 2
    await page.close()
    return size

async def compose(browser, store, kind, lines, stage_img, pill, size, sub, out):
    page = await browser.new_page(viewport={'width': store['w'], 'height': store['h']}, device_scale_factor=1)
    await page.set_content(page_html(store, kind, lines, stage_img, pill, size, sub))
    await page.evaluate("document.fonts.ready.then(() => 1)")
    await page.evaluate("Promise.all([...document.images].map(i => i.decode ? i.decode().catch(() => 0) : 0))")
    # where the text really is: for the 20 % check
    box = await page.evaluate("""(() => { const els = [...document.querySelectorAll('#cap span, #sub span')].map(e => { const r = document.createRange(); r.selectNodeContents(e); return r.getBoundingClientRect(); });
      return [Math.min(...els.map(r => r.top)), Math.max(...els.map(r => r.bottom))]; })()""")
    tmp = out + '.tmp.png'
    await page.screenshot(path=tmp, full_page=False)
    await page.close()
    im = Image.open(tmp).convert('RGB')                             # 24-bit, no alpha: both stores refuse transparency
    assert im.size == (store['w'], store['h']), im.size
    im.save(out, 'PNG', optimize=True); os.remove(tmp)
    return box

def overview(files, out, title_w=300, thumb_w=220, cols=None):
    """Not for upload. Top: the set at listing size. Bottom: the same at about the width Google Play shows a screenshot
    in search results (220 px), to check that the captions still read."""
    ims = [Image.open(f).convert('RGB') for f in files]; w, h = ims[0].size
    pad = 16; cols = cols or len(ims)
    big = [im.resize((title_w, round(h * title_w / w)), Image.LANCZOS) for im in ims]
    small = [im.resize((thumb_w, round(h * thumb_w / w)), Image.LANCZOS) for im in ims]
    rows = (len(ims) + cols - 1) // cols
    bw = cols * (title_w + pad) + pad
    bh = rows * (big[0].size[1] + pad) + pad
    sw = len(ims) * (thumb_w + pad) + pad
    sheet = Image.new('RGB', (max(bw, sw), bh + small[0].size[1] + 2 * pad), '#FFFFFF')
    for i, im in enumerate(big): sheet.paste(im, (pad + (i % cols) * (title_w + pad), pad + (i // cols) * (im.size[1] + pad)))
    for i, im in enumerate(small): sheet.paste(im, (pad + i * (thumb_w + pad), bh + pad))
    sheet.save(out)

async def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--only', default='', help='comma-separated screenshot numbers')
    ap.add_argument('--store', default='', choices=['', 'android', 'ios'])
    ap.add_argument('--sheet', action='store_true', help='also write an overview sheet per store (preview only)')
    ap.add_argument('--keep-raw', default='', help='folder to keep the untouched captures in')
    a = ap.parse_args()
    only = {int(x) for x in a.only.split(',') if x.strip()}
    for _, _, _, lines, _, alt in SHOTS:
        assert len(alt) <= 140, 'alt text over 140 characters (%d): %s' % (len(alt), alt)
        assert not alt.lower().startswith('image of')
    scripts = bot_scripts()
    names = json.loads(node("require('./tools/load.js');console.log(JSON.stringify(OMT_LEVELS.map(l=>l.name)))"))
    rawdir = a.keep_raw or tempfile.mkdtemp(prefix='omt-shots-'); os.makedirs(rawdir, exist_ok=True)
    index = {}
    if os.path.exists(os.path.join(OUT, 'index.json')): index = json.load(open(os.path.join(OUT, 'index.json')))
    async with async_playwright() as pw:
        browser = await pw.chromium.launch()
        for name, store in STORES.items():
            if a.store and a.store != name: continue
            W, H = store['w'], store['h']
            shots = [s for s in SHOTS if s[0] <= store['count']]
            outdir = os.path.join(OUT, name); os.makedirs(outdir, exist_ok=True)
            keep = {'%02d-%s.png' % (s[0], s[1]) for s in shots}
            if not only:                      # files from an earlier set (other names) would otherwise stay behind
                for f in os.listdir(outdir):
                    if f.endswith('.png') and f not in keep: os.remove(os.path.join(outdir, f))
            hero_size = await fit(browser, store, [s for s in shots if s[2] == 'hero'], True)
            step_size = await fit(browser, store, [s for s in shots if s[2] != 'hero'], False)
            step_size = min(step_size, round(hero_size * 0.94))     # the hero always carries the biggest type
            old = {e['file']: e for e in index.get(name, {}).get('screenshots', [])}
            entries = []
            for n, slug, kind, lines, pill, alt in shots:
                rel = '%s/%02d-%s.png' % (name, n, slug); out = os.path.join(OUT, rel)
                if only and n not in only:
                    if rel in old: entries.append(old[rel])
                    continue
                css = MENU_CSS if kind == 'menu' else REPLAY_CSS if slug == 'replay' else PITCH_CSS
                raw = os.path.join(rawdir, '%s-%02d.png' % (name, n))
                save = career_save(names) if n == 7 else season_save(names) if n == 9 else dict(QUIET, done={}, all=True)
                g = await Game(browser, css, store['dpr'], scripts).open(save)
                try:
                    live = await scene(n, g)
                    canvas = await g.capture(raw)
                finally: await g.close()
                if isinstance(pill, int) and live != pill:
                    raise RuntimeError('screenshot %d says CONTROL THE %d but the live player is %s' % (n, pill, live))
                G = geometry(store, kind); meas = {}
                if kind == 'menu':
                    stage_img = png_url(Image.open(raw).convert('RGB'))
                else:
                    img, cx, left = crop_pitch(raw, canvas, store['dpr'], W, G['stage'])
                    stage_img = png_url(img)
                    meas['capture_pitch_centre_x'] = round(cx, 1)
                size = hero_size if kind == 'hero' else step_size
                sub = round(size * 0.56) if kind == 'hero' else None
                box = await compose(browser, store, kind, lines, stage_img, pill, size, sub, out)
                im = Image.open(out); assert im.mode == 'RGB' and im.size == (W, H)
                assert os.path.getsize(out) < 8 * 1024 * 1024
                text_share = (box[1] - box[0]) / H
                # Google: taglines "should not take up more than 20% of the image" (measured on the text, top of the first
                # line to the bottom of the last). Apple sets no such limit; the iPhone page is taller, so its type is bigger.
                if name == 'android': assert text_share <= 0.20, 'screenshot %d: text is %.1f%% of the height' % (n, 100 * text_share)
                if kind != 'menu':
                    c = pitch_centre(im, (G['band'], G['band'] + G['stage']))
                    off = c - W / 2.0
                    if abs(off) > 2: raise RuntimeError('screenshot %d: pitch is %.1f px off centre' % (n, off))
                    meas.update(pitch_centre_x=round(c, 1), off_centre_px=round(off, 1))
                print('%-8s %02d  %dx%d  %5d KB  caption %dpx  text %.1f%%  %s  %s' % (name, n, W, H, os.path.getsize(out) // 1024, size, 100 * text_share,
                      ('pitch centre %+.1f px' % meas['off_centre_px']) if 'off_centre_px' in meas else 'menu plate', ' / '.join(lines).upper()))
                entries.append(dict(file=rel, caption=' '.join(lines).upper(), sub=' '.join(HERO_LINES).upper() if kind == 'hero' else None,
                                    pill=('CONTROL THE %d' % pill) if isinstance(pill, int) else (pill.upper() if pill else None),
                                    alt=alt, alt_chars=len(alt), width=W, height=H, caption_block_px=G['band'],
                                    caption_block_share=round(G['band'] / H, 3), text_share=round(text_share, 3), caption_type_px=size, **meas))
            index[name] = dict(size='%d x %d' % (W, H), design='v2, 3 Dec 2026', screenshots=entries)
            if a.sheet:
                files = [os.path.join(OUT, e['file']) for e in entries if os.path.exists(os.path.join(OUT, e['file']))]
                overview(files, os.path.join(OUT, 'preview-%s.png' % name), cols=4 if len(files) <= 8 else 5)
        await browser.close()
    json.dump(index, open(os.path.join(OUT, 'index.json'), 'w'), indent=2); open(os.path.join(OUT, 'index.json'), 'a').write('\n')
    print('wrote', os.path.relpath(OUT, ROOT))

if __name__ == '__main__':
    asyncio.run(main())
