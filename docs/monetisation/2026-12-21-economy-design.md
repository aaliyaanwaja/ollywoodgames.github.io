# One-Man Team: economy and retention design

Written 21 December 2026 by the economy and retention team, on day 9 of 14 of the Google Play closed test. It
supersedes the "Recommendation" section of `docs/marketing/monetisation-options.md` (November), which advised no
monetisation at soft launch. The owner has since decided otherwise: rewarded adverts and purchases go live at production
launch (about the first week of January 2027, after Google's production-access review), so phase 1 must be buildable in
one to two weeks. The owner left the choice of advert types to us, with interstitials allowed only if justified with
guardrails. Tester feedback arrives tonight; this design was written without it, and the points it could change are
listed at the end.

No game file was edited.

Read for this: `docs/marketing/monetisation-options.md`, `docs/retention/2026-11-26-retention-plan.md` and `-review.md`,
`docs/decisions/2026-11-26-design-retention.md`, `docs/build/2026-11-26-design-retention-build.md`, `docs/STORY.md`,
`docs/marketing/launch-plan.md`, `docs/marketing/positioning.md`, `README.md`, `app/README.md`, `app/package.json`,
`app/store/play-console-answers.md`, `one-man-team/js/game.js`, `config.js`, `js/levels/` (packs, `pars.js`, `daily.js`,
`story.js`), `tools/bots.js` and `tools/scripts/`.

## The short answer

- **Sell help, archive and identity, never score.** Rewarded adverts buy optional extras next to the free help, never
  instead of it. One purchase, the **Season Ticket** ($2.99 / R49.99), turns every advert-paid extra on for good.
- **Four rewarded placements**, all opt-in: Ask the gaffer (a hint for the current player), Old programmes (dailies
  older than the free seven-day window), The drawing board (the bot's move for the daily, after you have won it), and
  the Souvenir edition (a special season cover at the end of each season).
- **One interstitial, built but switched off at launch.** It appears only on the walk home from a won fixture, deep into
  a session, never in the first three days, never after a failure, never on the daily, twice a day at most. It is
  switched on for half of players once a clean baseline exists, and switched off for good if day-7 moves. Its revenue
  is small (see the model), so the bar for keeping it is high.
- **No banners, no soft currency, no energy, no expiring rewards, no season pass with tiers that lapse.**
- **Phase 1 (v1.1, production launch):** rewarded Ask the gaffer and Old programmes, the interstitial behind a switch,
  the Season Ticket and the tea urn tip, a remote switch file, measurement turned on, and the store paperwork.
- **Revenue is small at this scale and should be read that way:** roughly $50 to $640 a month per 1,000 daily players
  across our low and high cases, mid case about $175. All of it rests on assumptions flagged below.

## Rules we designed against

From the owner's decisions and the retention plan, unchanged:

1. Retries are never limited or charged for. No energy, lives or timers.
2. Free for good, never paywalled or put behind an advert: help when stuck (2 extra seconds at the 8th failure, slow aim
   offered at the 12th, Move on at the 16th, one per season), the Daily Move and its seven-day card, the share link.
3. Nothing that changes a score is sold or rewarded: not time, takes, stars, medals or daily entries. Anything that
   makes a move easier caps it at two stars, as slow aim already does.
4. Levels are never made harder to sell help. Difficulty changes move one way, easier, and only from funnel data.
5. No slow motion in the goal replay; slow aim stays an optional setting.
6. It must look professionally made. No banners, no flashing offers, no shop on the home screen, no countdown timers.
7. No loss aversion: no resetting streaks, no expiring chests, no "you will lose" copy.
8. The web build at onemanteam.app stays clean: no adverts, no purchases. It is the demo and the target of share links.

## 1. The player journey and where a player wants something

Mapped from `game.js` as it stands (build 0.5.x).

| Stage | What happens (code) | What the player wants here | Exchange we offer | Free regardless |
|---|---|---|---|---|
| First open | Programme cover, Kick off, four drills (`startPractice`), fixture 1 brief | To understand and score once | Nothing. No advert, offer or prompt in the first session | Everything |
| Season 1 (fixtures 1-4) | Coach prompts, shooting help that fades | Early wins | Nothing | Everything |
| A fixture, failing | Fail card with reason, Try again, Redo the N (`showFail`) | To see what works | **Ask the gaffer** (rewarded hint), only after the free offer on the card has been taken or passed | Extra time at 8, slow aim at 12, Move on at 16 |
| A fixture, won | Goal stamp, full-speed replay, result card with stars and the next-star target (`showResult`) | To chase the next star, or move on | Nothing on the result card itself. The interstitial, if on, can only follow a tap on Fixtures or Next fixture, under the gating in section 2 | Replay, retry, next fixture |
| Season end | End-of-season report with rosette and table (`showSeason`) | To feel the season was an event | **Souvenir edition** cover (rewarded, optional). First and only unprompted mention of the Season Ticket after season 2 | The report and its standard cover |
| Home | Season path, Daily Move ticket, seven-day card (`showHome`, `dailyTicket`) | Something new today | **Old programmes** link under the seven-day card | Today's daily and the last seven days |
| Daily Move, won | Daily result with stars, gaffer's time, takes, Share (`showDailyResult`) | To know how good the move could have been; to brag | **The drawing board** (rewarded): the bot's move replayed | Share, play again, stars |
| Daily Move, missed days | The last seven days stay playable | To catch up on older ones | **Old programmes**: older dailies for one advert each, kept for good | The seven-day window |
| End of the campaign | "Chase the stars", then "Play it again" | More content | Second Career pack (v1.3), Friendlies (v1.2, free) | All 60 fixtures, stars, the daily |
| Club office (Options) | Settings, statistics switch, reset (`showOptions`) | To back the club, remove the interstitial, restore a purchase | **Season Ticket**, tea urn tip, Restore purchases | Every setting |

The natural moments of want are the fail streak (help), the empty day (content), the finished daily (mastery and
bragging) and the season end (identity). Everything we sell or reward hangs off those four, and nothing hangs off the
first session.

## 2. Advert placements

### Rewarded (opt-in)

| # | Placement | Trigger | Reward | Cap | Why it helps retention |
|---|---|---|---|---|---|
| R1 | **Ask the gaffer** | In the pause menu from the 5th failure of a move; on the fail card from the 10th failure, but only once the extra-time offer has been taken or the card has moved past it. Never on today's unwon daily. | Before the next take, the paused pitch shows the bot's run for the current player only: a chalk dashed path with the pass or shot point marked, drawn once over about two seconds, then cleared. Not shown during play. Lasts for this player until the fixture is left. The fixture's grade for this attempt series is capped at two stars, as with slow aim. | 6 advert-paid hints a day. After the sixth, hints are free for the rest of the day: we never put a wall at the moment of peak frustration. | Turns a likely quit into a clear, earned next take. The three-star chase still needs the player's own move. Data comes from the existing bot scripts (`tools/scripts/pack1-8.js`, `daily.js`), which beat every level. |
| R2 | **Old programmes** | A line under the seven-day card, "Old programmes", opening a page of every daily before the seven-day window, back to No. 1. | One advert opens one old daily for good. | 3 a day | Gives new installs a back catalogue on day one (a player installing in March finds 90-plus dailies), and gives lapsed players a reason to return. The live seven-day window is unchanged and free. Archive wins stamp a monthly sheet but do not count towards "Full weeks", which stays a record of playing in the week. |
| R3 | **The drawing board** (v1.2) | On the daily result card, after the player has won today's daily (or on any old daily already won). | The bot's whole move replayed at full speed with its time against the player's. | 1 a day per daily | Answers "how good could it be?", sends the player back for another take, and makes the share more interesting. Shown only after a win, so it never solves the shared puzzle for anyone. |
| R4 | **Souvenir edition** (v1.2) | On the end-of-season report, one quiet line. | A gold-ink edition of that season's programme cover for the scrapbook (section 4). | Once per season, 8 in all | A celebration moment, not a frustration moment. Gives the season end a collectible without selling anything that matters. |

**Every rewarded placement:**
- If no advert fills (common in Nigeria and Kenya), the reward is granted anyway with "No advert turned up. Have this one
  on us." A failed fill must never cost the player.
- 10 rewarded adverts a day across all placements; after that the extras are free for the day.
- None in the first session, none before season 1 is won (the same gate as the daily).
- Season Ticket holders get every reward with no advert and no cap.
- Copy states the trade plainly: "Watch an advert, then the gaffer shows you the 9's run. Two stars at most this time."

**Never behind an advert:** extra time, slow aim, Move on, retries, today's daily, the seven-day window, sharing,
the replay, Friendlies, the Weekly Cup, any cosmetic earned with stars. We rejected rewarded "double" placements:
there is no currency to double and stars are a score.

### Interstitials: one, gated, switched off at launch

The owner allowed interstitials if justified. Our judgement: one placement is defensible, built in v1.1 so it costs no
extra build later, and switched on only by the remote switch file once there is a baseline.

| Rule | Setting |
|---|---|
| Where | Only on the way out of a **won** fixture's result card, after the player taps Next fixture or Fixtures. Never on the card itself, never over the replay. |
| Never | After a failure, on a fail card, on the daily or its result, on the season report, before a brief, in the first three days after install, before season 2 is reached, in a session under 10 minutes, for Season Ticket holders. |
| Spacing | At least 8 fixtures won and 10 minutes since the last one; 2 a day at most. |
| Format | Skippable video or static only, no playable or audio-autoplay formats where the network allows the choice; sound follows the game's own sound setting where supported. |
| Copy | A one-line card before it: "Half-time adverts. The club needs the money." Then the advert. |
| Off switch | Remote switch file; and a guardrail kill rule (section 5). |

Why only this: a move lasts 5 to 15 seconds, so an advert between fixtures can outlast the play. The only point where
it does not break the loop is after a win, deep in a session, when the player is already deciding whether to carry on.
Why so cautious: in the mid case the interstitial adds about $30 a month per 1,000 daily players (section 6), less than
one point of day-7 is worth in future purchases and advert views. It earns its place only if the A/B test shows no
retention cost.

**Banners: none.** They fight the art direction and sit on the control bar or the pitch, where every pixel is play.

### Advert settings that matter for this game

- **Block gambling and betting adverts** in the advert network's category controls. Football audiences in South Africa,
  Nigeria and Kenya are heavily targeted by sports betting; a betting advert in a 13+ game would be the worst review the
  game could get. Also block dating, and set the maximum advert content rating to the lowest that still fills (PG or T).
- Consent: Ireland (planned for week four of the launch plan) and any UK or EU player need a consent form before
  personalised adverts; South Africa's POPIA applies at home. Use the advert network's own consent tool.
- The target audience is 13 and over (`play-console-answers.md`, section 6), so the app stays outside the Families
  policy, but tag requests from players who might be under the age of consent as the network allows. Check before
  launch; we are not lawyers.

## 3. Purchase catalogue

Prices are set in Play Console per country. ZAR figures are indicative, at about R18 to the dollar with a small local
discount (an assumption; check the current rate and Play's suggested price before publishing). Google's fee assumed
at 15 per cent for this account (see "Google's cut" in `monetisation-options.md`).

| Product | Type | USD | ZAR (indicative) | What it gives | When |
|---|---|---|---|---|---|
| **Season Ticket** | One-off | $2.99 | R49.99 | No interstitials; every rewarded extra free and uncapped (hints, old programmes, drawing board, souvenir editions); a "Season ticket holder" stamp on the cover and in the club office; future cosmetic sets from the Groundsman's kit line marked "included" if the owner chooses (decide before v1.2) | v1.1 |
| **Put a quid in the urn** | Consumable tip | $0.99 | R17.99 | Nothing but thanks and a tea-urn count in the club office ("Teas bought: 3"). No gameplay effect. | v1.1 |
| **Groundsman's kit** | One-off cosmetic set | $1.99 | R34.99 | Four extra pitch cloths (frost, mud bath, floodlit night, snow with the orange winter ball), each checked with `tools/kit-check.js` against every opponent kit | v1.2 |
| **The Second Career** | One-off level pack, 20 fixtures | $1.99 | R34.99 | A new 20-fixture story, the first fixture free as a taster (see below) | v1.3 |
| **Full membership** | One-off bundle | $5.99 | R99.99 | Season Ticket, every pack and cosmetic set released so far, upgrade price for existing holders | v1.3, once two packs exist |

Notes on the catalogue:

- **Season Ticket replaces "remove ads".** "Remove ads" is the wrong word when the main adverts are ones the player
  chose. The Season Ticket is backing the club, and in football terms is what a regular buys. It keeps the November
  paper's $2.99 convenience-unlock shape (Does Not Commute and Retro Goal sit at $1.99 to $2.99).
- **Hints are not sold separately.** A paid consumable hint would put a price on frustration, which is the shape the
  audience resents in Score! Hero.
- **Kits are not sold.** `docs/STORY.md` fixes the club's kit ("the same in every fixture, home and away") and every
  opponent's. Selling Repeatersbury shirts would contradict the story. Pitch cloths and the ball carry the cosmetics
  instead. If the owner wants kits, the only consistent place is the Daily Move and Friendlies, which sit outside the
  story; we do not recommend it.
- **The Second Career.** Fixture 60 is the end of the career. The marketing-friendly option: **"The Wantsof Years"**,
  in which you play for Wantsof Rovers, the rival where "everything happens once, in a straight line: no second
  chances", now with unlimited retries. The joke sells itself in the edgy voice ("Defect. Nobody in Repeatersbury will
  ever speak to you again."). It needs the story team and the owner, since the story says the player is every member of
  our team. The generator plus the owner's blind rating makes 20 fixtures a few weeks of evenings, not months.
- **No season pass.** A pass tied to the Daily Move needs tiers that lapse to create urgency, which rule 7 forbids, and a
  weekly reward cadence one developer cannot keep up. If daily players' day-30 is strong at v1.3, revisit a
  non-expiring "Almanac" (a month of dailies, a printed month cover and four Sunday specials, kept for good, $0.99).
- **No subscriptions.** Nothing recurring needs selling yet.

**When a purchase is mentioned:** in the club office always; on the end-of-season report after season 2, once, one
line ("Enjoying it? A Season Ticket backs the club. It has no money."); on the Old programmes page as the alternative to
the advert. Never on a fail card, never in the first three days, never as a pop-up, never in a notification.

## 4. Retention features that pair with the money

| Feature | What it is | Pairs with | When |
|---|---|---|---|
| Daily Move archive | Old programmes page (R2) | R2, Season Ticket | v1.1 |
| Seven-day card, monthly sheet | The existing card, plus a monthly sheet in the scrapbook stamped by every daily won that month, live or archive. No reset, no penalty. | R2 | v1.1 (sheet can be v1.2) |
| Style medals | As in the retention plan (clean move, first-time finish, from outside the box) | Replay goals after three stars | v1.2 |
| The Club scrapbook | One page per season: the programme cover (free on season completion), the souvenir edition slot (R4), the season table, the monthly daily sheets. Fits the story's retired typesetter. | R4, Season Ticket | v1.2 |
| Star milestones | Stars open things that add play or atmosphere, never score: 30 stars a frost cloth, 60 a bonus Cup tie, 90 the floodlit cloth, 120 a second bonus tie, 150 the winter ball, 180 a gold scrapbook binding. The Groundsman's kit sells other cloths, never these. | Groundsman's kit | v1.2 |
| Friendlies | Endless generated moves from a shipped pool, adapting to the player (retention plan, proposal 9). **Free and unlimited, no adverts.** Metering them would be energy by another name. | The interstitial (if on) follows Friendlies wins under the same gating | v1.2 |
| Weekly Cup | Five rounds a week, free (retention plan, proposal 8) | The drawing board for cup rounds | v1.3 |
| Second Career | Paid pack | Purchases | v1.3 |
| Reminders | Local notifications only (retention plan, proposal 7): asked for after two daily wins, one a day at most, at the player's usual hour, never between 21:00 and 08:00, only if today's daily is unplayed, stops after three ignored. Copy about the move, never about adverts, sales or loss: "Daily 47 is up. Two players and a cut-back." | Daily habit | v1.2 |
| Content cadence | Daily: one curated generated move a day (90 bundled, monthly files after). Weekly: the Cup from v1.3. Every 8-10 weeks: a free "special" fixture (Boxing Day, cup final weekend). Every quarter: a paid pack. | All | v1.1 onwards |

**Soft currency: none.** Reasons: there is nothing consumable to spend it on, and adding a wallet means inventing
sinks; it invites grind and inflation tuning that one developer cannot run; a coin counter on the home screen is the
first thing that makes a game look cheap; and "no coins, no energy, no tricks" is a selling line against the nearest
big competitor (`positioning.md`). Stars are the only currency and they already mean something.

## 5. Rollout, metrics and guardrails

### Phase 1: v1.1 at production launch (build in 1-2 weeks)

| Item | Work | Effort |
|---|---|---|
| Remote switch file | `one-man-team/config/live.json` on the site, fetched like the daily monthly files, cached, safe defaults if missing: adverts on or off, interstitial on or off and its gating numbers, hint thresholds and caps, the A/B bucket split. Lets us kill or tune without a store release. | S |
| Advert SDK in the shell | A Google Mobile Ads module for React Native (the shell already uses `expo-dev-client`, so native modules are fine; check the current module against Expo SDK 58 before starting), rewarded and interstitial units, the network's consent form, bridge messages `ad.show` and `ad.result`, test IDs in preview builds | M |
| Play Billing in the shell | One billing module (check Expo SDK 58 support), two products (Season Ticket, tip), purchase, acknowledge, consume the tip, restore on start and from the club office; bridge messages `iap.buy`, `iap.owned`. The entitlement is read from Play on every start; the save only caches it. | M |
| Ask the gaffer (R1) | A Node script that runs the bot scripts through `sim.js` and writes, per level and per round, the live player's path (sampled at about 10 points a second) and the kick point into `js/levels/hints.js` (a few KB). Game: pause and fail-card entries, the two-second path drawing on the paused pitch, the two-star cap, the caps and the "on us" fallback. | M |
| Old programmes (R2) | One page listing dailies before the window, one advert each, a `save.archive` list | S |
| Interstitial, off | The gating logic, the one-line card, behind the switch | S |
| Season Ticket state | Stamp on the cover, club office rows (buy, tip, restore), "no advert needed" on every rewarded line | S |
| Measurement on | **Blocker:** `statsUrl` in `one-man-team/js/config.js` is empty, so nothing is measured today and none of the guardrails below can be read. Set the endpoint and add to the session summary: offers shown, adverts watched, fills failed, interstitials shown, purchases by product id, the A/B bucket letter. Still no identifiers in our own messages. | S |
| Paperwork | `privacy.html` rewritten for the advert network and billing; Play Data safety (device or other IDs, collected by the advert SDK); Ads declaration Yes; Advertising ID Yes; in-app products declared; content rating questionnaire redone; gambling category blocked in the advert network | S, but on the critical path |

Not in phase 1: the drawing board, souvenir editions, scrapbook, star milestones, Groundsman's kit, Friendlies,
reminders. If the fortnight is tight, cut in this order: the tip, then Old programmes. Ask the gaffer, the Season
Ticket, the switch file and measurement are the core.

**Launch sequence (recommended):** ship v1.1 with purchases on, rewarded adverts on, the interstitial off. If the
owner accepts a short delay on rewarded adverts too, keep them off for the first 500 production installs to get a clean
baseline, then switch on from the file: no new build needed. If not, read the baseline from the closed-test cohort,
knowing it is small and friendly.

### Phase 2: v1.2 (about 4-6 weeks after launch)

The drawing board, souvenir editions, the scrapbook and monthly sheets, star milestones, style medals, reminders,
Friendlies (free), the Groundsman's kit, the move card image share (free, with the web link on it).

### Phase 3: v1.3 and later

The Weekly Cup, the Second Career pack, Full membership, an Almanac decision, the iOS release with the same catalogue.

### Metrics to watch

| Area | Metric |
|---|---|
| Retention | Day-1, day-7, day-30 by install-date cohort and by bucket; sessions a day, minutes a session |
| Funnel | Clears against starts per fixture; takes per clear; Move on and hint use per fixture |
| Adverts | Rewarded offers shown, watched, fill rate; rewarded views per daily player; interstitials per daily player; eCPM by country (from the network) |
| Purchases | Season Ticket conversion per install by country; tips; refunds |
| Quality | Play vitals (crashes, ANRs); star rating; share of reviews mentioning adverts, paying or difficulty |

### Guardrails

| If | Then |
|---|---|
| Day-1 falls 3 points or more against the baseline or the control bucket, on at least 500 installs | Switch adverts off from the file, investigate, fix before re-enabling |
| Day-7 falls 1.5 points or more | Same |
| Minutes a session fall more than 10 per cent | Turn the interstitial off first, then review rewarded entry points |
| Any fixture: more than 25 per cent of starters use a hint, or more than 15 per cent never clear it | The fixture is too hard. Make it easier in the next release. Never raise thresholds or caps to sell more. |
| One- and two-star reviews mentioning adverts exceed 10 per cent of reviews in a fortnight | Interstitial off; review the rewarded copy |
| Play vitals pass Google's bad-behaviour thresholds (user-perceived crash rate about 1.09 per cent, ANR about 0.47 per cent; check current figures in Play Console) | Pull the advert SDK version or roll back the build |
| A betting or other blocked-category advert is reported | Tighten the network filters the same day |

**Release discipline:** never change level difficulty, help thresholds and monetisation in the same release.
Otherwise no change can be read.

### A/B tests

The game has no install ID; a bucket letter (A or B) drawn on the phone at first open and sent with the day ping is
enough, and is not an identifier. Honest limit: reading day-1 to within about 3 points needs roughly 1,000 installs an
arm (in line with the launch plan's figures). Below that, change one thing a release and compare cohorts.

| Order | Test | Arms | Read |
|---|---|---|---|
| 1 | Interstitial | Off vs on (gated as above) | Day-7, minutes a session, revenue a daily player |
| 2 | Season Ticket price | $1.99 vs $2.99 (Play Console's price experiments for in-app products, if available to this account; otherwise one price a month) | Conversion and revenue per install |
| 3 | Hint entry | Pause menu only vs pause menu plus fail card at the 10th failure | Fixture clears after the 10th failure, hint views, day-1 |
| 4 | Season Ticket mention | Once after season 2 vs club office only | Conversion, day-7 |
| 5 | Hint star cap | Two-star cap vs none | Replays of hinted fixtures, three-star rate |

## 6. Revenue model per 1,000 daily players

**Every number here is an assumption**, not a measurement. Advert rates start from the ranges quoted in
`monetisation-options.md` (Playio and Appodeal summaries: about $2 in lower-income regions, $5 in Europe, $13 to $30 for
US rewarded video); no figure exists for South Africa, Nigeria or Kenya, so the low case assumes the bottom of the
range. The payer rate starts from the 1.83 per cent Unity figure in the same paper, cut for the launch markets, where
most people have no card or store credit (launch plan). We assume 5,000 monthly players for 1,000 daily (a
daily-to-monthly ratio of 20 per cent), a 15 per cent store fee and 30 days a month.

| Assumption | Low | Mid | High |
|---|---|---|---|
| Market mix | SA, NG, KE only | Plus Ireland and some UK | Wider release with tier-one share |
| Rewarded views per daily player per day | 0.3 | 0.6 | 1.0 |
| Rewarded eCPM | $1.50 | $3.00 | $8.00 |
| Interstitial (if kept): views per daily player per day | 0.2 | 0.4 | 0.6 |
| Interstitial eCPM | $1.00 | $2.50 | $6.00 |
| Monthly payers as share of monthly players | 0.3% | 0.8% | 2.0% |
| Net revenue per payer (mostly Season Ticket, local pricing) | $2.40 | $3.00 | $4.00 |

| Monthly result per 1,000 daily players | Low | Mid | High |
|---|---|---|---|
| Rewarded adverts | $14 | $54 | $240 |
| Purchases (15 / 40 / 100 payers) | $36 | $120 | $400 |
| **Total without interstitial** | **$50** | **$174** | **$640** |
| Interstitial, if kept | +$6 | +$30 | +$108 |
| Total in rand (at R18, indicative) | about R900 | about R3,100 | about R11,500 |
| Revenue per daily player per day | $0.0017 | $0.0058 | $0.021 |

How to read it:
- At soft-launch scale (low hundreds of daily players) this is tens of dollars a month. The reason to build it now is to
  learn conversion and tolerance before the wider release, not the money.
- The interstitial is worth about a sixth of the total in every case. One point of day-7 lost to it would cost more than
  it earns once the game grows, which is why it starts off and has a kill rule.
- One-off purchases come from new players, so purchase revenue follows installs, not daily players. Packs and the
  bundle are what make revenue grow with the studio's output (as the November paper said).
- What would move the numbers most: Ireland and the UK in the mix (eCPM and payer rate), the Second Career pack, and
  day-30 retention from the daily.

## 7. What tonight's tester feedback could change

| If testers say | We would change |
|---|---|
| Fixtures in a season stall them (many 16-failure Move ons) | Fix those fixtures first; consider Ask the gaffer earlier (from the 6th failure in the pause menu). Do not ship adverts into a broken funnel. |
| The game is too easy, few fail streaks | Ask the gaffer earns little; the archive and drawing board matter more. Bring R3 into v1.1 if time allows. |
| They play the daily most | Prioritise Old programmes, monthly sheets and reminders; revisit the Almanac sooner. |
| They finish the campaign fast | Bring Friendlies (free) and the Second Career forward. |
| Any sign that help feels like cheating | Keep the two-star cap and reconsider the fail-card entry (pause menu only). |
| Device or crash problems on low-end phones | Test the advert SDK on the cheapest test phone before launch; adverts are heavy on memory. |
| Comments on look or clutter | Keep the hint drawing to a single chalk line, and move the Old programmes link into the club office if the home screen is crowded. |

## Sources

Repository files: `docs/marketing/monetisation-options.md` (competitor prices, payer rate, advert rates, Google's fee),
`docs/marketing/launch-plan.md` (markets, sample sizes, retention thresholds), `docs/marketing/positioning.md`,
`docs/retention/2026-11-26-retention-plan.md` and `-review.md`, `docs/decisions/2026-11-26-design-retention.md`,
`docs/build/2026-11-26-design-retention-build.md`, `docs/STORY.md`, `app/README.md`, `app/package.json`,
`app/store/play-console-answers.md`, `one-man-team/js/game.js`, `one-man-team/js/config.js`, `one-man-team/js/levels/`,
`tools/bots.js`, `tools/scripts/`.

External figures as cited in those files, not re-checked today: Unity's 2024 mobile report via PocketGamer.biz (1.83 per
cent payer rate); Playio's 2026 eCPM round-up and Appodeal regional averages; the SpielFabrique and Xsolla Africa report
via PocketGamer.biz (payment access); Google Play Console Help on service fees. Google's Play vitals thresholds are from
our own knowledge and should be checked in Play Console. The ZAR rate is an assumption.
