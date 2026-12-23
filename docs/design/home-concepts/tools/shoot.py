"""Capture One-Man Team home states at 360x780 CSS px, DPR 3.
usage: python3 shoot.py <base_url> <out_prefix> [extra_js]
Writes <out_prefix>-season1.png and <out_prefix>-season4.png (and -season4-scrolled.png)."""
import sys, json
from playwright.sync_api import sync_playwright

base, out = sys.argv[1], sys.argv[2]
LEVEL_IDS_JS = "window.__ids = (window.OMT_LEVELS||[]).map(l=>l.id)"

def state_js(kind):
    if kind == 'season1':
        # new player: first fixture won (cover seen), daily still locked
        return "{done:{c01:{stars:2,time:9.1,retries:3}},ids:1,cover:true,practised:true,seenHow:true}"
    done = {('c%02d' % i): {'stars': [3, 2, 3, 1, 2, 3, 3, 2][i % 8], 'time': 8.0, 'retries': 2} for i in range(1, 21)}
    daily = {'2026-12-21': {'t': 11.2, 'st': 2, 'takes': 4}, '2026-12-22': {'t': 9.8, 'st': 3, 'takes': 6}}
    return json.dumps({'done': done, 'ids': 1, 'cover': True, 'practised': True, 'seenHow': True, 'daily': daily})

with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    for kind in ['season1', 'season4']:
        ctx = b.new_context(viewport={'width': 360, 'height': 780}, device_scale_factor=3)
        pg = ctx.new_page()
        pg.add_init_script("localStorage.setItem('omt.v1', JSON.stringify(%s));" % state_js(kind))
        pg.goto(base, wait_until='networkidle')
        pg.evaluate("window.__omt && (__omt.setToday('2026-12-23'), __omt.home())")
        pg.wait_for_timeout(700)
        pg.screenshot(path=f'{out}-{kind}.png')
        if len(sys.argv) > 3:
            pg.evaluate(sys.argv[3]); pg.wait_for_timeout(400)
            pg.screenshot(path=f'{out}-{kind}-b.png')
        ctx.close()
    b.close()
