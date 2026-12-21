# One-Man Team: monetisation market research

Written 21 December 2026. This updates `docs/marketing/monetisation-options.md` (21 Nov 2026) with current evidence. It does not repeat that paper's options analysis. The owner decides.

Two things have changed since that paper. The game now has 60 fixtures in 8 seasons, 4 drills, a Daily Move and free help when stuck, where the paper assumed about 20 levels. And the owner now wants ads and purchases added for production, with retention going up rather than down.

## How to read this

- **Verified** means a figure I read on the named page on 21 Dec 2026. Each one says who published it and when. Numbers are in the source list at the end.
- **Judgement** sections are mine. They are labelled. They contain no new figures except worked examples whose assumptions are stated.
- Several figures come through secondary write-ups (GameDev Reports, Game Growth Advisor, Playio, appadrevenue.com) because the original reports are gated or chart-only. That is said each time.
- Much of the evidence on ads and retention comes from ad companies (Unity/ironSource, AppLovin-adjacent consultancies, AdMob case studies). They have an interest in the answer. Most of it is correlational, not tested.
- Google Play store pages could not be read from this environment. Prices below are from App Store pages or third-party trackers. Play prices differ.

---

## 1. How comparable games make money today

### Verified

| Game | Model now | Price points (store, as read) | What players say | Sources |
| --- | --- | --- | --- | --- |
| **Does Not Commute** (Mediocre) | Free; one optional "Premium" purchase adding checkpoints | $1.99 per Common Sense Media; $2.99 on US App Store in the Nov paper | Common Sense: without checkpoints you will probably run out of time and restart, "no problem for some and infuriating for others"; rates purchases "very little" | [1], Nov paper |
| **Smash Hit** (Mediocre, same studio) | Free with a one-time Premium unlock (checkpoints, modes, stats, cloud save) | Premium €1.99 (Irish App Store) | 4.5 stars. AppGoblin estimates about 208 million Android installs, 4.52 stars from 4.6 million ratings, and about 73% of revenue from ads and 27% from purchases, using AdMob. The iOS listing says "Contains Advertising" while the description says "free from ads"; I could not settle this | [2], [3] |
| **Retro Goal** (New Star) | Free career, no ads; one-off "Unlimited Version" plus player and currency packs | UK App Store: Unlimited £1.99; Excellent/Outstanding player £1.99/£2.99; Bux £1.99 to £9.99, some bundled with the unlock | 4.4 stars from 1.9k ratings. One visible 2021 review "Paid my 99p gladly" but suspected the difficulty was tuned to push premium players. PocketGamer.biz (Feb 2023): career made free, game stays ad-free | [4], [5] |
| **Score! Hero** (First Touch) | Free with ads, energy, currency, remove-ads | South African App Store: Bux R19.99 to R149.99; 24-hour unlimited energy R59.99; unlimited kicks R59.99; Remove Ads R39.99; Starter Pack R39.99 | 4.6 stars from 19k ratings (ZA). A recent ZA review: ads "too frequent", "back-to-back", more time on ads than play. Review aggregator: about half of 24 visible reviews complain about paying to skip energy waits ("$3 just so I can play the game without waiting"), ads "every five minutes", running "out of videos", and rewinds pushed to sell currency | [6], [7] |
| **Score! Hero 2** | Energy (kicks and passes cost energy), currency | Currency $2.99 to $29.99 (Common Sense, 2021 version data) | Common Sense: refills in about six minutes; few pushes to buy | [8] |
| **Football Playbook: Puzzle Game** | Ads plus consumables plus a weekly product | US App Store: Life $1.99, Hint $1.99, Weekly $3.99 | Too few ratings to show | [9] |
| **Golf Clash** (Playdemic) | Chests on timers, gems, coins; rewarded ad worth one entry fee | Gems $0.99 to $99.99; $0.99 offer after reaching a new tour. Data is from 2017 | Not reviewed here | [10] |
| **Threes!** | Free version launched 2015: limited plays, watch an ad to earn more; paid version removes ads | Paid version $3 (2015) | Not reviewed here | [11] |
| **Alto's Adventure / Odyssey** (Snowman, Noodlecake on Android) | Android free-to-play; launched with opt-in rewarded video only (coins, revive); later added coin purchases and extra revives | Prices not given | Publisher (2018): ads were first the largest earner; purchases later slightly ahead; 35 million+ Android players. Founder would "err on the side of premium" to avoid designing around monetisation | [12] |
| **Monument Valley 3** (ustwo) | Back on mobile from 3 Dec 2025 after Netflix delisting: first chapters free, the rest by one-time purchase | Price not found | Not reviewed here | [13], [14] |
| **Mini Metro** | Paid, no ads or purchases (per a deal listing's title) | Not verified | Not reviewed here | [15] |

Not researched: Kairosoft, Lonely One. Golf Clash data is old.

### What the pattern says (judgement)

- The small, well-liked games sell **one thing once**, at **$1.99 to $2.99** (DNC, Smash Hit, Retro Goal, Monument Valley 3's unlock). The large or imitative football games sell **retries and waiting** (Score! Hero energy, Football Playbook lives and hints). Their reviews complain about exactly that.
- Mediocre's own numbers, as estimated by AppGoblin, suggest a free premium-feel game at very large scale can earn most of its money from ads. That depends on huge volume and is an estimate, not a reported figure.
- Snowman's history is the closest match to what the owner wants: launch with **opt-in rewarded only**, add purchases later, purchases eventually overtake ads.

---

## 2. Hybrid monetisation benchmarks

### Verified

**Market shape**
- Sensor Tower, via GameDev Reports (Jul 2026): games with ads rose from 45% (mid-2021) to 56% (May 2026). Puzzle games take 53% of all in-game ad revenue. In India, Indonesia and Brazil ads are about 55 to 70% of game revenue; in the US, Canada, South Korea and Japan purchases are 77 to 90%. AppLovin (36%) and AdMob (29%) carry about two-thirds of game ad revenue. [16]
- TopOn H1 2025: in casual games, rewarded video is about 39% of ad revenue and interstitials about 44%, though the summary and table conflict on which is which. Over 72% of developers surveyed use purchases plus ads. [17]

**ARPDAU (revenue per daily player)**
- Game Growth Advisor (Mar 2026, updated Nov 2026), a compilation whose underlying sources I did not trace: ads-only casual $0.01 to $0.05; hypercasual $0.03 to $0.08; hybrid-casual with purchases at 40 to 60% of revenue $0.15 to $0.50. [18]
- No primary ARPDAU benchmark for small puzzle-action games was found.

**Rewarded engagement (share of daily players who watch at least one)**
- Unity Mobile Growth and Monetisation Report 2024 (2023 data), via PocketGamer.biz: casual 36%, word 38.4%, RPG 37.6%, **sports and trivia 27.3% (lowest)**. **Context-sensitive placements (e.g. out of resources) 38.1%; placements between levels 23.8%.** Titles with more than 15 placements reached up to 46%. [19]
- Rewarded views per daily player: **no measured benchmark found.** Game Growth Advisor says the "3 to 5 a day" figure in circulation is a design recommendation nobody has measured. [18]

**Purchases**
- Unity 2024 report, via PocketGamer.biz: 1.83% of mobile gamers make a purchase; 28.81% of first-time spenders buy again, mostly within 30 days. "Ad removal" was 7% in the first week and 0.9% three weeks in. The article does not make clear whether that is a share of purchases or of players. [20]
- Unity blog (Feb 2025): about 3% of players convert in successful free-to-play titles (games earning over $10k in 2023). [21]
- Mistplay and AppsFlyer (US, 2023 to 2024 data), via GameDev Reports: puzzle games have the highest share of day-30 payers, 7.06% on Android. The page does not define the base; I read it as payers among players still active at day 30, not among installs. [22]

**Remove-ads**
- GameBiz Consulting's audit of 40 top-downloaded games (PocketGamer.biz, Jan 2025): 34 showed interstitials, 33 of them on day 0. Of 27 level-based games, 24 showed one after every level. Standalone "No ads" cost $2.50 to $10, about $5 typical; weekly no-ads subscriptions $4.99 to $7.99. About a quarter were unclear about what "No ads" removes; the largest group removed interstitials only. $0.99 forever is described as a thing of the past. [23]
- AppMagic Monetization Report 2025: in hybrid-casual, "no-ads offers rarely reach the top, giving way to ad-skip tickets"; revenue comes from cheap currency packs and offers shown after a level failure. [24]
- Breakout Ninja (2017, old): $1.99 ad removal converted 0.08% of 650,000 first-week downloads; $1,100 from the purchase against $23,000 from ads. [25]

**Starter packs and offers**
- AppMagic 2025: puzzle median offer price $1.99 (average $5.69 Google Play, US); hybrid-casual median $4.99. [24]
- Deconstructor of Fun guest survey of 54 free-to-play developers (Apr 2024): 59% would price a starter pack under $5; the author argues starter packs are often priced too low. [26]

**Season or battle passes**
- AppMagic 2025: a season pass ($4.99 to $10.99) was in "nearly all" top hybrid-casual titles by mid-2025, about 11% of revenue in its chart. [24]
- AppMagic Casual LiveOps H1 2025: paid pass share of casual event monetisation fell from 16% to 13% between Q1 and Q2 2025; puzzle games use paid passes about 1.5 times as often as the casual average. [27]

**Subscriptions**
- Xsolla (Sep 2025, a payments vendor): subscribers bring 2.5 to 4 times more monthly revenue, with 30-day retention "nearly double". No casual-specific or ad-free figures. [28]
- African founders to PocketGamer.biz (Mar 2026): one knows of no studio that has survived "on subscriptions alone". [29]
- Deconstructor of Fun (Feb 2026): non-game apps overtook games in purchase revenue in 2025 mainly through subscriptions; no game-subscription figures. [30]

### Judgement

- For a game in the **sports** category with **no scarcity** (unlimited retries, free help), expect rewarded engagement **below** Unity's 27.3% sports figure, not above it. Few players hit a wall, so there are few moments when a reward is worth 30 seconds.
- **Worked example, not a forecast.** 1,000 daily players × 20% watching × 1.5 views each = 300 views a day. At an assumed blended $3 eCPM for a South Africa/UK/US mix that is about $0.90 a day, or roughly $0.001 per daily player. That is far below even Game Growth Advisor's ads-only casual range. The 20%, 1.5 and $3 are my assumptions.
- A subscription or VIP tier does not fit. There is no recurring scarcity to relieve, and the launch markets struggle to pay at all.
- A season pass fits the theme (8 seasons; "Season Ticket" is a natural name). But a pass is only worth paying for if there is new content each season. Treat it as an Update 2+ option tied to the Daily Move and new fixtures, not a launch product.

---

## 3. Can rewarded ads raise retention? When do interstitials hurt?

### Verified evidence that rewarded ads go with better retention

| Finding | Source and strength |
| --- | --- |
| Players who watched 1 rewarded ad in their first week had 30-day retention of at least 50%, against a 13% benchmark. Watching 1 to 6 ads went with 53 to 68%. Watchers were also 4.5 times likelier to buy and had 34% more daily sessions after their first ad. | ironSource/Unity, Aug 2022, 8 large apps [31]. **Correlational:** engaged players both watch ads and stay. It does not show that ads cause retention. |
| Replacing an interstitial-heavy setup with rewarded placements at natural pauses: ARPDAU +10%, day-30 retention +5%, rewarded revenue +30%. | AdMob case study, Deguci Games (car-parking simulators), "publisher results 2025" [32]. Publisher-reported; method not given. |
| Offerwall users retained 45.8% better on day 1 and 86.1% better on day 7 than users of rewarded video and interstitials. | Unity 2024 report via PocketGamer.biz [19]. Correlational. Offerwalls do not suit this game. |

### Verified evidence on interstitials

| Finding | Source and strength |
| --- | --- |
| In November 2025 data across one consultancy's casual and midcore portfolio, interstitial churn was consistently higher than rewarded. On Android, rewarded day-1 churn was mostly under 2% (up to about 4% for some networks). Interstitial day-1 churn was 5 to 10%, over 15% in one case, and one network's curve ran 12.1% (D1), 9.7% (D3), 8.4% (D7). AdMob and Chartboost had the lowest churn. | GameBiz Consulting via Unity AdQuality, PocketGamer.biz, Mar 2026 [33]. No sample sizes or tests. |
| A single exposure to a disruptive ad feature raises churn 6 to 7%. Quitting rates triple when such ads appear on end cards or reward screens. Casual players are 30 to 50% more likely to churn after one. 52% quit entirely after repeated exposure. | Deloitte, 7,000 gamers plus a 50-person diary study, Jun 2025 [34]. Survey and diary, not in-game tests. |
| Players shown interstitials early watched 8% fewer rewarded ads, and 14-day value excluding interstitial revenue was 7% lower. | Airflux, Apr 2025, one game, observational [35]. |
| **Counter-evidence:** raising interstitial frequency 1.6 times gave +23% interstitial revenue, +2% rewarded and +9% purchase revenue in another game. In a hybrid game, interstitials "didn't harm retention but underperformed". Adding interstitials before the results screen raised interstitial revenue up to 24% with "no sign" of added frustration. | Airflux [35]; GameBiz Consulting, PocketGamer.biz, Oct 2025 [36]. Single cases. |
| Offering a rewarded "continue" after failure too early **cannibalised purchases**. Delaying it until players had cleared more levels fixed this. | GameBiz Consulting, Oct 2025 [36]. |

### Judgement

- The evidence that rewarded ads **cause** better retention is weak. What is well supported is that **opt-in ads cost far less retention than forced ones**, and that ads interrupting a reward or result screen do the most harm.
- That matters here because One-Man Team's result screen (the replay of your move plus stars) **is** the reward screen. An interstitial there is the worst-case placement in Deloitte's data. Moves last 5 to 15 seconds, so an interstitial every level, the norm among top games, would mean more time on ads than playing.
- The interstitial counter-evidence comes from games with long sessions and big volumes. A small studio cannot run the A/B tests needed to find a safe frequency. Recommendation: **no interstitials, no banners.**
- If rewarded ads are to help retention, they have to give players something new to come back for (an extra Daily Move attempt card, a kit, a bonus fixture), not relieve a pain the game does not have.

---

## 4. eCPM and payments by market

### Verified eCPM (US$ per 1,000 views, Android)

| Market | Rewarded | Interstitial | Source, period |
| --- | --- | --- | --- |
| United States | 30.25 | 16.15 | Tenjin × CAS.AI, games, Q2 2024, via GameDev Reports and appadrevenue.com [37], [38] |
| United States (wider sample) | about 13.2 | about 12.3 | Appodeal Q4 2024, all apps, read from a chart by Playio [39] |
| United Kingdom | 21.60 | 10.40 | Tenjin × CAS.AI Q2 2024, via appadrevenue.com [38] |
| Germany | 14.07 | 7.30 | same [38] |
| Brazil | 3.08 | 2.79 | same [38] |
| Europe and North America, casual | 8.90 | 4.36 | TopOn H1 2025 [17] |
| Europe (region) | about 5.1 | about 3.6 | Appodeal Q4 2024 via Playio [39] |
| Latin America (region) | about 1.8 | about 1.3 | same [39] |
| India, casual | 0.10 (doubtful chart reading) | 0.47 | TopOn H1 2025 [17] |
| South Africa | **not found** | **not found** | appadrevenue.com shows $2.50 / $1.10 but labels it a calculator estimate, not data [38] |
| Nigeria | **not found** | **not found** | same estimate label [38] |

Trend notes: Bidlogic data via Playio: UK Android rewarded +23% Q3 to Q4 2025; India Android rewarded −5% Q1 to Q2 2026 [39]. African founders say African eCPMs are "substantially lower" than tier-one markets but give no figures [29], [40].

The two US figures differ by more than two times because the samples differ (games-only vs all apps). Use the lower one for planning.

### Verified payments and pricing

- **Card access:** Nigeria credit-card penetration is about 3.5% (PocketGamer.biz, Apr 2026) [40]. About 90% of people in Africa lack a credit card or app-store credit (Feb 2026 report, cited in the Nov paper).
- **South Africa:** Vodacom says customers can charge Google Play purchases to their Vodacom bill. Play vouchers and the VodaPay virtual card are also listed [41]. I found no current Google page listing other South African carriers. A 2017 list named Telkom [42].
- **Google Play pricing mechanics:** Play converts your base price using exchange rates and "locally relevant pricing patterns". **From 27 Oct 2025 pricing templates were withdrawn**; prices are now set per product, in Play Console or through the API [43]. Sub-dollar pricing has been available in South Africa, Nigeria, India and Brazil since before 2021 [44]. The exact ZAR minimum and generated ZAR tiers: **not found**. Read them in Play Console.
- **ZAR reference points (App Store, not Play):** Score! Hero's Remove Ads and Starter Pack are both R39.99; its smallest pack R19.99 [6].
- **Market mix:** ads earn 55 to 70% of game revenue in India and Brazil; purchases 77 to 90% in the US [16].

### Judgement

- Revenue will be dominated by **UK and US players** whichever model is chosen. A UK rewarded view is worth roughly 7 times a Brazilian one on the Tenjin figures, and South African and Nigerian values are lower still, though unmeasured.
- In South Africa a single purchase is reachable (cards, Vodacom billing, vouchers). In Nigeria it mostly is not. There, rewarded ads are the only way to earn and the only route to any paid benefit. This argues for every paid benefit also being **earnable by watching**, which matches the owner's position.

---

## 5. What players accept and what they hate

### Verified

- **Review study** (5 million App Store and Play reviews of 32 apps, 2014 to 2019; arXiv 2020): of ad complaints, "too many ads" made up 45.5%, frequency 25.0%, pop-ups 13.5%, ad length 12.1%, ad-caused crashes 10.1%. 76% of ad-related reviews were low or neutral ratings [45].
- **Format preference** (AdColony survey of 300+ app users, 2021, via YouGov): 36% called rewarded video the most acceptable format; 27% called interstitials "completely unacceptable" [46]. Unity (2023 report via a 2025 blog): over 60% of players are interested in rewarded placements [21].
- **Football-specific complaints** (Score! Hero reviews): paying to skip energy waits, 24-hour unlimited energy felt as poor value, ads every few minutes, rewarded videos running out, rewinds tied to currency [6], [7].
- **Accepted:** Retro Goal's cheap one-off unlock ("Paid my 99p gladly"), with suspicion that difficulty was tuned to sell [4]. DNC's checkpoint unlock rated "very little" purchase pressure [1].
- **Remove-ads confusion:** a quarter of top games are unclear what "No ads" removes [23]. Support forums carry "paid for no ads and still got ads" threads (SEGA and EA titles, Apple communities). I did not count them, so this is only evidence that the complaint exists.
- **AdMob rules for rewarded ads** (AdMob Help): the player must opt in each time, for example by tapping "accept"; the action and the reward must be disclosed before the ad; wording must be neutral and must not push; the reward must be delivered. Rewarded interstitials need an intro screen with a working "no" option [47].

### Judgement: rules for One-Man Team

1. Every ad is the player's choice, offered at a moment they would want it. No ad after a move, before the replay or on the result screen.
2. Never sell or ad-gate retries. Instant, unlimited retry is the game's promise and the gap against Score! Hero.
3. A purchase should say exactly what it removes or adds. If there are no forced ads, do not sell "Remove ads". Sell "Skip the ads: get every ad reward free", and say rewarded offers disappear.
4. Do not tune difficulty to sell help. Retro Goal's reviewer spotted it. The funnel rule in `launch-plan.md` (no fixture where more than 15% of starters never clear) is the safeguard.
5. Never run out of rewarded videos mid-session ("ran out of videos" is a Score! Hero complaint). If no ad fills, grant the reward anyway or hide the button.

---

## 6. Retention benchmarks for setting targets

### Verified

| Source | D1 | D7 | D30 | Notes |
| --- | --- | --- | --- | --- |
| GameAnalytics 2026 (2025 data, 16,262 games), via GameDev Reports [48] and an investgame.net summary [49] | median about 22%; top 25% just above 30%; top 10% about 40% | median just under 4%; top 25% 6 to 7%; top 10% 11 to 12% | median 0.7 to 0.8%; top 25% 1.6 to 1.8%; top 10% about 4% | All genres; sample skews to indie and early-stage games. D1 fell in 2025 |
| GameAnalytics 2025 (2024 data) [50] | top 25%: iOS 31 to 33%, Android 25 to 27% | median 3.4 to 3.9%; top 25% 7 to 8% | 75% of games under 3% (D28) | Puzzle named among the best genres for medium and long-term retention; no puzzle figures in text |
| AppsFlyer casual and puzzle, Android (2022 data), via Game Growth Advisor [18] | 28 to 32% | 9 to 12% | 3.5 to 5% | Older; marketed apps |
| Adjust 2026 (2025 data, paid-acquisition sample) [18] | 27% (all genres) | not given | not given | Adjust 2025 report: D30 5% average [51] |
| Reference set proposed by the investgame.net author [49] | 35% | 15% | 5% | Replaces the older 40/20/10 rule of thumb |

**Genre-level puzzle retention for 2025 to 2026: not found in readable form.** GameAnalytics' genre charts are images.

### Judgement: targets for One-Man Team

These are consistent with the go/no-go thresholds already in `launch-plan.md`.

| Metric | Floor (rethink) | Target | Stretch | Reasoning |
| --- | --- | --- | --- | --- |
| D1 | 25% | 35% | 40% | Top-quartile Android D1 is about 25 to 27%; 35% is the launch plan's "go" |
| D7 | 4% | 8 to 10% | 12% | 8% clears GameAnalytics' top quartile; 12% is top-decile |
| D30 | 1% | 2 to 3% | 4% | 60 fixtures plus the Daily Move should hold some players for a month; 4% is top-decile |

**Monetisation guardrail:** after adding ads and purchases, D1 and D7 for the new cohorts must not fall by more than about 2 points against the last ad-free cohort. With cohorts in the low hundreds that is within the noise (see the error table in `launch-plan.md`), so a large fall is the only thing that can be detected. Judge on the funnel and session counts too.

---

## 7. What this means for One-Man Team (judgement)

1. **The core tension.** The game gives away the two things hybrid games sell: retries and help. That is right for retention and reviews, but it leaves rewarded ads very little to offer. Expect low engagement unless new, positive reasons to watch are added.
2. **Rewarded placements worth building**, all optional, all also earnable by play:
   - **Kit and programme cosmetics**: watch to unlock a kit now instead of earning it with stars.
   - **Daily Move "second card"**: one extra scored attempt or a ghost of the leader's line after you have finished (the free attempt stays). This uses the context-sensitive moment that Unity found engages best.
   - **Gaffer's line**: watch to see a working route on a fixture you have tried, say, 5 times. It sits before the free "Move on", and does not replace it.
   - **Not**: ads for retries, extra seconds or slow aim. Those are already free and should stay free.
3. **One purchase at launch, about $2.99 / £2.49 locally priced** ("Season Ticket" or "Club Member"): every ad reward without ads, all current cosmetic kits, and supporter credit. Compare DNC, Smash Hit, Retro Goal at $1.99 to $2.99. Check the ZAR price Play generates against the R39.99 reference.
4. **No interstitials, banners, energy or subscriptions.** The evidence on interstitials is mixed for big games, but the placement here would be the result screen, the worst case in Deloitte's data. Sports-category opt-in engagement is already the lowest of the genres Unity measured.
5. **Later, if D7 holds:** paid fixture packs (from the Nov paper) and possibly a cosmetic Season Pass tied to new seasons. Hybrid-casual passes are at $4.99 to $10.99, and puzzle uses passes more than casual does.
6. **Set expectations.** With these markets and this design, ad income per daily player will be at the bottom of, or below, the ads-only casual range. The purchase from UK and US players is likely to be the larger earner. This is inference from the comparables and eCPM data, not a measured result.

---

## 8. Long-term pull: evidence

Added 21 December 2026 after the owner's report. He loved the game for the first week, then forgot it and felt no pull back, having played every test pack several times. He also challenged the no-energy stance, citing Score! Hero. Same rules as above: verified figures name their source; judgement is labelled.

### 8.1 Which mechanics measurably lift D7 to D30

Measured, published effect sizes for single features are rare. Most of what follows comes from vendor case studies or observational data. **Where a number exists it is small: 1 to 3 points, not multiples.**

| Mechanic | Best evidence found | Strength |
| --- | --- | --- |
| **Daily challenge** | MobilityWare Solitaire: a "Daily Challenge" tested over 31 days on three 10% groups against a 70% control. After rolling out the winner, DAU rose nearly 4% and D1 to D28 retention rose 1 to 3%. Ad impressions and revenue rose too. No date; cadence of the winning variant not stated [53] | Real controlled test, vendor-published, small effect |
| **Shareable daily (Wordle, NYT)** | NYT games were played 11.2 billion times in 2025, Wordle 4.2 billion of them; NYT's games head wants "a very healthy daily habit", not "24/7 engagement" [55]. Wordle plays fell from 5.3 billion (2024) to 4.2 billion (2025); NYT hopes a TV show will "re-energize" lapsed players [56]. In 2023 NYT said players who play more games retain better, without figures [54] | Scale proof that a daily habit can last years; it also decays; no retention rate published |
| **Streaks** | Duolingo A/B test (2020, not a game): separating the streak from the daily goal raised day-14 retention 3.3% and DAU 1%. Learners on a 7-day streak were 2.4 times likelier to return next day; that is correlation [52] | Controlled test, non-game |
| **Season / paid pass** | Royal Match: the Royal Pass went with a 2% D30 rise (June 2021); timed "King's Nightmare" levels with a near 3% D14 rise month on month (March 2022), which Naavik says is attributable only if the levels caused it. Royal Match ships new levels every two weeks [57] | Observational, analyst-reported |
| **Leagues and tournaments** | A Google Play case study is titled "SYBO Games boosts engagement by 45% with Leagues" (Subway Surfers); the page itself could not be opened, so design and metric are unknown [75]. Trackmania's Cup of the Day (PC daily tournament): about 1 in 4 paying entrants never return after one cup; about 26,000 paying players with more than 10 cups played none in 2024, over half of them once daily or every other day players; daily field below about 2,500 since spring 2024 [62] | Headline only; hobbyist analysis of public data |
| **Daily quests / missions** | An indie developer (2025) expects a "minor increase", calling 1 to 2% worth taking and 10% "a miracle" [71]. Deconstructor of Fun (2024) calls missions among the most effective retention tools but gives no numbers [72] | Opinion |
| **Social / friends** | Socially referred players had "up to 67%" higher retention and 63% more lifetime sessions (GetSocial, 60 million players, 2018) [63]. In a 51,000-player multiplayer study (2017), achievements predicted longevity early, and friends became the strongest predictor only at the top level [76] | Vendor or academic, old, selection effects |
| **Rewards store / loyalty** | World of Carrom: store users against matched controls, D7 62.5% vs 58.9% (+3.6 points) over 14 days in April 2026 [73] | Matched observational, vendor |
| **Push notifications** | Pushwoosh 2025: game push click-through 0.46% to 1.05% (action and hypercasual, iOS and Android); no retention effect measured [65] | No retention evidence |
| **Industry opinion** | ZBD survey of 195 industry leaders (2026): live ops and events rated most effective for ad-funded games; community and social for purchase-funded games [64] | Opinion |
| **Ghost racing, async friend challenges, club building, collections, narrative drip** | **No measured retention figures found.** Retro Goal added weekly and all-time leaderboards to its Apple Arcade version (version 1.1.2) [67] | Not found |

### 8.2 Energy and lives: what they do and what the evidence says

**How Score! Hero's energy works (verified, older sources):**
- Five hearts of five bars each. Being intercepted or tackled costs at least two bars, depending on how many moves the play needs; a missed shot in range costs one bar and you redo the whole play. One free rewind a day, then 10 Hero Bux each. 100 Bux refills at once, or about $3 buys 24 hours of unlimited energy (Level Winner guide, May 2021) [59]. Trusted Reviews says the longest pass chains can drain all energy in one attempt, and about 15 minutes' wait restores enough to continue [60]. Pocket Gamer (2015) said the system "changes the design in ways that can be frustrating" [61].
- **Energy is charged on failure, per attempt, not per level.** That is the opposite of One-Man Team's instant unlimited retry.
- **Score! Hero 2 did not drop energy.** Kicks and passes spend energy; misses reduce it; it refills in about six minutes; early rewinds are free, later ones paid (Common Sense Media, 2021 version) [8]. The current South African App Store page for Score! Hero still sells 24-hour unlimited energy and unlimited kicks at R59.99 each [6]. Reviews resent paying to skip the wait [7].

**Evidence on pacing and retention:**
- The only controlled study found: "Serious Snacking" (CHI 2021, as summarised by GameAnalytics, Mar 2025). In a 350-level mobile puzzle game, **"blocking" (play limited to 10 minutes every 8 hours) and "completion" goals (48 missions) produced the most sustained play, about 20 to 25 days, against about 10 days for other mechanics.** Timed power-up waits produced heavy early play then a quick drop. Caveats: 99 players, three weeks, a serious game, uncontrolled conditions [58].
- No study was found that isolates energy's effect on D30 in commercial casual games. Energy exists in Score! Hero to sell refills (see the R59.99 products), not only to pace play. Design writing argues that punishment systems which extend the lost state discourage play, and separates them from plain fail states that only end the attempt; this is argument, not data [74].

**Judgement on the owner's challenge.** The owner's problem is **content burn**, not retry abuse. Energy fixes burn by rationing attempts and charging for failure, which collides with the instant retry. The snacking study suggests the pacing half of energy can work without the punishment half: limit **how much new content unlocks per day**, not how often you may retry. In practice: a real-time matchday calendar, where the next fixture or fixtures unlock each day while every unlocked fixture stays replayable without limit. That keeps the "no punishment for retrying" value, and gives a reason to come back tomorrow. Energy as Score! Hero does it remains the wrong tool here.

### 8.3 Does Not Commute and Retro Goal over the long run

- **Does Not Commute:** no retention data found. Macworld (2015) said the $2 checkpoint unlock "trims some of the monotony from repeated play" and that the stories stayed funny after several viewings [68]. Pocket Gamer scored it 4 out of 5 in 2015 [77]. I found no evidence that Mediocre extended it with new content. Its long-lived title is Smash Hit, whose Premium unlock sells alternative game modes and checkpoints [3]. I found no reviews quoted that say "finished it", so that point is unverified.
- **Retro Goal:** AppMagic (Nov 2021) estimated about $67,000 revenue from 431,000 downloads in its first five months, against about $3 million from 3.4 million for Retro Bowl. It called retention "rather low" for both, with users engaged "for a few days at best" [66]. New Star then made the career free (2023) [5]. On the Apple Arcade edition it added a Global Champions campaign, controller support, a turbo mode, yearly team and kit updates and weekly and all-time leaderboards [67]. Retro Goal's career is open-ended seasons with variable season length [4], not a fixed set of levels.

**Judgement.** The two closest comparables did **not** solve long-term pull either. Their longevity, where it exists, comes from replayable systems (endless modes, procedural seasons, leaderboards) and from steady acquisition through features and virality, not from a finite campaign. A finite 60-fixture campaign without a repeatable layer will behave like DNC: loved, finished, forgotten.

### 8.4 How fast players exhaust about 60 levels

- **No published benchmark for level-consumption speed in casual puzzle games was found.**
- Proxy data: top-quartile mobile games average 5.3 to 5.7 sessions a day of about 5.2 minutes, 22 to 24 minutes a day (GameAnalytics 2026) [48]. On Steam, a 30 to 39% clear rate counts as good, and long-run drop-off typically settles around 30% or lower; 10% or fewer go for 100% (Game Developer, 2020) [69]. Royal Match adds levels every two weeks to stay ahead of players [57]. A Nordcurrent executive (2026) says mid-game churn follows when progression flattens and players reach meaningful goals too quickly [70].
- **Worked example (judgement, assumptions stated):** if a fixture takes 1 to 3 minutes including retries, and an engaged player plays 20 minutes a day, that is 7 to 20 fixtures a day. **60 fixtures last about 3 to 9 days.** That matches the owner's "first week". Replace the assumptions with the soft launch's own `last` and level-time events.

### 8.5 What this means (judgement)

1. **The owner's experience is the expected curve for a finite game, not a bug in it.** Expect D7 to be decent and D30 near the median unless a repeatable layer exists.
2. **Pace content, not retries:** a matchday calendar (fixtures unlock day by day in real time; all unlocked fixtures stay replayable without limit). It is the non-punishing half of energy, and it is the mechanic the only controlled study favours.
3. **Make the Daily Move the spine:** streak, a weekly league table of Daily Move times, and a shareable result. Expect 1 to 3 points of retention from each, not a transformation.
4. **Give mastery a reason to replay:** global or friend leaderboards per fixture and ghosts of the best line. These are cheap given the existing replay system, but **unmeasured** in the literature.
5. **A repeatable mode** (for example a random cup run built from the move generator) is the strongest lesson from Smash Hit's extra modes and Retro Goal's open-ended seasons. It is also the biggest build.
6. **Do not adopt Score! Hero energy.** It charges for failure per attempt. Score! Hero kept it in the sequel mainly as a revenue line, and reviews resent it.

---

## Sources

All read 21 December 2026 unless stated.

1. Does Not Commute review, Common Sense Media: https://www.commonsensemedia.org/app-reviews/does-not-commute
2. Smash Hit, AppGoblin (store data last updated 30 Mar 2026): https://appgoblin.info/apps/com.mediocre.smashhit
3. Smash Hit, App Store (Ireland): https://apps.apple.com/ie/app/smash-hit/id603527166
4. Retro Goal, App Store (UK): https://apps.apple.com/gb/app/retro-goal/id1535765855
5. F2P scores a win with Retro Goal's monetisation strategy changes, PocketGamer.biz, 9 Feb 2023: https://www.pocketgamer.biz/f2p-scores-a-win-with-retro-goals-monetisation-strategy-changes
6. Score! Hero, App Store (South Africa): https://apps.apple.com/za/app/score-hero/id847492141
7. Score! Hero reviews, JustUseApp (undated reviews): https://justuseapp.com/en/app/847492141/score-hero/reviews
8. Score! Hero 2 review, Common Sense Media: https://www.commonsensemedia.org/app-reviews/score-hero-2
9. Football Playbook: Puzzle Game, App Store (US): https://apps.apple.com/us/app/-/id6758202779
10. How does Golf Clash monetise?, PocketGamer.biz, 4 Aug 2017: https://www.pocketgamer.biz/how-does-golf-clash-monetise/
11. Free version of Threes now available on Google Play, powered by ads, Droid Life, 11 Jun 2015: https://www.droid-life.com/2015/06/11/free-version-of-threes-now-available-on-google-play-powered-by-ads/
12. Interview with Snowman's Ryan Cash, Android Authority, 5 Aug 2018: https://www.androidauthority.com/interview-altos-snowman-ryan-cash-891232
13. Monument Valley 3 returns to Android and iOS this December, PocketGamer.biz (2025): https://www.pocketgamer.biz/monument-valley-3-returns-to-android-and-ios-this-december
14. Monument Valley 3 released for free on Android and iOS without Netflix, Mobile Gamer Brasil, Dec 2025: https://www.mobilegamer.com.br/en/2025/12/monument-valley-3-released-for-free-on-android-and-ios-without-netflix.html
15. Mini Metro deal listing, HotUKDeals (title only used): https://www.hotukdeals.com/deals/mini-metro-by-dinosaur-polo-club-no-ads-or-in-app-purchases-android-game-app-5022079
16. Sensor Tower: Mobile Game Ad Monetization in 2026, GameDev Reports, 23 Jul 2026: https://gamedevreports.substack.com/p/sensor-tower-mobile-game-ad-monetization
17. TopOn Global Mobile Games Monetization Report 2025 H1: https://mores.toponad.com/reports/TopOn%20Global%20Mobile%20Games%20Monetization%20Report%20_%202025%20H1.pdf
18. Mobile game KPIs and benchmarks 2026, Game Growth Advisor, 17 Mar 2026 (updated 17 Nov 2026): https://gamegrowthadvisor.com/blog/2026-03-17-mobile-game-kpis-benchmarks-2026/
19. Unity: global rewarded ad engagement rose by 3.2% in 2023, PocketGamer.biz, 17 Sep 2024: https://www.pocketgamer.biz/unity-global-rewarded-ad-engagement-rose-by-32-in-2023
20. Less than 2% of mobile gamers make an in-app purchase, PocketGamer.biz, 17 Sep 2024: https://www.pocketgamer.biz/less-than-2-of-mobile-gamers-make-an-in-app-purchase
21. Rewarded ad systems: are they right for your game, Unity blog, 13 Feb 2025: https://unity.com/blog/rewarded-ad-systems
22. Mistplay and AppsFlyer: Players in Mobile Games in the US in 2025, GameDev Reports, 27 May 2025: https://gamedevreports.substack.com/p/mistplay-and-appsflyer-player-loyalty
23. How top 100 downloaded games implement interstitial ads and related in-app purchases, PocketGamer.biz (GameBiz Consulting), 28 Jan 2025: https://www.pocketgamer.biz/the-key-to-success-how-top-100-downloaded-games-implement-interstitial-ads-and-related-in-app-purchases
24. AppMagic Monetization Report 2025 (PDF), with Mobidictum summary of 4 Dec 2025: https://appmagic.rocks/files/img-blog/EN_Monetization_Report_2025.pdf and https://mobidictum.com/?p=206655
25. Breakout Ninja dev highlights the waning appeal of ad-removal IAPs, Game Developer, 18 Jan 2017: https://gamedeveloper.com/business/-i-breakout-ninja-i-dev-highlights-the-waning-appeal-of-ad-removal-iaps
26. Pricing starter packs: when conversion is king, we may price too low, Deconstructor of Fun, 8 Apr 2024: https://www.deconstructoroffun.com/blog/2024/4/8/free-to-play-starter-pack-pricing-when-conversion-is-king-we-may-price-too-low
27. AppMagic Casual LiveOps Report H1 2025 (PDF): https://appmagic.rocks/files/img-blog/Casual_LiveOps_Report_H1_2025.pdf
28. How game subscriptions are redefining mobile game monetization, Xsolla, 12 Sep 2025: https://xsolla.com/blog/how-game-subscriptions-are-redefining-mobile-game-monetization
29. Africa's monetisation debate: founders weigh in, PocketGamer.biz, 12 Mar 2026: https://www.pocketgamer.biz/africas-monetisation-debate-founders-weigh-in-on-mobile-pc-and-the-realities-of-game-revenue
30. State of Mobile 2026: 9 trends that matter, Deconstructor of Fun, 2 Feb 2026: https://www.deconstructoroffun.com/blog/2026/2/2/state-of-mobile-2026
31. Understanding the impact of rewarded ads on IAP, retention and engagement, Unity (ironSource), 24 Aug 2022: https://unity.com/blog/understanding-the-impact-of-rewarded-ads-on-iap-retention-and-engagement
32. Deguci Games boosts ARPDAU by 10% with rewarded video, AdMob case study (publisher results 2025): https://admob.google.co.in/home/resources/deguci-games-boosts-arpdau-by-10-percentage-with-rewarded-video/
33. What our data reveals about ad quality and player churn in mobile games, PocketGamer.biz (GameBiz Consulting), 24 Mar 2026: https://www.pocketgamer.biz/what-our-data-reveals-about-ad-quality-and-player-churn-in-mobile-games/
34. Deloitte press release on improving mobile game advertising, 10 Jun 2025: https://www.deloitte.com/us/en/about/press-room/deloitte-improve-mobile-game-advertising.html
35. Are interstitial ads really bad for monetization?, Airflux, 14 Apr 2025: https://airflux.ai/blog/interstitial-ads-monetization
36. What five in-game ad experiments taught us, PocketGamer.biz (GameBiz Consulting), 27 Oct 2025: https://www.pocketgamer.biz/what-five-in-game-ad-experiments-taught-us-about-player-behaviour-and-revenue/
37. Tenjin: Ad Monetization in Mobile Games in Q2'24, GameDev Reports, 25 Sep 2024: https://gamedevreports.substack.com/p/tenjin-ad-monetization-in-mobile-00b?open=false
38. Mobile ad eCPM by country, appadrevenue.com (updated Dec 2026; measured figures from Tenjin × CAS.AI Q2 2024): https://www.appadrevenue.com/guides/mobile-ad-ecpm-by-country
39. Mobile game eCPM benchmarks 2026, Playio: https://blog.playio.co/mobile-game-ecpm-benchmarks-2026
40. Why monetisation in Africa is still a retention problem, PocketGamer.biz, 13 Apr 2026: https://www.pocketgamer.biz/why-monetisation-in-africa-is-still-a-retention-problem
41. Google Play, Vodacom: https://www.vodacom.co.za/vodacom/shopping/google
42. Accepted payment methods on Google Play Store, Beebom, 4 Jan 2017: https://beebom.com/accepted-payment-methods-google-play-store-ultimate-list
43. Set up your app's prices, Google Play Console Help: https://support.google.com/googleplay/android-developer/answer/6334373?hl=en
44. Sub-dollar pricing expansion in 20 markets, Android Developers Blog, 4 Mar 2021: https://android-developers.googleblog.com/2021/03/sub-dollar-pricing-expansion-in-20.html
45. An empirical study of in-app advertising issues based on large-scale app review analysis, arXiv 2008.12112 (2020): https://arxiv.org/pdf/2008.12112
46. Rewarded ads are most acceptable format, YouGov, 17 Mar 2021: https://yougov.com/articles/34758-rewarded-ads-are-most-acceptable-format
47. Policies for ad units that offer rewards, AdMob Help: https://support.google.com/admob/answer/7313578?hl=en-GB
48. GameAnalytics: Mobile and PC Game Benchmarks in 2026, GameDev Reports, 4 Jun 2026: https://gamedevreports.substack.com/p/gameanalytics-mobile-and-pc-game
49. Mobile retention benchmarks 2026 (PDF summary of GameAnalytics data), investgame.net, 20 Jan 2026: https://investgame.net/wp-content/uploads/2026/01/2026-01-20-Mobile_retention_benchmarks_2026.pdf
50. GameAnalytics: Mobile gaming benchmarks in 2025, GameDev Reports, 17 Feb 2025: https://gamedevreports.substack.com/p/gameanalytics-mobile-gaming-benchmarks
51. Adjust: Mobile Games Insights Report (2025), GameDev Reports, 15 Apr 2025: https://gamedevreports.substack.com/p/adjust-mobile-games-insights-report
52. Improving the streak, Duolingo blog, 19 Nov 2020 (modified 5 Nov 2024): https://blog.duolingo.com/improving-the-streak
53. MobilityWare customer story (Daily Challenge test), Yahoo/Flurry, undated: https://developer.yahoo.com/customers/mobilityWare.html
54. "The next level for us": The New York Times eyes better retention for games, Digiday, 22 Mar 2023: https://digiday.com/media/the-next-level-for-us-the-new-york-times-eyes-longer-play-sessions-for-games-in-subscription-drive
55. This just in from The New York Times: its first 2-player game and an evolving business model, AP via WTOP, Jan 2026: https://wtop.com/consumer-news/2026/01/this-just-in-from-the-new-york-times-its-first-2-player-game-and-an-evolving-business-model/
56. The New York Times wants the Wordle TV show to "re-energize" lapsed players, A Media Operator, 3 Aug 2026: https://www.amediaoperator.com/analysis/wordle-tv-show-new-york-times-games-jonathan-knight/
57. Royal Match deep dive, Naavik, 25 May 2022 (modified 29 Oct 2025): https://naavik.co/deep-dives/royal-match/
58. How to encourage more snacking and less feasting, GameAnalytics blog, updated 17 Mar 2025 (summarising "Serious Snacking", CHI 2021): https://www.gameanalytics.com/blog/how-to-encourage-more-snacking-and-less-feasting
59. Score! Hero guide, Level Winner, 8 May 2021: https://www.levelwinner.com/?p=44775
60. Score! Hero review, Trusted Reviews (undated): https://www.trustedreviews.com/score-hero-review
61. Score! Hero review, Pocket Gamer, 11 Aug 2015: https://www.pocketgamer.com/score-hero/review/
62. Cup of the Day analysis, part 1, kjossul (hobbyist analysis of Trackmania data, 2020 to 2024): https://kjossul.github.io/trackmania/cotd-analysis-part1
63. Mobile gamers referred through social recommendation have up to 67% higher retention, PocketGamer.biz, 5 Oct 2018: https://www.pocketgamer.biz/news/69197/mobile-gamers-referred-through-social-recommendation-have-up-to-67-higher-retention/
64. What 195 industry leaders think about player retention and engagement challenges, PocketGamer.biz, 26 Nov 2026: https://www.pocketgamer.biz/what-195-industry-leaders-think-about-player-retention-and-engagement-challenges/
65. Push notification benchmarks, Pushwoosh, 14 Aug 2025: https://www.pushwoosh.com/blog/push-notification-benchmarks/
66. Retro Bowl and Retro Goal: hit or miss?, AppMagic, 19 Nov 2021: https://appmagic.rocks/blog/retro-bowl-retro-goal
67. Retro Goal+, App Store (Apple Arcade): https://apps.apple.com/app/id6446029573
68. You should play Does Not Commute, Macworld, 22 May 2015: https://www.macworld.com/article/225547/you-should-play-does-not-commute-turns-a-time-shifted-traffic-jam-into-fun.html
69. How to judge game design with achievement analytics, Game Developer, 13 Oct 2020: https://www.gamedeveloper.com/design/how-to-judge-game-design-with-achievement-analytics
70. How to solve player drop-off in modern mobile game design, 80.lv, 15 Apr 2026: https://80.lv/articles/how-to-solve-player-drop-off-in-modern-mobile-game-design
71. Designing with data: what daily quests actually do to your game metrics, Indie Hackers, 25 Jun 2025: https://www.indiehackers.com/post/designing-with-data-what-daily-quests-actually-do-to-your-game-metrics-926d83be10
72. Daily missions in puzzles: why should we see them more often?, Deconstructor of Fun, 23 Sep 2024: https://www.deconstructoroffun.com/blog/2024/9/23/daily-missions-in-puzzles-why-should-we-see-them-more-often
73. World of Carrom retention case study, Mobidictum, 13 Jul 2026: https://mobidictum.com/world-of-carrom-retention-case-study/
74. How punishment systems hurt gameplay, Game Developer, 11 Apr 2019: https://www.gamedeveloper.com/design/how-punishment-systems-hurt-gameplay
75. SYBO Games boosts engagement by 45% with Leagues, Google Play case study (title only; page redirected and could not be read): https://play.google.com/console/about/subway-surfers-leagues-casestudy
76. Achievement and friends: key factors of player retention vary across player levels in online multiplayer games, arXiv 1702.08005, 2017: https://arxiv.org/abs/1702.08005v1
77. Does Not Commute review, Pocket Gamer, 24 Apr 2015: https://www.pocketgamer.com/does-not-commute/does-not-commute-review/
