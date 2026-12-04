# One-Man Team: App Store listing (Apple)

Brought into line with `play-store-listing.md` on 3 December 2026, so the two stores say the same thing: the tagline
"Control every player. One at a time.", no "free" or other price wording, no "no adverts / no purchases" claims
(monetisation is not decided), no corners or free kicks, the campaign described as a mix of hand-built and generated
moves, and the Daily Move described as needing a connection after its first 90 days. First written 21 November 2026.

Every length below was counted by running `python3 scripts/count-listing.py` (also `npm run check-listing`) on this
file, not estimated. The script fails if any text is over its limit or if a number printed here is stale.

## READ FIRST

1. **Support URL and contact address.** Apple requires a support page that leads to real contact details. Until the
   owner supplies one, every place that needs it says `ollywoodgames@gmail.com` (this file, `privacy.html`,
   `play-console-answers.md`, `play-store-listing.md`).
2. **Bundle identifier `com.ollywoodgames.onemanteam`.** Confirmed by the owner (3 Dec 2026). It cannot be changed
   after the first build is uploaded.
3. **Network.** The app now fetches the Daily Move's monthly files from onemanteam.app after the 90 bundled days. The
   App Privacy and export-compliance answers below take that into account.

Not verified: search volume for any keyword (no store-optimisation tool was available), and how Apple's search
weights the fields. The keyword choices below are reasoning, not measurement.

## App name

<!-- count:ios_name limit=30 unit=chars -->
```text
One-Man Team: Football Puzzle
```

**29 of 30 characters.**

Apple's limit is 30 (App Store Connect Help, "App information"). Same wording as the Google Play title, for the
reason given there: the name alone does not say football, and "football game" would promise full matches.

## Subtitle

<!-- count:ios_subtitle limit=30 unit=chars -->
```text
Every player. One at a time.
```

**28 of 30 characters.**

Shown under the name everywhere the app appears. The tagline, shortened to fit (copy drafts, 30 Nov 2026).

## Promotional text

<!-- count:ios_promo limit=170 unit=chars -->
```text
Control every player. One at a time. Play the pass, then become the team-mate running onto it, while the defence reacts to everyone you've already played.
```

**154 of 170 characters.**

This is the only text that can be changed without submitting a new version. Use it for news later; at launch it
restates the pitch (copy drafts, 30 Nov 2026).

## Keywords

<!-- count:ios_keywords limit=100 unit=bytes -->
```text
soccer,pass,tactics,offside,through ball,replay,rewind,striker,goal,skill,arcade,sports,casual
```

**94 of 100 bytes.**

Apple counts this field in bytes, separates terms with commas, and asks that the app's own name and other apps'
names are not repeated (App Store Connect Help, "Platform version information"). So:

- "football" and "puzzle" are left out because they are already in the name; "soccer" is in, because British and
  South African storefronts are also searched by people who say soccer.
- No spaces after commas (they would be counted).
- No club, league, player or competitor names.
- "offline" is left out: the Daily Move needs a connection after its first 90 days.

## Description

<!-- count:ios_description limit=4000 unit=chars -->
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

**2244 of 4,000 characters.** Line breaks counted as one each.

Identical to the Google Play full description. What changed from the 21 November text and why is listed at the
top of `play-store-listing.md`.

Apple shows roughly the first three lines before "more", so the first paragraph is still the whole pitch.

## What's New in This Version

Apple does not show or accept this field for the first version of an app; it becomes required from the second
(App Store Connect Help, "Platform version information"). The first block is the Google Play release note for 1.0.0
(Play's limit is 500), kept here so the stores agree; the second is for the first update:

<!-- count:whats_new_first limit=500 unit=chars -->
```text
First release. 60 fixtures across eight seasons, four practice drills and a new Daily Move every day. Control every player. One at a time.
```

**138 of 500 characters.**

<!-- count:whats_new_update limit=4000 unit=chars -->
```text
More fixtures, and fixes for things you told us about. Thank you for playing.
```

**77 of 4,000 characters.**

## English (U.S.) localisation

Set the primary language to English (U.K.) and add English (U.S.) so that the U.S. storefront says soccer.

<!-- count:ios_name_us limit=30 unit=chars -->
```text
One-Man Team: Soccer Puzzle
```

**27 of 30 characters.**

<!-- count:ios_subtitle_us limit=30 unit=chars -->
```text
Every player. One at a time.
```

**28 of 30 characters.**

<!-- count:ios_keywords_us limit=100 unit=bytes -->
```text
football,pass,tactics,offside,through ball,replay,rewind,striker,goal,skill,arcade,sports,casual
```

**96 of 100 bytes.**

<!-- count:ios_description_us limit=4000 unit=chars -->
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

The promotional text for the U.S. page is the same with "teammate" in place of "team-mate".

## Category

- **Primary: Games, with subcategory Sports.** Same reasoning as on Google Play: it is where football searches lead.
- **Second subcategory: Puzzle**, if the form offers one (Apple's help page says subcategories exist for Games; I
  could not read how many may be chosen). Puzzle is the honest second genre and the word is already in the name.

## Pricing and availability

- Price: your decision. This build has nothing to sell, so it is listed free unless you choose to charge for it.
  A free app can later add purchases; a paid app can later become free.
- Availability: all countries and regions, unless you have a reason to hold some back.
- iPhone only. `supportsTablet` is false, so the app is not offered as an iPad app; an iPad can still run it in
  the iPhone compatibility window, and App Review may test it that way.

## Age rating answers

Apple replaced its questionnaire in 2025: the ratings are now 4+, 9+, 13+, 16+ and 18+ (App Store Connect Help,
"Age ratings"). Answer from what is in this build. The expected result is **4+**, but the rating is whatever the
questionnaire returns.

| Section | Question | Answer for this build |
| --- | --- | --- |
| In-app controls | Parental controls | No |
| In-app controls | Age assurance | No |
| Capabilities | Unrestricted web access | No. The one outside link opens Safari, not a browser inside the app; the Daily Move download is a fixed file, not browsing. |
| Capabilities | User-generated content | No |
| Capabilities | Social media | No |
| Capabilities | Messaging and chat | No |
| Capabilities | Shared location | No |
| Capabilities | Advertising | No. **Changes if adverts ship.** |
| Mature themes | Profanity or crude humour | None |
| Mature themes | Horror or fear themes | None |
| Mature themes | Alcohol, tobacco or drug use or references | None |
| Mature themes | Dating and relationships | None |
| Medical or wellness | Medical or treatment information | None |
| Medical or wellness | Health or wellness topics | None |
| Sexuality or nudity | Mature or suggestive themes | None |
| Sexuality or nudity | Sexual content or nudity | None |
| Sexuality or nudity | Graphic sexual content and nudity | None |
| Violence | Cartoon or fantasy violence | None. A sliding tackle on a tabletop figure is sport, not violence. |
| Violence | Realistic violence | None |
| Violence | Prolonged graphic or sadistic realistic violence | None |
| Violence | Guns or other weapons | None |
| Chance-based activities | Gambling | None |
| Chance-based activities | Simulated gambling | None |
| Chance-based activities | Contests | None. Stars are a personal score; nobody competes for a prize or a ranking. |
| Chance-based activities | Loot boxes | None |

I could read Apple's definitions of every item above, but not the exact wording of the answer buttons, so match
"No" and "None" to whatever the form offers. "Made for Kids" (the Kids category): **do not select it.** It brings
extra rules and cannot be undone.

## App Privacy answers

True for this build: no analytics sent (statistics are switched off while `statsUrl` is empty), no advert SDK, no
crash reporter, no account. Its one network request downloads a public Daily Move file.

- **"Do you or your third-party partners collect data from this app?" No.** The product page will then show
  "Data Not Collected".
- Why that is truthful: Apple defines "collect" as transmitting data off the device so that you or a partner can
  access it; data processed only on the device is not collected. Progress and settings stay on the phone. The Daily
  Move request asks onemanteam.app (GitHub Pages) for a file such as `daily/2027-03.json`; it carries nothing about
  the player, and Ollywood Games has no access to GitHub's server logs. That is our reading, not legal advice.
- Tracking: none. The privacy manifest declares `NSPrivacyTracking` false and no tracking domains, and the app never
  asks for the tracking permission.
- **Privacy Policy URL:** `https://onemanteam.app/privacy.html`. Contact address there is `ollywoodgames@gmail.com` until
  the owner supplies one.
- **These answers change the moment adverts, purchases, analytics (`statsUrl`) or crash reporting are added.** Redo
  them in the same release, and update the privacy manifest in `app.json`.

## Export compliance

- The build sets `ITSAppUsesNonExemptEncryption` to false in its Info.plist, so App Store Connect does not ask the
  encryption question at each upload.
- Why that is truthful: the app contains no encryption code of its own. Its one network request (the Daily Move
  file) uses HTTPS through the operating system's own networking, which Apple treats as exempt. Re-read Apple's
  wording before submitting if anything else is added.

## URLs, copyright and review details

| Field | Value | Status |
| --- | --- | --- |
| Support URL | `https://onemanteam.app/` | **Owner:** the page must show a way to contact you (`ollywoodgames@gmail.com` until supplied). |
| Marketing URL (optional) | `https://onemanteam.app/one-man-team/` | The playable web version. Optional; leave blank if you would rather not send store visitors to the browser copy. |
| Privacy Policy URL | `https://onemanteam.app/privacy.html` | **Owner:** replace `ollywoodgames@gmail.com` on the page with the real address. |
| Copyright | `2026 Ollywood Games` | Apple adds the symbol itself. If you enrol as an individual, the seller shown on the store is your legal name; the copyright line may still name the studio. Your decision. |
| Content rights | "No, it does not contain, show or access third-party content" | The fonts (Anton, Barlow, Barlow Condensed) are under the SIL Open Font Licence, which allows this use; their licence text is in `one-man-team/fonts/LICENSE.txt`. |
| Sign-in required | No | |
| Review contact | Your name, phone (international format, with +27) and email | **Owner.** |

Notes for App Review (their field allows 4,000 bytes):

<!-- count:ios_review_notes limit=4000 unit=bytes -->
```text
One-Man Team is a single-player football game with no sign-in, no purchases and no adverts in this version.

How to see everything quickly:
1. Launch. The cover offers "Kick off", which starts four short practice drills (they can be skipped with "Skip practice").
2. Fixture 1 follows. Each fixture is one attacking move built one player at a time; earlier players replay while you control the next.
3. To unlock every fixture without playing through: on the fixture list, tap the title "One-Man Team" seven times. This is a tester switch and does not affect anything else. The Daily Move appears on the fixture list once season 1 (fixtures 1-4) is won or everything is unlocked.

The game runs in a full-screen web view from files inside the app. Its only network request is for the Daily Move: after the 90 days bundled with the app, it downloads one small public file per month from https://onemanteam.app/one-man-team/daily/. No personal data is sent. The only link that leaves the app is Options > Privacy policy, which opens in Safari.
```

**1041 of 4,000 bytes.**

## Screenshots

Generated from the real game by `npm run screenshots` into `app/store/screenshots/ios/` at 1320 by 2868 pixels,
24-bit PNG with no alpha. On 21 November 2026 Apple's screenshot page listed that size for the 6.9-inch iPhone and
said smaller iPhone sizes are scaled down from it when not supplied; it requires 6.5-inch screenshots only if the
6.9-inch ones are missing, allows one to ten per size, and refuses images with alpha. The same page notes that
screenshots for the folding iPhone become required in April 2027 for apps built with the iOS 27.1 SDK or later;
nothing is needed for that today. No iPad screenshots are needed because the app is iPhone only.

Upload in this order. Apple has no alt-text field; the alt text is for Google Play and the web page. Regenerated on
3 Dec 2026 (design v2, the same design as the Play set on the taller iPhone page: the spare height goes to bigger
captions and pills, not a bigger pitch, so the pitch stays whole and centred). Screenshots 1 to 8 are the Play set;
9 and 10 add the end-of-season report and the full-time replay.

| # | File | Caption on it | Under the pitch | Alt text | Alt length |
| --- | --- | --- | --- | --- | --- |
| 1 | `screenshots/ios/01-goal.png` | CONTROL EVERY PLAYER. ONE AT A TIME. + PLAY THE PASS, REWIND, RUN ONTO IT. THE LAST PLAYER SCORES. | D4 wordmark | The last player scores on a felt pitch with confetti, and the runs of his three earlier team-mates are drawn in chalk | 117 |
| 2 | `screenshots/ios/02-pass.png` | FIRST, PLAY THE PASS | CONTROL THE 5 | The first player, a centre-back, aims a pass into space, with the aim line and the landing ring on the pitch | 108 |
| 3 | `screenshots/ios/03-rewind.png` | REWIND. RUN ONTO YOUR OWN PASS | CONTROL THE 6 | A second player runs onto the pass while the first player replays his recorded part | 83 |
| 4 | `screenshots/ios/04-defenders.png` | DEFENDERS REACT TO EVERY RUN | CONTROL THE 9 | The target man takes the ball in midfield while the defenders, who are never recorded, close in on him | 102 |
| 5 | `screenshots/ios/05-shot.png` | THE LAST PLAYER SCORES | CONTROL THE 11 | The last player lines up a shot at goal, with the runs and passes of his three earlier team-mates drawn on the pitch | 116 |
| 6 | `screenshots/ios/06-decoy.png` | DECOY RUNS DRAG DEFENDERS AWAY | CONTROL THE 9 | A decoy, the false nine, drops deep and drags a defender out of the back line while the ball is still at the back | 113 |
| 7 | `screenshots/ios/07-career.png` | 60 FIXTURES. EIGHT SEASONS. | menu shown whole | Fixture list of ticket stubs with the stars earned, the next fixture flagged and the next season locked | 103 |
| 8 | `screenshots/ios/08-practice.png` | LEARN IT IN FOUR SHORT DRILLS | DRILL 1 OF 4 | A practice drill: the coach explains how to aim a shot away from the goalkeeper | 79 |
| 9 | `screenshots/ios/09-season.png` | FINISH A SEASON TO OPEN THE NEXT | menu shown whole | End of season report with a rosette, stars won, fixtures won and the season table | 81 |
| 10 | `screenshots/ios/10-replay.png` | WATCH THE WHOLE MOVE BACK | FULL-TIME REPLAY | The full-time replay of the move, with the runs of all four players drawn on the pitch in chalk | 95 |

## How the counts were verified

```
python3 scripts/count-listing.py
```

reads this file and `play-store-listing.md`, measures every block that follows a `count:` marker, compares it with
the limit in the marker and with the bold number printed under the block, and prints the number of fixtures the
game loads today. Its output on the day of writing is in `release-checklist.md` under "Verified".

## Sources

All read on 21 November 2026.

- App information (name 30 characters, subtitle 30, bundle ID cannot change after a build is uploaded), App Store Connect Help: https://developer.apple.com/help/app-store-connect/reference/app-information/
- Platform version information (promotional text 170, description 4,000, keywords 100 bytes, What's New 4,000 and not available for a first version, review notes 4,000 bytes, support URL must lead to contact details), App Store Connect Help: https://developer.apple.com/help/app-store-connect/reference/app-information/platform-version-information
- Screenshot specifications, App Store Connect Help: https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications
- Age ratings (the questionnaire's items and the 4+ to 18+ tiers), App Store Connect Help: https://developer.apple.com/help/app-store-connect/reference/age-ratings
- App privacy details on the App Store (what "collect" means), Apple Developer: https://developer.apple.com/support/app-privacy-on-the-app-store
- `docs/marketing/2026-11-30-copy-drafts.md`, `docs/foundation/21-campaign-v2.md`, `play-store-listing.md` and `one-man-team/js/game.js` in this repository
