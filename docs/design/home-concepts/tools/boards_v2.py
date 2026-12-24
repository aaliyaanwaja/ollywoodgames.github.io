"""v2 boards: the daily-led cover states and the first-session storyboard."""
import json, urllib.parse, pathlib
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent
B = {
 'v2/storyboard-first-session': dict(strip='Concept C v2 · first session', title='A new player’s <i>first session</i>', w=520, maxw=2216,
  lede='From first open to the first Daily Move. The cover always leads with the next thing to learn; the Daily Move only takes the cover once season 1 has taught every idea it uses (3 to 5 players, offside, the third man, decoys).',
  shots=[
   dict(img='v2/v2-1-new-first-open.png', tag='1', cap='First open: Issue No. 1', note='The cover story is the description. One button: Start the drills. Daily Move shown locked.'),
   dict(img='v2/sb-2-drill1.png', tag='2', cap='Drill 1, Shoot', note='The coach card talks through every touch. A miss restarts the drill at once.'),
   dict(img='v2/sb-3-drill4.png', tag='3', cap='Drill 4, The rewind', note='The idea of the game: play the pass, then be the player it is for.'),
   dict(img='v2/sb-4-fixture1-brief.png', tag='4', cap='Straight into fixture 1', note='No home screen in between. Fixtures 1 to 4 keep their coach prompts.'),
   dict(img='v2/v2-2-new-after-drills.png', tag='5', red=1, cap='Home, mid season 1', note='The next fixture is still the cover. The Daily Move row fills a meter: 1 of 4.'),
   dict(img='v2/v2-unlock-page.png', tag='6', cap='Season 1 won: unlock page', note='Shown once, after the season certificate. How it works in four lines.'),
   dict(img='v2/v2-season2-first-daily.png', tag='7', red=1, cap='The Daily Move takes the cover', note='From now on it leads every day. Next fixture moves to row 1; Kick off stays.'),
   dict(img='v2/sb-8-daily-brief.png', tag='8', cap='Daily Move brief', note='The usual brief: line-up, gaffer time, unlimited takes, help when stuck.')]),
 'v2/board-C-v2-states': dict(strip='Concept C v2 · four states', title='C v2 · <i>the Daily Move on the cover</i>', w=520, maxw=2216,
  lede='The cover story is today’s lead. While a player is still learning it is the next step (drills, then fixtures 1 to 4). From the end of season 1 it is the Daily Move, every day, in the same place. The next fixture is row 1 of “In this issue”, and the Kick off dock always plays the next fixture.',
  shots=[
   dict(img='v2/v2-1-new-first-open.png', tag='New', cap='First open', note='Description and drills; Daily Move locked in its row.'),
   dict(img='v2/v2-2-new-after-drills.png', tag='New', cap='After the drills, mid season 1', note='Next fixture leads; the daily meter shows 1 of 4 wins.'),
   dict(img='v2/v2-3-season4-daily-open.png', tag='Season 4', red=1, cap='Daily not yet played', note='Daily Move on the cover with gaffer time and the week.'),
   dict(img='v2/v2-4-season4-daily-won.png', tag='Season 4', red=1, cap='Daily won today', note='Stamped with the time and stars; the week ticks; Kick off leads on.')]),
}
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    pg = b.new_page(viewport={'width': 2400, 'height': 1000})
    for name, d in B.items():
        pg.goto((HERE / 'board.html').as_uri() + '?d=' + urllib.parse.quote(json.dumps(d)))
        pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300)
        box = pg.locator('body').bounding_box()
        pg.set_viewport_size({'width': int(box['width']) + 1, 'height': int(box['height']) + 1})
        pg.screenshot(path=str(HERE.parent / (name + '.png')), full_page=True); print(name, int(box['width']), int(box['height']))
        pg.set_viewport_size({'width': 2400, 'height': 1000})
    b.close()
