"""Snap concept mock-ups at 360x780 CSS px, DPR 3.
usage: python3 snap.py out.png url [js_to_run_before_snap] [ ... more pairs as out url js ]"""
import sys
from playwright.sync_api import sync_playwright

args = sys.argv[1:]
jobs = [args[i:i + 3] for i in range(0, len(args), 3)]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    ctx = b.new_context(viewport={'width': 360, 'height': 780}, device_scale_factor=3)
    pg = ctx.new_page()
    for job in jobs:
        out, url = job[0], job[1]
        js = job[2] if len(job) > 2 else ''
        pg.goto(url, wait_until='networkidle')
        pg.evaluate('document.fonts.ready')
        if js and js != '-':
            pg.evaluate(js)
        pg.wait_for_timeout(300)
        pg.screenshot(path=out)
        print('wrote', out)
    b.close()
