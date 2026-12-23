"""Compose the presentation boards from the concept screenshots (tools/board.html, DPR 1, max 2400 px wide)."""
import json, urllib.parse, pathlib
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
BOARDS = {
  'board-A': dict(strip='Concept A', title='A · <i>Matchday hub</i>', w=600,
    lede='One page in a fixed order. Today’s two tickets always come first: the Daily Move and the next fixture. Finished seasons fold into one honours line, so the season being played sits straight below Today and the page never needs to jump. Every season still to come is listed underneath, greyed.',
    shots=[dict(img='concept-A-season1.png', tag='New', cap='Season 1, Daily Move locked', note='The Daily Move already has its slot. Dashed and greyed, it says how many wins it takes to open.'),
           dict(img='concept-A-season4.png', tag='Returning', red=1, cap='Season 4, Daily Move open', note='Same place, now live: gaffer time, your best, the week. Seasons 1 to 3 are one line of stamps.'),
           dict(img='concept-A-season4-scrolled.png', tag='Scrolled', cap='Season 4, scrolled', note='Below: the season being played, then seasons 5 to 8 with every fixture greyed and locked.')]),
  'board-B': dict(strip='Concept B', title='B · <i>Today, Fixtures, Club</i>', w=600,
    lede='Three tabs at the foot of the screen, like the index tabs of a programme. The app always opens on Today: the Daily Move, the next fixture and the whole campaign as eight squares. Fixtures holds every season and fixture, opening on the one being played. Club is Options now, and the club office later.',
    shots=[dict(img='concept-B-season1.png', tag='New', cap='Today tab, season 1', note='The Daily Move ticket is in place from day one, dashed, with the wins needed to open it.'),
           dict(img='concept-B-season4.png', tag='Returning', red=1, cap='Today tab, season 4', note='Daily Move with this week, the next fixture, and seasons 1 to 8 at a glance: done, current, to come.'),
           dict(img='concept-B-season4-fixtures.png', tag='Tab 2', cap='Fixtures tab, season 4', note='Opens on season 4 with its heading pinned; seasons 5 to 8 greyed below. A dot on Today means the daily is waiting.')]),
  'board-C': dict(strip='Concept C', title='C · <i>Cover and contents</i>', w=600,
    lede='The home is today’s issue of the programme. The front page never scrolls: the next fixture is the cover story on the felt, and the Daily Move is always the first item “in this issue”. Turn the page for the contents: the whole campaign, every season and fixture, set like a programme’s contents list.',
    shots=[dict(img='concept-C-season1.png', tag='New', cap='Front page, season 1', note='The Daily Move row is there, locked, from the first day. The season row shows all eight seasons, seven greyed.'),
           dict(img='concept-C-season4.png', tag='Returning', red=1, cap='Front page, season 4', note='Issue 24: the cover story is fixture 21, the Daily Move sits in the same row as always, with the week.'),
           dict(img='concept-C-season4-contents.png', tag='Page 2', cap='Contents page, season 4', note='Every fixture listed with dotted leaders: stars for won, the next one marked, every one still to come greyed.')]),
  'overview': dict(strip='Season 4, returning player', title='Three concepts, <i>side by side</i>', w=680,
    lede='The same save in each: fixtures 1 to 20 won, Wednesday 23 December, Daily Moves won on Monday and Tuesday. In all three the Daily Move has one fixed place that never depends on progress, and every season still to come is visible, greyed.',
    shots=[dict(img='concept-A-season4.png', tag='A', cap='Matchday hub', note='One page, fixed order. Today first; seasons below.'),
           dict(img='concept-B-season4.png', tag='B', red=1, cap='Today, Fixtures, Club', note='Tab bar. Today is the default; the campaign has its own tab.'),
           dict(img='concept-C-season4.png', tag='C', cap='Cover and contents', note='Front page that never scrolls; the campaign is the contents page.')]),
}
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    pg = b.new_page(viewport={'width': 2400, 'height': 1000}, device_scale_factor=1)
    for name, d in BOARDS.items():
        pg.goto((HERE / 'board.html').as_uri() + '?d=' + urllib.parse.quote(json.dumps(d)))
        pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300)
        box = pg.locator('body').bounding_box()
        pg.set_viewport_size({'width': int(box['width']) + 1, 'height': int(box['height']) + 1})
        pg.screenshot(path=str(HERE.parent / (name + '.png')), full_page=True)
        print(name, int(box['width']), int(box['height']))
        pg.set_viewport_size({'width': 2400, 'height': 1000})
    b.close()
