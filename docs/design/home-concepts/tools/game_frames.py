"""Real in-game frames for the first-session storyboard (360x780, DPR 3)."""
import json, sys
from playwright.sync_api import sync_playwright
out = sys.argv[1]
JOBS = [
  ('sb-2-drill1.png', {'cover': True}, "__omt.practice(0)", 1600),
  ('sb-3-drill4.png', {'cover': True}, "__omt.practice(3)", 1600),
  ('sb-4-fixture1-brief.png', {'cover': True, 'practised': True}, "__omt.start(0)", 900),
  ('sb-8-daily-brief.png', {'cover': True, 'practised': True, 'ids': 1, 'done': {('c%02d' % i): {'stars': 2, 'time': 9, 'retries': 1} for i in range(1, 5)}}, "__omt.setToday('2026-12-23'); __omt.daily(24)", 900),
]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    for name, save, js, wait in JOBS:
        ctx = b.new_context(viewport={'width': 360, 'height': 780}, device_scale_factor=3, has_touch=True)
        pg = ctx.new_page()
        pg.add_init_script("localStorage.setItem('omt.v1', JSON.stringify(%s));" % json.dumps(save))
        pg.goto('http://localhost:8765/one-man-team/', wait_until='networkidle')
        pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(400)
        pg.evaluate(js); pg.wait_for_timeout(wait)
        pg.screenshot(path=out + '/' + name); print('wrote', name)
        ctx.close()
    b.close()
