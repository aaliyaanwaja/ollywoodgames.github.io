# One-Man Team: the replay pull after week one

Written 21 December 2026 by the retention lead, answering the owner's concern: "I loved playing it for the first week
and then I kind of forgot about it... I am just concerned about that replay pull that may be lacking." It also answers
his challenge to the no-energy rule and the "match ticket" middle option. It is a companion to
`docs/monetisation/2026-12-21-economy-design.md` and changes that document's phase 1 scope (section 4). No game file
was edited.

Read again for this: `one-man-team/js/game.js` (home, daily, share and link routing, save), `docs/retention/2026-11-26-
retention-review.md` and `-plan.md`, `docs/STORY.md`, the economy design.

## The short answer

- **The owner is right, and his experience is a fair early warning, not only developer fatigue.** After the campaign
  stops being new, the build gives a player one solitary move a day and nothing else: nothing anyone else did, nothing
  unfinished that grows, no reason to open today rather than tomorrow.
- **The fix is other people, then a weekly event with an end, then a reason to keep a collection going.** In that order,
  because the first costs least and also brings installs.
- **Energy or match tickets would ration the binge, not create pull.** They stretch the same content over more days at
  the cost of day-1, the review page and the game's best selling point. We do not recommend them, not even as a launch
  test.
- **v1.1 pick:** challenge-a-mate links (about 2.5 days, no server), plus "yesterday's daily: you beat N per cent" if the
  statistics endpoint is built in time (about 1.5 days on top of it). To make room, cut the interstitial, the tea urn
  tip and Old programmes from phase 1.

## 1. Diagnosis

### What is the owner's own, and what real players will hit

| Owner-specific (discount it) | Real players will hit it too |
|---|---|
| He played every test pack several times while rating them (sets A to E, then the 60-level campaign), so he has played many more moves than any player will in week one | Mastery comes fast. The review found a level is fun "roughly once or twice; after that it is a speed run or it is done" (takes falling 13, 6, 3, 2, 1, 2 over six plays) |
| He knows the engine and the templates, so generated moves look familiar to him sooner | The campaign runs out. 60 fixtures of 5 to 15 seconds is "a few evenings" for an engaged player (review, section 4.4). The most engaged players run out first, and they are the ones who would give day-30 |
| Rating work is homework, so the fun wears off faster | The stars are soft for a good player: 12 of his 20 first plays in set A would grade three stars at once. After three stars a fixture asks nothing more |
| | The Daily Move is one move, a few minutes, played alone. Its score is the gaffer's time; nobody else's time exists anywhere in the game |

So the size of his drop is partly fatigue; the shape of it (fine for a week, then nothing pulling) is structural.

### What the game gives on day 8, 15 and 30

| Day | New | Social | Unfinished | Verdict |
|---|---|---|---|---|
| 8 | A daily move; campaign fixtures if not finished | A text share; nothing comes back | Missing stars, the seven-day card | Enough for a player still mid-campaign |
| 15 | A daily move | Same | For an engaged player the campaign is done; "Chase the stars" | One reason to open, and it is optional |
| 30 | A daily move | Same | "Full weeks: N" | Nothing that would be missed if the app were deleted |

### Why the hooks that exist are too weak

| Hook in the build | Why it fades |
|---|---|
| Daily Move (`dailyTicket`, `startDaily`) | Solitary: the only rival is the bot. No result about today exists tomorrow, so nothing pulls the player back to see how they did. One move takes a few minutes and is done. |
| Seven-day card | Deliberately soft (no reset, catch-up allowed). Right for fairness, but it means missing a week costs nothing and gains nothing. |
| Share link (`shareDaily`, `?daily=N`) | Goes out and never comes back. The friend plays but the sender never hears the result, and the friend is never told what time to beat in the game itself (only in the text). |
| Stars | Speed only. Often all three on the first clear. After 180 there is nothing. |
| Seasons and story | Static: eight chapters you read once. The town's story (the Rec, the council vote, Wantsof) has no life outside the fixture briefs. |
| Help when stuck | Keeps players going through walls; does nothing for players who are not stuck. |
| Progression outside fixtures | None. Nothing accumulates: no club, ground, collection or rank. |

The missing piece in one line: **nothing in the game changes because of other people, and nothing grows because the
player keeps coming back.**

## 2. Fixes, ranked

Ranked by expected effect on day-7 and day-30 against build cost. Effort as in the retention plan: S up to three
evenings, M one to two weeks of evenings, L more. Effects are our judgement, not measured.

| Rank | Fix | D7 | D30 | Cost | Server / accounts |
|---|---|---|---|---|---|
| 1 | Challenge a mate: exact-move challenge links with a time to beat and a reply | High | Medium | S-M (about 2.5 days) | None |
| 2 | Yesterday's daily: "you beat 64 per cent", revealed the next day | Medium-high | Medium | M (about 1.5 days on top of the statistics endpoint) | The small endpoint already planned; no accounts |
| 3 | The Weekly Cup with an end: five rounds Monday to Sunday, a final table position, a cup record | Medium | High | M | Same endpoint for the table; none without it |
| 4 | Rebuild the Rec: a ground that improves with stars, dailies and cups, shown on the home screen | Low-medium | High | M-L (mostly art) | None |
| 5 | Style medals and a fixture challenge per level (replay goals beyond speed) | Medium | Medium | S-M | None |
| 6 | Respectful reminders (local notifications) | Medium | Medium | S-M, needs a shell build | None |
| 7 | Friendlies: endless adaptive generated moves | Low | Medium | M | None |

Not ranked, and why: ghost runs of other players and a ranked live ladder need verified recordings, a real backend and
accounts (retention plan, proposal 12; the floating-point question between Android, iOS and a server is unproven);
player-made moves need an editor and moderation. Both are bets for after a go decision.

### 1. Challenge a mate

**What it is.** From any won fixture or daily, "Challenge a mate" makes a link that opens that exact move in the web
build or the app, with the sender's time to beat. The friend plays it with unlimited takes, and their result card has
"Send it back", which makes the reply link. Every challenge received is kept on the phone in a short list on the home
screen.

**On screen.**
- Result card: a second button next to Share, "Challenge". First use asks for a name to sign it (12 characters, kept
  on the phone only, can be blank).
- The friend's brief: a stamped ticket on the strip, "CHALLENGE · Thabo · 6.2s", and the usual printed line-up.
- The friend's result: a stamp, "Beat Thabo by 0.4s" or "Thabo's still buying". "Send it back" and "Get the game" (web
  only).
- Home: one line under the daily, "Open challenges: 2", leading to a list: who, which move, their time, yours.
- Copy in the edgy marketing voice outside play: "Thabo reckons 6.2 seconds. Thabo is wrong."

**What it needs.** A link carrying `{ kind: daily or fixture, number, time, takes, name, engine }`, base64url-encoded,
on the existing routing (`?daily=N` and `?fixture=N` already open moves straight from a link). For a fixture link, the
fixture opens even if the receiver has not reached it, as a one-off challenge that does not count towards the campaign.
No server, no account, no identifier: the time is the sender's word, which is fine between mates. A `utm` campaign tag
on the Play link from the web result counts installs from challenges (Play Console's acquisition reports), still
without identifiers.

**Why first.** It turns the share that goes nowhere into a loop that comes back, it uses the game's best asset (a fair,
identical move for both people), and it is also the cheapest acquisition channel the launch plan has. Later, the
link can carry the sender's inputs so the friend can watch the move they are trying to beat, once replays are proven
identical across platforms.

### 2. Yesterday's daily, revealed today

**What it is.** The session summary already planned for measurement adds the best daily time of the session (no
identifier). Each night the endpoint builds a histogram of yesterday's times and writes a small static file. The next
day the daily ticket shows yesterday's result first: "Daily 47: you beat 64 per cent of players. 2,318 played." Then
today's move.

**Why it works.** It creates the missing reason to open today: something about you exists that you have not seen yet.
It makes the daily social without accounts. Times are unverified, so the endpoint drops times faster than the bot's
time x 0.8 and caps one per install per day; at a percentile, a few cheats barely move anyone. If too few players took
part (under about 50), the ticket says "A quiet Sunday. You were faster than the gaffer" and shows no percentile.

**What it needs.** The statistics endpoint, which is a launch blocker anyway (`statsUrl` in `one-man-team/js/config.js`
is empty), plus a nightly job and a static file fetched like the monthly daily files.

### 3. The Weekly Cup with an end

As in the retention plan (proposal 8), with two changes: a **final position** ("Round of 64. 1,240th of 3,900" from the
same histogram route) and a **cup record page** that keeps every week's result, so the cup is an event that finishes and
leaves something behind. Five rounds Monday to Sunday, closing band in the last two, unlimited takes, the result is the
sum of best times. It gives day-30 a weekly appointment. Curation load doubles, so it waits until the daily's weekly
curation habit is running.

### 4. Rebuild the Rec

**What it is.** The club's ground as a long-term meta that grows only from playing: stars, dailies won, cups entered.
It uses the story (the council, the tea hut, the record gate) and the programme look.

| Milestone | The Rec gets | Shown |
|---|---|---|
| Season 1 won | The tea hut reopens | Home screen illustration; home ambience adds the urn |
| 10 dailies won | Nets darned, new corner flags | Pitch dressing in play |
| 60 stars | A covered standing area | Home screen and the crowd bed slightly louder |
| 4 full weeks | Floodlights | Floodlit pitch cloth unlocked |
| 120 stars | A small stand | Home screen |
| First Weekly Cup final | The cup in the clubhouse window | Home screen |
| 180 stars | The gate sign: "Record gate 1,104" | Cover |

Nothing is bought with currency, nothing expires. It is the unfinished thing that keeps growing on day 30, and it pairs
with the cosmetic line in the economy design (the Groundsman's kit sells other cloths, never these). Cost is mostly
illustration that must meet `docs/ART_DIRECTION.md`, which is why it ranks below the cheaper social fixes.

### 5. Style medals and fixture challenges

The retention plan's three medals (clean move, first-time finish, from outside the box), plus one written challenge per
fixture from the bot routes ("Score with the 4", "No touch for the 9"), checked achievable by the generator. They turn a
three-starred fixture back into something to replay. S-M.

### 6. Reminders

As designed in the economy doc and the retention plan: local only, asked for after two daily wins, one a day, quiet
hours, stops after three ignored. With fix 2 the copy has something to say: "Daily 47 results are in. You might want to
sit down." Needs a notification module and a new shell build, so v1.2.

### 7. Friendlies

Endless, free, adaptive generated moves (retention plan, proposal 9). They remove the content ceiling but are more of
the same, so they hold players who already like the game rather than pull back those who drift.

### Story drip, folded in

A one-line "Repeatersbury Gazette" headline on the daily ticket each day (the council, the urn, Wantsof), written in
batches like the dailies. Cheap (S) and it gives the town a pulse, but on its own it will not move day-7. Ship it with
fix 2 or 4, not as a fix in itself.

## 3. Energy and match tickets

The owner's point is fair: Score! Hero's energy works for that game. Our view, specific to this one:

- **What energy does here is pace the binge.** It would stop a player finishing 60 fixtures in three evenings and
  stretch them over two weeks. That is real, and it is the only part of the argument that touches retention.
- **What it does not do is create pull.** A player who drifts on day 10 does so because nothing new is waiting; a full
  energy bar is not a reason to come back. A ticket bar adds a reason not to play now, not a reason to play later.
- **It hits the metric we need most.** Energy bites the most engaged players in their first sessions, which is where
  day-1 is made. Score! Hero carries it with hundreds of levels, a brand and paid acquisition; this game has 60
  fixtures and needs good reviews to grow from sharing.
- **The per-fixture match ticket is still energy.** Free retries keep the core loop fair, but a ticket to start a
  fixture is a meter on the campaign, and reviews will call it energy. It also clashes with free Move on (does skipping
  cost a ticket?) and with challenge links (does a mate's challenge cost one?).
- **It is mainly monetisation, and weak monetisation here.** Refills sell where content is deep and payments are easy;
  the launch markets are the opposite (about 90 per cent without a card or store credit, launch plan).
- **Pacing can come from the calendar instead.** The daily, the weekly cup and yesterday's result spread play over days
  by giving each day something, not by taking something away. Players who binge the campaign then land on that.

**Recommendation:** no energy and no match tickets. If the owner still wants evidence, test it only after a clean day-7
baseline exists, on one bucket in v1.2+, with generous refills, and the economy doc's guardrails (day-1 down 3 points or
day-7 down 1.5 points: off). Never at launch.

## 4. What goes into v1.1

The phase 1 window is about two weeks, with about 10.5 days already planned for monetisation. If retention matters more
than the first month's advert revenue, and we think it does, swap scope as follows.

| Phase 1 item | Days (our estimate) | Decision |
|---|---|---|
| Advert SDK, consent, rewarded unit | 2.5 | Keep |
| Play Billing, Season Ticket, restore | 2 | Keep |
| Ask the gaffer (hint data and UI) | 2 | Keep |
| Remote switch file | 0.5 | Keep |
| Measurement endpoint on, new fields | 1 | Keep (blocker) |
| Store paperwork, privacy page | 1 | Keep |
| Interstitial behind the switch | 0.5-1 | **Cut to v1.2.** It ships switched off anyway |
| Tea urn tip | 0.5 | **Cut to v1.2** |
| Old programmes (R2) | 0.5-1 | **Cut to v1.2.** The archive matters most once the daily has a following |
| **Challenge a mate (fix 1)** | 2.5 | **Add** |
| **Yesterday's daily percentile (fix 2)** | 1.5 | **Add if** the endpoint is up by day 7 of the build; otherwise the first item of v1.2 |

That frees about 2 to 2.5 days for challenge links, and fix 2 rides on the endpoint that must exist anyway. If the
window slips, cut fix 2 before fix 1: fix 1 needs no server and also brings installs.

**v1.2 (4 to 6 weeks after launch):** fix 2 if not shipped, reminders, style medals and fixture challenges, the
interstitial test, Old programmes, the first two Rec milestones, Friendlies. **v1.3:** the Weekly Cup with its table,
the rest of the Rec, the Second Career.

## 5. Measuring the pull

### In the closed test (days 9 to 14)

The cohort is too small and too friendly for retention rates, and day 30 is out of reach. Read behaviour, and ask.

| Read | How |
|---|---|
| Active days per tester and the trend in sessions a day | Play Console statistics for the test track; tester play logs (`save.log`, copied from the tester screen) |
| What they did after day 7: campaign, daily or nothing | Play log entries by date (`D` entries are dailies) |
| Where in the campaign each tester is | Play log, furthest fixture |
| Why they did or did not open it yesterday | Three questions to every tester: "Did you open it yesterday, and why or why not?", "What would make you open it tomorrow?", "Would you send a mate a move to beat, and who?" |

If most testers say "nothing new" or "forgot", that confirms this diagnosis. If they say "too hard" or "stuck", the
problem is the funnel, not the pull, and the economy doc's funnel guardrail comes first.

### After launch

| Metric | What it tells us | Watch for |
|---|---|---|
| Day-1, day-7, day-14, day-30 by cohort and bucket | The headline | Day-7 against the launch plan's 8 per cent go line; the drop from day-7 to day-30 is the pull |
| Daily players to monthly players (stickiness) | How often people come back | Under 15 per cent suggests the daily is not a habit |
| Days from install to fixture 60, and activity in the week after it | Whether binge-finishers stay | Most players who reach fixture 60 inactive within a week means the post-campaign offer is too thin |
| Share of day 8+ sessions that are daily only | Whether the daily carries the game | High and falling means the daily alone is not enough |
| Players back after a gap of 3 or more days | Whether anything pulls lapsed players | Rising after fix 2 or reminders is the sign they work |
| Challenge links made per daily player; links opened (web ping on `?c=`); replies sent; installs tagged from challenges | Whether the social loop runs | Replies per link above about 0.3 means it is a loop, not a broadcast (our guess at a useful line, not a benchmark) |
| Percentile views (yesterday's ticket opened) | Whether the reveal pulls | Opens of yesterday's result as a share of daily players |
| Reminder opt-in, and plays on reminded days | Whether nudges help | Opt-outs rising after a copy change |

All of it needs the statistics endpoint switched on before launch. None of it needs an identifier.

## Sources

Repository files: `one-man-team/js/game.js`, `one-man-team/js/config.js`, `docs/retention/2026-11-26-retention-review.md`
(mastery speed, campaign length, star grades, drop points), `docs/retention/2026-11-26-retention-plan.md` (Weekly Cup,
Friendlies, medals, reminders, friend challenges), `docs/STORY.md` (the Rec, the council, the record gate),
`docs/marketing/launch-plan.md` (day-7 go line, payment access in the launch markets), `docs/ART_DIRECTION.md`,
`docs/monetisation/2026-12-21-economy-design.md`. Effects and day estimates are the team's judgement, not measured.
