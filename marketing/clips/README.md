# One-Man Team: gameplay clips for story videos

Background gameplay for vertical story videos (TikTok, Reels, Shorts): a football story is read over the top and the game plays underneath. Each arc is one fixture: the move is built player by player (the players already recorded replay alongside), it breaks down a few times in readable ways, and it ends on a goal, the full-time replay and the result card.

All files: 1080x1920 (9:16), 30 fps, H.264 High, yuv420p, faststart. Sound versions: AAC 160 kb/s, 44.1 kHz, levelled to about -18 LUFS so a voiceover can sit on top. The video files are not in git (`marketing/clips/*.mp4` is in `.gitignore`; each is 20 to 90 MB); only this README is.

Times below are mm:ss.s from the start of the file. A fail time is the moment the move breaks down (the card follows about 0.1 to 0.3 s later and stays on screen for 1.4 s). "Take n" is the attempt number, as on the game's own fail card.

## Versions of each arc

- `*_silent.mp4`: no sound, for voiceover.
- `*_sound.mp4`: the game's own sound effects (kicks, touches, whistles, glove, crowd, goal sting).
- `*_takes_silent.mp4` and `*_takes_sound.mp4`: the same, with a TAKE counter (paper card, ink border, Barlow Condensed and Anton, as in the game) at the right edge, 38 to 44% down the frame, outside both caption zones and clear of the fail cards. It counts up as each new take starts, hides for the GOAL! stamp and comes back in tomato for the replay.

## Arc clips

| File stem | Fixture | Length | Fails, in order (take, type, time) | Goal |
|---|---|---|---|---|
| `arc1_blind-side` | No. 15, The blind side | 0:45.2 | take 1 intercepted 0:03.8; take 2 tackled 0:11.3; take 3 saved 0:21.7; take 4 off target 0:28.7 | take 5 at 0:35.6; replay 0:36.7; result card 0:43.0 |
| `arc2_all-the-way-through` | No. 20, All the way through | 0:56.4 | take 1 intercepted 0:02.4; take 2 tackled 0:12.8; take 3 offside 0:21.4; take 4 saved 0:29.7; take 5 off target 0:37.8 | take 6 at 0:45.7; replay 0:46.8; result card 0:54.2 |
| `arc3_bend-round-them` | No. 23, Bend round them | 0:49.8 | take 1 intercepted 0:04.9; take 2 intercepted 0:08.3; take 3 tackled 0:12.3; take 4 saved 0:21.4; take 5 saved 0:27.8; take 6 off target 0:34.3 | take 7 at 0:40.7; replay 0:41.8; result card 0:47.6 |
| `arc4_beat-the-trap` | No. 33, Beat the trap | 1:04.7 | take 1 tackled 0:00.9; take 2 intercepted 0:07.0; take 3 offside 0:20.3; take 4 offside 0:25.7; take 5 smothered 0:35.1; take 6 off target 0:44.1 | take 7 at 0:53.1; replay 0:54.2; result card 1:02.5 |
| `arc5_keeper-off-his-line` | No. 48, Keeper off his line | 1:01.1 | take 1 intercepted 0:04.2; take 2 tackled 0:13.1; take 3 offside 0:23.4; take 4 saved 0:32.3; take 5 off target 0:41.1 | take 6 at 0:49.8; replay 0:50.9; result card 0:58.9 |
| `arc6_five-man-move` | No. 60, Five-man move | 0:59.6 | take 1 intercepted 0:02.4; take 2 intercepted 0:08.6; take 3 tackled 0:17.3; take 4 offside 0:25.9; take 5 saved 0:33.8; take 6 off target 0:41.6 | take 7 at 0:49.3; replay 0:50.4; result card 0:57.4 |

Stories in one line each:

- `arc1`: Pass picked off, run tackled, shot straight at the keeper, then a shot past the post, then the 11 finds the corner.
- `arc2`: Five-player move: pass cut out, carry tackled, the 7 goes early and is offside, saved, wide by a whisker, then in.
- `arc3`: The 10 is stopped three times in a row (two interceptions, a tackle), then two saves and a near miss before the goal.
- `arc4`: Opens on a tackle at 1 s; then the offside trap catches the 9 twice, the keeper smothers, a shot goes wide, then he beats the trap and scores.
- `arc5`: Interception, tackle, offside, save, wide, then the goal.
- `arc6`: Longest build (five players): two interceptions, a tackle, offside, a save and a shot wide before the 7 scores.

## Long reel

`reel_3min_silent.mp4` and `reel_3min_sound.mp4`, 3:15.7. Four more fixtures, not used in the arc clips, joined with hard cuts at the end of each replay. It ends on a goal, the replay and the result card.

| Segment | Fixture | Starts | Fails | Goal |
|---|---|---|---|---|
| 1 | No. 17, Past the press | 0:00.0 | take 1 intercepted 0:02.5; take 2 offside 0:14.3; take 3 saved 0:22.5 | take 4 at 0:30.8 |
| 2 | No. 41, Back, then in behind | 0:39.5 | take 1 intercepted 0:44.0; take 2 offside 0:56.1; take 3 saved 1:04.7 | take 4 at 1:13.2 |
| 3 | No. 28, Every man touches it | 1:22.3 | take 1 tackled 1:23.1; take 2 intercepted 1:31.4; take 3 tackled 1:40.7; take 4 saved 1:52.7; take 5 off target 2:00.4 | take 6 at 2:07.9 |
| 4 | No. 52, Through the high line | 2:16.1 | take 1 intercepted 2:20.5; take 2 tackled 2:28.9; take 3 offside 2:37.9; take 4 saved 2:46.8; take 5 off target 2:55.6 | take 6 at 3:04.3 |

## Layout notes

- The game's HUD (team sheet, move clock, score) sits in the top 12% and the PASS/SHOOT button in the bottom 12%: both are inside the caption zones, which suits them, as they are not key action.
- The build-up starts low on the pitch, so the first pass of each move (about 75 to 85% down the frame) falls in the bottom caption zone. It cannot be avoided without cropping the game; every fail, shot and goal happens between 20% and 75%.
- Fail cards are placed by the game away from the incident, so they sit either at the top (13 to 36%) or the bottom (66 to 87%) and do overlap the caption zones while they show (1.4 s each). Captions laid over them still read, but keep caption boxes opaque or short at those moments.
- Contact sheets (frames across each arc, at every fail and the goal): `/home/claude/shots/clip-arc1.png` to `clip-arc6.png` and `clip-reel.png`.

## How they were made

Filmed from `one-man-team/index.html` in headless Chromium (Playwright) at 432x768 CSS px, device scale 2.5. The page ran on a virtual clock (timers, animation frames and CSS animations advanced exactly 1/30 s per frame), so every frame is captured and nothing drops; sound was rendered from the game's own audio engine on the same clock. Takes were driven by the deterministic bots in `tools/bots.js`: each failing take is the level's clean script with one small change (a pass aimed 1.5 to 4 m off, a run started 0.2 to 0.7 s early, a carry 3 to 5 m too far, a shot at the keeper or 1.5 m wide), and the final take is the clean script. Capture tooling: `/home/claude/clipwork/` (`cap.py`, `vt.js`, `plan.js`, `finish.py`, `reel.py`), outside the repo.

