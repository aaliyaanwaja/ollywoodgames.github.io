# One-Man Team: Google Play listing (first release, 1.0.0)

Rewritten 3 December 2026 for the first Google Play release. It replaces the 21 November text in full. Base: the
approved copy drafts in `docs/marketing/2026-11-30-copy-drafts.md`, with these changes:

- **No price or monetisation claims.** No "free", no "no download", no "no adverts", no "no purchases". Monetisation
  is not decided, and "free" in a listing is price language Google asks developers to avoid. The drafts' "retries
  cost nothing" is also gone, for the same reason.
- **Fixed inaccuracies:** no corners or free kicks (the current 60 fixtures have none); the campaign is a mix of
  hand-built and generated moves (`docs/foundation/21-campaign-v2.md`: the four opening fixtures and the owner's favourites are kept, the rest are generated); the Daily Move
  needs a connection after its first 90 days (bundled from 30 Nov 2026 to 27 Feb 2027; later months are fetched from
  onemanteam.app); "plays without a connection" is no longer claimed.
- **Tagline** "Control every player. One at a time." opens the short description and the full description, and is
  the caption on screenshot 1.

Every counted text below is checked by `python3 scripts/count-listing.py` (`--strict` also checks the "60" claim
against the levels the game loads). It fails if a text is over its limit or the number printed under it is stale.

## Title

<!-- count:play_title limit=30 unit=chars -->
```text
One-Man Team: Football Puzzle
```

**29 of 30 characters.**

Unchanged. The name alone does not say football, and "football game" would promise full matches.

## Short description

<!-- count:play_short limit=80 unit=chars -->
```text
Control every player. One at a time. Play the pass, then run onto it yourself.
```

**78 of 80 characters.**

## Full description

<!-- count:play_full limit=4000 unit=chars -->
```text
Control every player. One at a time.

One-Man Team is a football game about one attacking move, and you play every part of it.

Play the pass. Then the clock rewinds and you are the team-mate running onto it, while your first player repeats exactly what you did. Then the next player, and the next, up to five, until the last one scores.

The defenders aren't recorded. They react live to every run you add, so each new player changes the picture.

HOW IT PLAYS
• One move per fixture, 5 to 15 seconds long.
• Portrait, two thumbs: one runs, the other aims and sets the power.
• Get it wrong and you replay that one player, not the whole move.
• Some players never touch the ball. Their job is to drag a defender away.
• You can be caught offside by your own earlier pass. It is as annoying as it sounds.

START WITH THE DRILLS
Four short practice drills come before the first fixture: shoot, run and shoot, pass, and the rewind. Miss, and you simply go again.

60 FIXTURES, EIGHT SEASONS
Through balls, cut-backs, third-man runs, counter-attacks and more, as a small club fights its way up the leagues. A mix of hand-built moves and moves generated to the same rules.

THE DAILY MOVE
One new move every day, the same for everyone. Beat the gaffer's time and share your result. It opens after the first season. The first 90 days of moves come with the game; after that, new ones download from onemanteam.app, so the Daily Move needs a connection now and then.

STUCK?
Retry as often as you like. Stars are for how quick the finished move is, not how many tries it took. Extra seconds and slow aim are there if you want them, and after enough tries you can move on and come back later.

THE REPLAY
When the last player scores, the whole move plays back with every run drawn on the pitch. All of it is yours, including the bits that looked like luck.

HOW IT LOOKS
Tabletop football figures on a felt pitch, with menus printed like a matchday programme: cream paper, navy ink and ticket stubs for fixtures.

GOOD TO KNOW
• No account needed. Your progress is saved on your device.
• No real clubs, leagues or players.
• No match engine deciding things behind your back. If the pass was bad, it was your pass.
• Made by one person in Johannesburg.
```

**2244 of 4,000 characters.**

The first line is the tagline because Google shows the opening of the description above the fold.

## Release notes ("What's new") for version 1.0.0

<!-- count:play_release_notes limit=500 unit=chars -->
```text
First release. 60 fixtures across eight seasons, four practice drills and a new Daily Move every day. Control every player. One at a time.
```

**138 of 500 characters.**

Play Console asks for release notes per language inside each release (Test and release, the track, Create new release,
"Release notes"). Paste this between the `<en-GB>` tags it pre-fills. The same text works for every track, so
internal, closed and production releases can share it.

## English (United States) translation

Add English (United States) as a translation so the US store says soccer. Short description and full description:

<!-- count:play_title_us limit=30 unit=chars -->
```text
One-Man Team: Soccer Puzzle
```

**27 of 30 characters.**

<!-- count:play_short_us limit=80 unit=chars -->
```text
Control every player. One at a time. Play the pass, then run onto it yourself.
```

**78 of 80 characters.**

<!-- count:play_full_us limit=4000 unit=chars -->
```text
Control every player. One at a time.

One-Man Team is a soccer game about one attacking move, and you play every part of it.

Play the pass. Then the clock rewinds and you are the teammate running onto it, while your first player repeats exactly what you did. Then the next player, and the next, up to five, until the last one scores.

The defenders aren't recorded. They react live to every run you add, so each new player changes the picture.

HOW IT PLAYS
• One move per fixture, 5 to 15 seconds long.
• Portrait, two thumbs: one runs, the other aims and sets the power.
• Get it wrong and you replay that one player, not the whole move.
• Some players never touch the ball. Their job is to drag a defender away.
• You can be caught offside by your own earlier pass. It is as annoying as it sounds.

START WITH THE DRILLS
Four short practice drills come before the first fixture: shoot, run and shoot, pass, and the rewind. Miss, and you simply go again.

60 FIXTURES, EIGHT SEASONS
Through balls, cutbacks, third-man runs, counterattacks and more, as a small club fights its way up the leagues. A mix of hand-built moves and moves generated to the same rules.

THE DAILY MOVE
One new move every day, the same for everyone. Beat the coach's time and share your result. It opens after the first season. The first 90 days of moves come with the game; after that, new ones download from onemanteam.app, so the Daily Move needs a connection now and then.

STUCK?
Retry as often as you like. Stars are for how quick the finished move is, not how many tries it took. Extra seconds and slow aim are there if you want them, and after enough tries you can move on and come back later.

THE REPLAY
When the last player scores, the whole move plays back with every run drawn on the field. All of it is yours, including the bits that looked like luck.

HOW IT LOOKS
Tabletop soccer figures on a felt field, with menus printed like a matchday program: cream paper, navy ink and ticket stubs for fixtures.

GOOD TO KNOW
• No account needed. Your progress is saved on your device.
• No real clubs, leagues or players.
• No match engine deciding things behind your back. If the pass was bad, it was your pass.
• Made by one person in Johannesburg.
```

**2234 of 4,000 characters.**

The game itself says "gaffer"; the US text says "coach" only in the store copy.

## Category, tags and contact details

| Field (Play Console) | Value |
| --- | --- |
| App or game | Game |
| Category | Sports |
| Tags (Store settings, Manage tags; up to five, chosen from Google's list) | Football (soccer), Sports, Puzzle, Casual, Single player. Pick the nearest names the list offers; it changes from time to time. |
| Email address (shown publicly) | `ollywoodgames@gmail.com` |
| Website | `https://onemanteam.app/` |
| Phone | Leave empty (optional) |
| Privacy policy | `https://onemanteam.app/privacy.html` (entered under App content, not here) |

Sports rather than Puzzle: it is where football searches lead, and "Puzzle" is already in the title.

## Graphics

| Asset | File | Format |
| --- | --- | --- |
| App icon | `app/store/play-icon-512.png` | 512 by 512, 32-bit PNG |
| Feature graphic | `app/store/feature-graphic-1024x500.png` | 1024 by 500, 24-bit PNG, D4 Two-tone wordmark (regenerated 3 Dec 2026 by `npm run art`, byte-identical to the committed file) |
| Phone screenshots | `app/store/screenshots/android/01` to `08` | 1080 by 1920 (9:16), 24-bit PNG, no alpha |
| 7-inch and 10-inch tablet, Chromebook screenshots | none | Optional on Play (see below) |

Google's preview-assets page (read 3 Dec 2026): screenshots are JPEG or 24-bit PNG without alpha, each side 320 to
3,840 pixels, long side at most twice the short side; at least two screenshots are needed to publish; tablets and
Chromebooks "can" have up to eight each, at 1,080 to 7,680 pixels; a feature graphic of 1024 by 500 is required. For
a game to be eligible for Google's recommendation formats it needs at least three 9:16 portrait (or 16:9 landscape)
screenshots of at least 1080 pixels. The eight phone screenshots meet that. Tablet screenshots are not required, so
none are made: the game is portrait and phone-first. If the owner later wants a large-screen listing, run the
screenshot script with a tablet entry in `STORES`.

Screenshots in upload order, with the alt text to paste (Google's limit is 140 characters; the script checks it):

| # | File | Caption on it | Under the pitch | Alt text | Alt length |
| --- | --- | --- | --- | --- | --- |
| 1 | `screenshots/android/01-goal.png` | CONTROL EVERY PLAYER. ONE AT A TIME. + PLAY THE PASS, REWIND, RUN ONTO IT. THE LAST PLAYER SCORES. | D4 wordmark | The last player scores on a felt pitch with confetti, and the runs of his three earlier team-mates are drawn in chalk | 117 |
| 2 | `screenshots/android/02-pass.png` | FIRST, PLAY THE PASS | CONTROL THE 5 | The first player, a centre-back, aims a pass into space, with the aim line and the landing ring on the pitch | 108 |
| 3 | `screenshots/android/03-rewind.png` | REWIND. RUN ONTO YOUR OWN PASS | CONTROL THE 6 | A second player runs onto the pass while the first player replays his recorded part | 83 |
| 4 | `screenshots/android/04-defenders.png` | DEFENDERS REACT TO EVERY RUN | CONTROL THE 9 | The target man takes the ball in midfield while the defenders, who are never recorded, close in on him | 102 |
| 5 | `screenshots/android/05-shot.png` | THE LAST PLAYER SCORES | CONTROL THE 11 | The last player lines up a shot at goal, with the runs and passes of his three earlier team-mates drawn on the pitch | 116 |
| 6 | `screenshots/android/06-decoy.png` | DECOY RUNS DRAG DEFENDERS AWAY | CONTROL THE 9 | A decoy, the false nine, drops deep and drags a defender out of the back line while the ball is still at the back | 113 |
| 7 | `screenshots/android/07-career.png` | 60 FIXTURES. EIGHT SEASONS. | menu shown whole | Fixture list of ticket stubs with the stars earned, the next fixture flagged and the next season locked | 103 |
| 8 | `screenshots/android/08-practice.png` | LEARN IT IN FOUR SHORT DRILLS | DRILL 1 OF 4 | A practice drill: the coach explains how to aim a shot away from the goalkeeper | 79 |

Design v2 (3 Dec 2026): plain ink captions on paper, the pitch full width and centred (measured; see
`index.json`), the "CONTROL THE n" pill from the gameplay clips under it, no top bar and no PASS button. Screenshots 1
to 5 follow one move, fixture 47 "Third-man run" (players 5, 6, 9, 11); screenshot 6 is fixture 9 "The dropping
nine" (the 9 is the decoy). Why this order and these captions: `docs/marketing/2026-12-03-screenshot-redesign.md`.
Regenerate with `npm run screenshots` (`-- --sheet` for the overview sheets `screenshots/preview-android.png` and
`preview-ios.png`, which also show the set at search-result size).

## Data safety, content rating, target audience, ads

All answers, field by field, are in `app/store/play-console-answers.md`. In short for this build: Android keeps the
INTERNET permission (for the Daily Move's monthly files), no data collected or shared, no ads, IARC expected to be the
lowest band, target audience 13 and over.

## Sources

- Add preview assets to showcase your app (screenshot, tablet, feature graphic requirements), Play Console Help, read 3 Dec 2026: https://support.google.com/googleplay/android-developer/answer/9866151?hl=en-GB
- Title 30, short description 80, full description 4,000 and release notes 500 characters: the limits Play Console enforces in its own counters (also listed in `docs/marketing/play-store-listing.md` with its sources).
- `docs/marketing/2026-11-30-copy-drafts.md` (base copy), `docs/foundation/21-campaign-v2.md` (60 fixtures in eight seasons; the opening four and the owner's favourites kept, the rest generated), `one-man-team/js/game.js` (Daily Move, help offers) and `one-man-team/js/levels/daily.js` (90 bundled days from 30 Nov 2026).
