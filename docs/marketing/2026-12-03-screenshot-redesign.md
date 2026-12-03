# Store screenshots v2: the sequence and why

3 December 2026. Replaces the eight "matchday programme" plates. The owner's feedback was that the captions were
hard to read (the coloured offset behind the type), the messaging was unclear, the first screenshot needed a bigger
explanation, and the pitch was not centred. The research behind the choices is in
`2026-12-03-screenshot-research.md`. Generator: `app/scripts/make-screenshots.py`.

## What changed in the design

- **Captions:** Anton, solid ink (#14213D) on plain paper (#F2EAD8), centred, two short lines. No tomato offset, no
  shadow, no halftone behind the type. One type size for all step captions (92 px on Play), fitted by the script to
  the longest line. The hero is bigger (98 px plus a two-line explanation).
- **Furniture removed:** "Plate n of 8", the ticket-stub number and the wordmark strip at the top of every image.
  The wordmark now appears once, under the pitch on screenshot 1.
- **The game:** the pitch alone, full width between two ink rules. The game's top bar (pause, player chips, clock)
  and the PASS / SHOOT button are cropped out, as in the v6 gameplay clips. Under the pitch is the v6 "CONTROL THE n"
  pill, showing the shirt number of the player you are controlling. The script checks that this number matches the
  live player in the game.
- **Centring, measured:** the old pitch was off-centre because the game's camera centres on the move when the view
  cannot hold the whole cloth. At the old 390 px viewport the pitch sat 38 px left of centre in "Third-man run" and
  70 px left in "The dropping nine" (out of 1080). Pitch scenes are now captured at 520 x 768 CSS px. At that size
  the camera holds the whole cloth and centres it, at the same scale. The image is then cropped around the pitch's
  centre line, which the script finds from the chalk lines. The finished images measure between -0.2 and +0.2 px
  off centre, the build fails above 2 px, and `index.json` records the value for every image.
- **Menus** (fixture list, season report) are shown whole as a plate with the game's ink border, on felt green.

## The sequence (Google Play, 8)

| # | Caption | Under the pitch | Why |
| --- | --- | --- | --- |
| 1 | CONTROL EVERY PLAYER. ONE AT A TIME. / PLAY THE PASS, REWIND, RUN ONTO IT. THE LAST PLAYER SCORES. | wordmark | The only one most people see. The tagline is the promise; the line under it is the whole mechanic in nine words. The picture is the payoff: GOAL, with the three earlier runs drawn on the pitch. |
| 2 | FIRST, PLAY THE PASS | CONTROL THE 5 | Step one. The aim line and landing ring show what you do with your thumb. |
| 3 | REWIND. RUN ONTO YOUR OWN PASS | CONTROL THE 6 | The idea nobody else has. "Your own pass" says it is you on both ends, which "now run onto it" did not. |
| 4 | DEFENDERS REACT TO EVERY RUN | CONTROL THE 9 | Answers "isn't it just a puzzle with fixed answers?": the defence is live. |
| 5 | THE LAST PLAYER SCORES | CONTROL THE 11 | Completes the move in four steps. The 5, 6 and 9 and their runs are still on the pitch, so the "every player" idea is visible. |
| 6 | DECOY RUNS DRAG DEFENDERS AWAY | CONTROL THE 9 | Tactical depth in words a football fan already uses. A different fixture, so the set does not show one move only. |
| 7 | 60 FIXTURES. EIGHT SEASONS. | fixture list | Progression and amount of content, in numbers. Matches the listing's "60 FIXTURES, EIGHT SEASONS" (`count-listing.py --strict` checks the 60). |
| 8 | LEARN IT IN FOUR SHORT DRILLS | DRILL 1 OF 4 | Reassures someone who thinks it looks hard. Last, because the few who reach the end are deciding whether they can play it. |

Screenshots 2 to 5 are one move, fixture 47 "Third-man run", round by round. Read in order, the pills say 5, 6, 9, 11:
one player at a time.

App Store (10): the same eight, then 9 FINISH A SEASON TO OPEN THE NEXT (the end-of-season report) and 10 WATCH THE
WHOLE MOVE BACK (the full-time replay, every run drawn, under a FULL-TIME REPLAY pill). The iPhone page is taller than
9:16. The pitch keeps the Play proportions so that it is never cropped at the sides, and the spare height goes to
bigger captions (131 px hero, 123 px steps) and more paper around the pill.

## Dropped, and why

- "MIND YOUR OWN OFFSIDE LINE": a rule to watch out for, not a reason to install, and hard to read in a still.
- "WATCH THE WHOLE MOVE BACK" on Play: the hero already shows a finished move with the runs drawn. It is kept on iOS,
  where there are two more slots.
- "THREE STARS FOR A QUICK MOVE": the stars show on the fixture list (7), and the caption needed explaining.

## Checks

- Every image was checked by eye at full size and at 220 px wide (the bottom row of
  `app/store/screenshots/preview-android.png` and `preview-ios.png`). All captions and pills read at 220 px.
- Text height, Play: hero 19.4% of the image, steps 12.3% (Google's limit is 20%; the script fails above 19.8%).
- No ranking, price or call-to-action words. Alt text is 140 characters or fewer (checked by the script).
- 24-bit PNG, no alpha, 1080 x 1920 (Play) and 1320 x 2868 (App Store), each under 8 MB (the largest is 3.1 MB).

## Not done

- No A/B test yet. Once the listing is live, Play Console store listing experiments can test screenshot 1 (for
  example, this hero against one with the "CONTROL THE 5 / 6 / 9 / 11" strip under the tagline).
- Captions are English only. The script fits one type size to the longest line, so a translation needs only new
  caption strings.
