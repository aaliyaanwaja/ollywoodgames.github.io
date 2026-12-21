# One-Man Team: adverts and purchases, technical build and compliance

Written 21 December 2026 for version 1.1.0 (the first production release). Companion to
`2026-12-21-economy-design.md`, which decides *what* is sold and rewarded. This file covers *how* it is built, tested
and declared. Nothing in the code has been changed and nothing has been committed.

Owner constraint (21 Dec): adverts and purchases must be live at production launch, straight after the closed test
(about 4 January 2027) and Google's production-access review. So phase 1 below is sized to be built and tested in
one to two weeks.

How to read the evidence: **[V]** means checked today against the source named in brackets (numbered list at the
end). **[A]** means an assumption or a reading from experience that was not checked today; treat those as things to
confirm. Nothing here is legal or tax advice.

---

## 0. Answers first

| Question | Answer |
| --- | --- |
| Adverts | Google AdMob through `react-native-google-mobile-ads` 17.6.1. AdMob only, no mediation. Rewarded at launch; the single interstitial is built but switched off. |
| Consent | Google UMP, already inside that library (`AdsConsent`). One European regulations message (EEA, UK, Switzerland) and one US states message, both set up in AdMob, Privacy and messaging. |
| Purchases | `expo-iap` 6.8.0 (Play Billing 9.1.0), no server. Phase 1 has one non-consumable (Season Ticket) and one consumable (tea-urn tip). RevenueCat comes in only if a subscription is ever sold. |
| Money cost | All three libraries are free. AdMob has no fee you pay; Google keeps its share before you see revenue. Play's service fee on purchases is in section 1.4. RevenueCat, if it is ever added, is free under $2.5k monthly tracked revenue and then 1% [V 10]. |
| Phase 1 effort | About 10 to 11 working days of build and test (section 5). It fits in two weeks, with little slack. |
| Closed-test risk | Low. Pushing the monetised build to the closed track does not reset the 14 days, as far as anyone can check, and the production application is not tied to a build. Details and the safe order are in section 4. |
| Blockers only the owner can clear | (1) Create the Play **payments profile** (no product can be created without it). (2) Create the AdMob app and its ad units, and copy the publisher line for `app-ads.txt`. (3) Write the two consent messages in AdMob. (4) Decide whose name the payments profile is in (personal or the company); the country cannot be changed later. (5) Choose the real public email address, which is still `ollywoodgames@gmail.com`. |

---

## 1. Stack

### 1.1 Advert SDK: AdMob through react-native-google-mobile-ads

| Fact | Status |
| --- | --- |
| Current version 17.6.1, published 17 Dec 2026. Peer dependencies: `expo >= 47`, `react-native >= 0.86` (the app has 0.88.1). | [V npm registry, today] |
| It bundles Google Mobile Ads SDK 25.5.0 and UMP 4.0.0 on Android (13.13.0 and UMP 3.1.0 on iOS). Its Android defaults are `minSdk` 24 and `targetSdk` 36, the same as this app. | [V package.json in the tarball] |
| It ships an Expo config plugin. Options: `androidAppId`, `iosAppId`, `delayAppMeasurementInit`, `optimizeInitialization`, `skAdNetworkItems`, `userTrackingUsageDescription`. | [V plugin/build/index.js] |
| Its Android manifest adds `INTERNET`, `WAKE_LOCK` and `ACCESS_NETWORK_STATE`. The Google SDK adds `com.google.android.gms.permission.AD_ID` by manifest merge. | [V library manifest; V Google, Advertising ID help 2] |
| Built-in test unit IDs (Android): rewarded `ca-app-pub-3940256099942544/5224354917`, interstitial `ca-app-pub-3940256099942544/1033173712`. | [V src/TestIds.ts] |
| Consent API: `AdsConsent.requestInfoUpdate` with `debugGeography` (EEA, REGULATED_US_STATE and others), `tagForUnderAgeOfConsent` and `testDeviceIdentifiers`. Request settings include `maxAdContentRating`, `tagForChildDirectedTreatment` and `tagForUnderAgeOfConsent`. | [V src/AdsConsent.ts and RequestConfiguration.ts] |
| The owner already ships it in Padel Battle and Minesweeper Math, including `app-ads.txt`. | From the brief |

**No mediation at this scale.** Each extra network is another SDK, more Data safety entries, more `app-ads.txt`
lines and more consent vendors. AdMob's own auction already includes Google demand. Revisit after a few thousand
daily players. [A]

**No banners.** The economy design forbids them, and a banner over a full-screen WebView game costs layout work for
little money.

### 1.2 Consent: Google UMP

- AdMob publishers who serve personalised ads in the EEA and UK must use a Google-certified CMP on the IAB TCF. This
  has applied since 16 Jan 2024, and in Switzerland since 31 Jul 2024. Without one, traffic can get at most
  non-personalised or limited ads. [V 4]
- UMP is certified for TCF v2.3. Users who do not consent get limited ads. [V 5]
- US states: AdMob's Privacy and messaging tab has a US states section. The SDK respects GPP signals that UMP
  writes, and restricted data processing (RDP) can be turned on per request. Google presents this as an option, not
  a stated requirement. [V 6, 7] Our recommendation: publish the US states message anyway. It costs nothing and covers
  the opt-out rights in California and other states. [A]
- Show the **privacy options** entry point ("Privacy choices" in the club office) whenever UMP reports it as required.
  [A: UMP's standard pattern]

### 1.3 Purchases: expo-iap, not RevenueCat, for phase 1

| | expo-iap 6.8.0 | react-native-iap 17.7.0 | RevenueCat react-native-purchases 12.4.0 |
| --- | --- | --- | --- |
| Packaging | Expo module with a config plugin | Nitro module; needs `react-native-nitro-modules` >= 0.36.5 | Plain RN module; needs `react-native >= 0.88.0` |
| Play Billing version | 9.1.0 (README) [V] | Same OpenIAP core [A] | Through purchases-hybrid-common 21.12.0; the Billing version was not checked [A] |
| Built against | Expo `^58.1.0`, RN 0.88.1 in its dev dependencies [V] | n/a | n/a |
| Server | None needed | None needed | RevenueCat's servers validate receipts |
| Cost | Free | Free | Free under $2.5k MTR, then 1% [V 10] |
| Data safety | Nothing extra leaves the phone for us [A] | Same | A third-party processor receives purchase data and an app user ID: more disclosure |
| Fit | One-off products and a tip: good | Same, but not the Expo-native choice | Best for subscriptions; overkill for two one-off products |

Choose **expo-iap**. The economy design rules out subscriptions and passes ("no season pass", "no subscriptions"), and
non-consumables restore from Play itself on every device. Bring in RevenueCat only if a recurring product is ever
added: subscription state really wants server-side validation.

Billing Library deadlines, from Google's deprecation FAQ [V 1]:

| Version | New apps and updates must use it by | Extension until |
| --- | --- | --- |
| 7 | 31 Aug 2026 (already in force) | 1 Nov 2026 (passed) |
| 8 | 31 Aug 2027 | 1 Nov 2027 |
| 9 | 31 Aug 2028 | 1 Nov 2028 |

expo-iap's Billing 9.1.0 is clear of every deadline until August 2028. Any update from today on must carry Billing 7
or later.

### 1.4 Google's fee and tax for a South African developer

- **Service fee.** Google is moving to a new fee structure region by region. South Africa's date is **31 Dec 2026**,
  the rest of the world follows by 30 Sep 2027 [V 8]. Under the new structure, non-recurring in-app purchases on new
  installs pay 10% on the first $1M of annual earnings (20% standard, 15% in the programmes). Play Billing purchases
  also carry a billing fee, currently 5% in launched markets and a "market-specific rate" elsewhere [V 8, 9]. Until a
  market switches over, the old rule applies: 15% on the first $1M a year, 30% above, 15% on subscriptions [V 9].
  **[A]** The rate is decided by the buyer's country, not the developer's. Whether the "first $1M" tier needs the
  old 15% programme enrolment or an account group is not stated on the pages read: check under Play Console, Account
  details, before launch.
- **VAT.** For purchases through Play Billing, "Google is responsible for determining, charging and remitting South
  Africa VAT". South African prices must be shown tax-inclusive. Local VAT applies to the service fee Google charges
  you [V 11]. In other countries Google handles VAT or GST as the merchant of record where its tax page says so [V 11].
- **Payout.** South Africa is supported for developer and merchant registration, with payouts in **ZAR** [V 12]. The
  bank account must be in the same country as the payments profile, and the business country cannot be changed later
  [V 13].
- **AdMob payouts** are separate, through the AdMob payments profile the owner already has for the other titles.
  Make sure its US tax information is filed, so withholding on US advert earnings is at the treaty rate [A].
- **Income tax** on both income streams is the owner's, through SARS. Get advice on whether this income belongs to the
  owner personally or to the newly registered company before the Play payments profile is created, because that
  choice is hard to undo [A].

### 1.5 Apple, later (brief; none of this was checked today) [A]

- The same two libraries work on iOS: StoreKit 2 through expo-iap, and AdMob 13.x through the same plugin
  (`iosAppId`, `skAdNetworkItems`).
- Without App Tracking Transparency, adverts on iOS are non-personalised. Asking for ATT means an
  `NSUserTrackingUsageDescription` string and a pre-prompt; UMP can show the IDFA explainer. Recommendation: do not
  ask for ATT in v1 on iOS.
- App Store Connect: App Privacy labels (identifiers, usage data, diagnostics, coarse location, "used for tracking"
  only with ATT), the age-rating questionnaire (advertising and in-app purchases), and the Small Business Program
  (15%).
- Add to `ios.privacyManifests` whatever Google's SDK privacy manifest declares. The SDK ships its own manifest, but
  the app's must not contradict it.

---

## 2. Architecture

### 2.1 Principles

1. **Native is the authority** for adverts, entitlements and caps. The page asks and native decides. The web build
   (no `ReactNativeWebView`) never offers any of it, which matches today's pattern (README, "Adding adverts or a
   purchase later").
2. **Nothing in the page can grant a purchase.** The page only ever displays what native says is owned.
3. **Every request gets exactly one answer**, even after a renderer crash: native keeps an outbox until the page
   acknowledges.
4. **Failure always falls back to the free path.** No advert, no network or no consent never blocks play. The free
   help stays free (economy rule).

### 2.2 Bridge protocol (v1)

Both directions use the existing transport: page to native through `ReactNativeWebView.postMessage(JSON)`, which
`handlePageMessage` reads; native to page through `ctx.reply`, which delivers a `window` `omt:native` event. Unknown
types are already ignored, so older and newer builds tolerate each other.

**Boot (native to page, in `window.__OMT_NATIVE__`, set by `bootstrapScript`)**

```js
__OMT_NATIVE__ = {
  save, version, platform,                  // as today
  bridge: 1,                                // protocol version
  owned: ['season_ticket'],                 // cached entitlements: the page knows before its first frame
  ads: { on: true, interstitialOn: false }, // after remote switch + no-ads entitlement
  privacyOptions: false                     // show "Privacy choices" in the club office
}
```

**Page to native**

| Message | Meaning |
| --- | --- |
| `{ t:'ad', op:'show', kind:'rewarded', place:'gaffer', id }` | Show a rewarded advert for a placement (`gaffer` = R1, `programmes` = R2) |
| `{ t:'ad', op:'show', kind:'interstitial', place:'walk-home', id }` | Ask for the one interstitial. Native may refuse silently (caps, switch off, Season Ticket owned) |
| `{ t:'ad', op:'status' }` | Ask whether a rewarded advert is ready (to grey out or hide the offer) |
| `{ t:'iap', op:'products' }` | Localised prices and titles |
| `{ t:'iap', op:'buy', sku, id }` | Start a purchase |
| `{ t:'iap', op:'restore', id }` | The "Restore purchases" button |
| `{ t:'privacy', op:'options' }` | Open the UMP privacy options form |
| `{ t:'ack', id }` | Page has applied the answer to `id`; native drops it from the outbox |
| `{ t:'ready' }` | Page has booted (also after a rebuild); native flushes the outbox |

**Native to page (`omt:native` event detail)**

| Message | Meaning |
| --- | --- |
| `{ t:'ad', id, ok:true }` | Rewarded: sent only after the SDK's earned-reward callback. Interstitial: closed. |
| `{ t:'ad', id, ok:false, why }` | `why` is one of `not-ready`, `offline`, `no-fill`, `closed-early`, `cap`, `busy`, `off`, `error` |
| `{ t:'ads', ready:{ rewarded:true } }` | Pushed when availability changes |
| `{ t:'iap', op:'products', items:[{ sku, price, title }] }` | Price strings come from Play (local currency, tax included) |
| `{ t:'iap', id, sku, result }` | `result` is one of `owned`, `consumed`, `cancelled`, `pending`, `already-owned`, `error`, `unavailable` |
| `{ t:'owned', skus:[...] }` | Full entitlement snapshot after every reconcile; the page replaces, never merges |
| `{ t:'privacy', options:true }` | The privacy entry point is now required |

Validation goes in `page-script.js`, next to `parseMessage`: an allowlist of `op`, `kind`, `place` and `sku`; `id` a
short string; anything else dropped. Add Python cases for every row to `tests/bridge_test.py`.

### 2.3 Flow and storage

```
App start
  loadSave() + loadEntitlements()  (AsyncStorage, in parallel)     -> bootstrapScript(owned, ads flags)
  WebView loads; page sends {t:'ready'}
  then, after the first frame (never over the splash):
    AdsConsent.requestInfoUpdate -> show form if required -> canRequestAds?
      yes -> mobileAds().setRequestConfiguration({ maxAdContentRating:G })
             -> initialize -> preload one rewarded
    expo-iap initConnection -> getAvailablePurchases -> reconcile -> {t:'owned'}
```

| Data | Where | Authority |
| --- | --- | --- |
| Entitlements (`season_ticket`, later `kit_groundsman`, `pack_second_career`) | AsyncStorage key `omt.ent.v1` = `{ owned:[...], at }`, mirrored in the boot object | Google Play (`getAvailablePurchases`). The cache only bridges offline starts. |
| Tea-urn count | In the game save (cosmetic only) | The page. Lost on reinstall unless restored from device backup; acceptable because it is only a thank-you. |
| Rewarded unlocks (old programmes opened, hints used today) | The game save (AsyncStorage `omt.save.v1` plus localStorage, as today) | The page, with native caps as a backstop |
| Daily advert counters | AsyncStorage `omt.ads.v1` = `{ day, rewarded:n, lastInterstitial }` | Native |

**Reconcile rule.** If `getAvailablePurchases` *succeeds*, the cache becomes exactly what Play returned. That restores
after a reinstall or on a new phone, and it revokes after a refund. If the call *fails* (offline, Play unavailable),
keep the cache. A refunded Season Ticket therefore disappears at the next online start [A: Play stops returning
refunded or voided purchases].

**Purchase handling** [A: standard Play Billing rules; confirm in expo-iap's docs]:

- Non-consumables must be **acknowledged** (`finishTransaction`, `isConsumable:false`) or Play refunds them
  automatically after 3 days. On test accounts that happens after 3 minutes [V 14].
- The tip is consumed (`isConsumable:true`) straight away.
- `pending` purchases (cash payment methods) grant nothing until the purchase listener reports them as purchased,
  which may happen on a later start.

**Restore on reinstall** happens automatically at every start through the reconcile. "Restore purchases" in the club
office runs it on demand and answers `already-owned` or `nothing`.

**Abuse, without a server**

- Rewarded extras cost nothing real, and anyone who forges them only helps themselves at a puzzle. Native caps (10
  rewarded a day, from the economy design) protect the advert account from scripted replays, not the economy.
- Purchases: the trust root is the Play Billing client on the phone. Rooted-device patchers can fake it. Accept that at
  this scale. A server check (or RevenueCat) is the fix if revenue ever justifies it [A].
- Never put product grants in the save format, which a player can edit through backup tools. Entitlements live only
  in `omt.ent.v1`, written by native code after Play confirms.
- Do not click your own live adverts. Register the owner's phones as test devices.

**Offline and not-available**

- No network: the rewarded offer is still shown but greyed, with "Needs a connection". A tap answers
  `ok:false, why:'offline'`. The free path is unchanged.
- No fill or not loaded: answer `not-ready`. Native retries loading with backoff (30 s, 60 s, 120 s, then on the next
  fixture). The page shows "No advert available right now. Try again in a minute."
- Consent not given (EEA): limited ads still serve [V 5]. If even those do not fill, the same `no-fill` path applies.
- Closed early: the SDK did not fire earned-reward, so `ok:false, why:'closed-early'` and no reward.
- AdMob limits serving until its app review passes [V 15], so the first days after launch will often hit the
  `no-fill` path. It has to feel graceful.

**Interstitial gating (native, on top of the economy rules).** It shows only if all of these hold:

- the remote switch is on;
- the Season Ticket is not owned;
- it is at least 3 minutes since the last interstitial and since any rewarded advert;
- no more than 3 have been shown today;
- the player is past fixture 8 in their first session.

It shows only after a tap on Fixtures or Next fixture, never at a level start. Play forbids interstitials at the start
of a level or unexpectedly [V 16].

**Remote switch without a server.** Reuse the Daily Move fetch: put a tiny `ads.json` next to the monthly files at
`onemanteam.app/one-man-team/daily/`, for example `{ "interstitial": false, "rewarded": true }`. Native caches it and
falls back to the defaults built into the app. This lets the owner turn the interstitial on, or switch all adverts off
in an emergency, without a store release [A: design proposal].

**Full-screen advert and the WebView**

- Before `show()`, inject `setActiveScript(false)`: the game freezes and its Web Audio is suspended. After the advert
  closes, inject `setActiveScript(true)`. While the ad activity is in front, `AppState` may also report background;
  both paths lead to the same state, which is harmless.
- On low-memory phones Android may kill the WebView renderer while an advert plays. The shell already rebuilds the page
  with the newest save (`onRenderProcessGone`). The outbox then delivers the pending `ad ok` after the rebuilt page
  sends `ready`, so the reward is not lost.
- Keep only **one** rewarded advert preloaded and never preload an interstitial while it is switched off, to limit
  memory.
- SDK 58 turns **R8 minification on by default** in release builds [V 3]. Both libraries ship consumer rules [A], but
  the release `.aab` must be tested, not only a debug build.

**Test and live IDs**

| Build | AdMob unit IDs | Purchases |
| --- | --- | --- |
| Development client, preview APK | Google test IDs (`TestIds`) | License-tester account |
| Internal track `.aab` | **Live** IDs, owner's phones registered as test devices, `debugGeography` switchable from a hidden dev menu | License testers |
| Closed and production `.aab` (the same binary) | Live IDs | Real, except license testers |

Choose the IDs in `app.config.js` from `EAS_BUILD_PROFILE`, or from a GitHub Actions input in
`android-aab.yml`, so that no hand edit is ever needed. Ad unit IDs and the AdMob app ID are not secrets.

### 2.4 Touch points by file

| File | Change |
| --- | --- |
| `app/package.json` | Add `react-native-google-mobile-ads` and `expo-iap` with `npx expo install`, so the versions match SDK 58. |
| `app/app.json` | Add the `plugins` entries for `react-native-google-mobile-ads` (`androidAppId`, later `iosAppId`, `delayAppMeasurementInit:true`) and `expo-iap`. Leave `android.permissions` as it is: the merged permissions come from the libraries. |
| `app/app.config.js` | Select test or live unit IDs per profile and expose them through `extra`. |
| `app/src/ads.ts` (new) | Consent gathering, initialisation, request configuration (`maxAdContentRating: G`), rewarded preload and show, interstitial gate, daily counters, the remote switch. |
| `app/src/iap.ts` (new) | `initConnection`, product fetch, buy, the purchase listener, acknowledge or consume, restore. |
| `app/src/entitlements.ts` (new) | `omt.ent.v1` load, save and reconcile. |
| `app/src/outbox.ts` (new, small) | Pending replies keyed by `id`; flushed on `ready`, dropped on `ack`. |
| `app/src/bridge.ts` | Add the `ad`, `iap`, `privacy`, `ack` and `ready` handlers to the table (the comment there already points to this). |
| `app/src/page-script.js` and `.d.ts` | `bootstrapScript` carries `bridge`, `owned`, `ads` and `privacyOptions`; validators for the new messages. |
| `app/App.tsx` | Read entitlements alongside `loadSave()` before the WebView exists; start consent, ads and IAP after the page sends `ready`; route advert pause and resume through the existing `setActiveScript`. |
| `one-man-team/js/game.js` | The R1 and R2 offers; Season Ticket, tip and "Restore purchases" in the club office; the "Privacy choices" button; `omt:native` listeners; the `ready` and `ack` messages; hide everything when there is no `ReactNativeWebView`. |
| `one-man-team/js/config.js` | Placement caps and the default switches. |
| `app/scripts/check-native.js` | The current check asserts that the only permissions are INTERNET and VIBRATE and that there is no AD_ID. Change it to assert the new exact list (INTERNET, VIBRATE, `AD_ID`, `com.android.vending.BILLING`, `ACCESS_NETWORK_STATE`, `WAKE_LOCK`, plus whatever ad-services permissions the merge adds: list them from a real prebuild), the AdMob `APPLICATION_ID` meta-data, and live IDs only in the production profile. |
| `app/tests/shell.test.js`, `app/tests/bridge_test.py` | Config, protocol and outbox cases. |
| `app-ads.txt` (repo root, new) | The AdMob publisher line. GitHub Pages serves it at `https://onemanteam.app/app-ads.txt` (the repo has `CNAME` and `.nojekyll`). |
| `privacy.html`, `app/store/play-console-answers.md`, `app/README.md` | Section 3 below. |

---

## 3. Compliance checklist (do it in the same release as the code)

### 3.1 Play Console, App content

| Section | Today (1.0.0) | For 1.1.0 |
| --- | --- | --- |
| **Ads** | No | **"Yes, my app contains ads."** The listing then shows "Contains ads". |
| **Advertising ID** | No | **Yes.** Purposes: Advertising or marketing, Analytics, Fraud prevention, security and compliance. The manifest will carry `AD_ID` through the merge [V 2]. |
| **Data safety** | No data collected | **Yes, collects and shares.** See the table below. |
| **Content rating (IARC)** | All No | Redo the questionnaire. "Allows users to purchase digital goods": **Yes**. Randomised paid items (loot boxes): **No**; tell the economy team that any paid random item would change this. Everything else stays No. Expected result: PEGI 3 / Everyone, with "In-App Purchases" shown [A]. Google requires a redo whenever features change the answers [V 17]. |
| **Target audience** | 13-15, 16-17, 18+ | **Unchanged.** Do not add under-13 age groups: that would bring in the Families policy and its self-certified ads SDK list [V 18]. |
| **Store listing** | | Website stays `https://onemanteam.app/` (needed for `app-ads.txt`) [V 15b]. The "In-app purchases" label appears once products are active [A]. |
| **Monetisation setup, Products** | none | Create `season_ticket` (one-time, non-consumable) and `tip_urn` (one-time, consumable). Product IDs can never be changed or reused [V 19]. Use Play's suggested local prices; ZAR prices include VAT. |
| **Countries** | All | Keep all. UMP handles the regional messages. |

**Data safety answers with AdMob (and Play Billing, no server).** Google's own disclosure for the Mobile Ads SDK
[V 20] lists four data types, collected and shared automatically "for advertising, analytics, and fraud prevention
purposes", all encrypted in transit.

| Data type (Play form) | Collected | Shared | Optional? | Purposes |
| --- | --- | --- | --- | --- |
| Location, Approximate location (the SDK uses IP to estimate it) | Yes | Yes | Required | Advertising or marketing, Analytics, Fraud prevention |
| App activity, App interactions | Yes | Yes | Required | Same |
| App info and performance, Crash logs and Diagnostics | Yes | Yes | Required | Same |
| Device or other IDs (advertising ID, app set ID) | Yes | Yes | Required | Same |

- Encrypted in transit: **Yes**. Deletion request: there is no account, so **No** mechanism of our own. Explain that
  players can reset or delete the advertising ID in Android settings.
- Purchases: with expo-iap and no server, nothing about purchases reaches Ollywood Games. Google Play processes the
  payment itself [A: our reading]. If RevenueCat is ever added, declare Financial info, Purchase history (and the app
  user ID) as collected.
- If `statsUrl` is switched on in the same release, add the statistics answers from `app/README.md`.

### 3.2 AdMob account

- [ ] Add app One-Man Team (Android) and create the units: Rewarded "Ask the gaffer", Rewarded "Old programmes",
      Interstitial "Walk home" (the last one unused until switched on).
- [ ] **Blocking controls, maximum ad content rating: G** for this app. Play says ads "must be appropriate for the
      content rating of your app" [V 16]. With no Families tag the default is MA [V 21]. G is the strict match for
      PEGI 3; PG gives better fill at some policy risk. The owner should decide; the recommendation is G at launch.
      Also set it per request in code, because the SDK setting overrides the AdMob interface [V 21].
- [ ] Sensitive categories: block gambling, dating and alcohol, even though Google already restricts these for
      known teen accounts [V 22].
- [ ] Privacy and messaging: European regulations message (with a "Do not consent" button and the privacy policy URL)
      and the US states message. Publish both.
- [ ] Copy the `app-ads.txt` line into the repo root; after the production listing goes live, link the app to the store
      and submit it for app readiness review. Only **published, public** Play apps can be linked; review usually takes
      2 to 3 days, with limited serving until it passes [V 15].

### 3.3 Privacy policy (`privacy.html`)

The page currently says "no advertising", "does not read any advertising ID" and "no purchases". All three become
false for the app (the **web version stays ad-free**, so split the text by platform). Update it and publish it
**before** the build is submitted:

- [ ] Advertising: Google AdMob, the data types from the table above, the purposes, a link to Google's "How Google uses
      information from sites or apps that use our services", how to reset or delete the advertising ID, and how
      consent works (the message in Europe and US states, "Privacy choices" in the club office).
- [ ] Purchases: processed by Google Play; Ollywood Games never sees card details; restore and refund routes.
- [ ] Teens: the game is for 13+. Google turns off personalised ads for signed-in under-18 accounts and restricts
      sensitive categories [V 22]; the ad content rating is capped at G.
- [ ] POPIA: Ollywood Games as responsible party, the information officer and contact details, data subject rights,
      and a complaint route to the Information Regulator.
- [ ] Contact: replace `ollywoodgames@gmail.com` if a new address is chosen.

### 3.4 Teen audience, POPIA and consent: what actually applies

- **Families policy:** does not apply while no under-13 group is ticked [V 18].
- **Google's teen protections:** for Google accounts of users under 18, ads personalisation is off and 13 sensitive
  categories are restricted, enforced by Google since Aug 2022 [V 22]. Nothing to code.
- **`tagForUnderAgeOfConsent`:** the game does not know players' ages and has no age gate. Leave it unset. Adding an
  age gate only to set this tag would be new data collection [A].
- **POPIA (South Africa):** section 34 prohibits processing a child's personal information unless an exception in
  section 35 applies, the first being "the prior consent of a competent person" [V 23]. POPIA defines a child as under
  18 [A: definition in section 1, not re-read today]. The advertising ID and IP that AdMob collects from 13 to 17-year
  -old South African players are arguably children's personal information. **This is the one open legal question.** The
  options are: (a) accept it, on the reading that Google is the responsible party for its own ad processing; (b) send
  non-personalised requests for every user in South Africa; (c) get a short opinion from a POPIA adviser. Option (b)
  can be a switch in `ads.json`. Also check whether the information officer must be registered with the Information
  Regulator [A].
- **GDPR, UK GDPR and Swiss law:** UMP with a certified message is the requirement for personalised ads [V 4].
- **US states:** the UMP US message plus GPP [V 6, 7].

### 3.5 Refunds

[A] Google Play lets buyers ask Google for a refund themselves, shortly after purchase. After that, the developer can
refund from Order management in Play Console. Refunded purchases disappear from `getAvailablePurchases`, so the
reconcile at the next online start removes the Season Ticket. State the refund route in the policy and the listing
FAQ. Without a server there is no real-time revocation (Play's Voided Purchases API needs one); that is acceptable.

---

## 4. Release plan and the closed test

### 4.1 Does the monetised build endanger production access? No, if the steps below are followed

- Google's rule: at least 12 testers opted in **continuously** for at least 14 days; opting out and back in loses the
  earlier days [V 24]. Google's page says nothing about new builds.
- A third-party guide says uploading new builds, editing release notes and adding testers do not reset the clock; what
  does reset it is testers opting out, or halting or pausing the closed track [V 25]. Not confirmed by Google, but
  consistent with how the rule is worded (it counts testers, not builds).
- The production application asks what changed because of the closed test and how readiness was judged [V 24].
  Monetisation tested by the same testers is a reasonable answer to that question, not a risk.
- The production-access application is not tied to a particular build. Once access is granted you can release any
  approved build to production [A]. So the application does not have to wait for the 1.1.0 review.
- Note: "day 9 of 14 on 21 Dec" would end on 26 Dec. The owner's date of about 4 Jan suggests the tester count reached
  12 later. Check the live count in Play Console (Closed testing, Testers) before relying on either date.

**Safe order**

1. Do not halt, pause or replace the closed track. Add a release to it; keep the same tester list.
2. Update the declarations (Ads, Advertising ID, Data safety, content rating, privacy policy) **before** sending
   1.1.0 for review. An update whose binary contradicts its declarations is the realistic way to get rejected.
3. Add every closed tester's Google account as a **license tester** (Settings, License testing) so nobody pays real
   money in the test [V 14].
4. Ship 1.1.0 to **internal testing** first. Once it passes there, promote the same `.aab` to closed.
5. Apply for production as soon as the 14 days are met, whatever the state of 1.1.0's review.

### 4.2 Timeline (working days; reviews over the holidays may be slow)

| Date | Step |
| --- | --- |
| 22 Dec | Owner: payments profile, AdMob app, ad units, consent messages, `app-ads.txt` line. Dev: libraries, config plugins, `check-native` passing. |
| 22 to 30 Dec | Build workstreams A to D (section 5). |
| 30 to 31 Dec | 1.1.0 `.aab` (versionCode 2+) to internal. Create the two products (they need the build with the BILLING permission and the payments profile) [V 19]. Test on devices. |
| 31 Dec to 2 Jan | Declarations updated; promote to closed; Google review. |
| about 4 Jan | Apply for production (independent of 1.1.0). |
| On access | Release 1.1.0 to production (staged, for example 20% then 100%). Link the app in AdMob and submit the readiness review; expect limited ad fill for 2 to 3 days [V 15]. |

### 4.3 Test matrix

| Area | How |
| --- | --- |
| Purchases | License testers on the internal track; Play's test cards: approve, decline, slow pending, chargeback [V 14]. Also test: unacknowledged refund (3 min on test), restore after uninstall, a second phone, offline start with the cached Season Ticket, refund then relaunch. Play Billing Lab for error codes and country overrides [V 14]. One final real-card purchase on a non-tester account, then refund it. |
| Adverts | Test IDs in the development build; live IDs with registered test devices on internal. `debugGeography` EEA and REGULATED_US_STATE to see both consent forms; "Do not consent" path; airplane mode; closing the advert early; renderer kill during an advert (`adb shell am kill` on the WebView process, or a low-RAM emulator). |
| Policy | No interstitial at a fixture start, at app launch or after a rewarded advert; the Season Ticket stops interstitials at once. |
| Build | `npm run check`, `npm run check-native` (new permission list), R8 release `.aab` from `android-aab.yml`, emulator smoke test. |

---

## 5. Effort and risks

### 5.1 Phase 1 effort (owner plus AI coding, working days)

| Workstream | Days |
| --- | --- |
| A. Advert shell: libraries, plugins, consent, rewarded, gated interstitial, caps, remote switch, outbox | 2.5 |
| B. Purchases: expo-iap, products, buy, acknowledge or consume, restore, reconcile, cache | 2.5 |
| C. Page side: R1 and R2 offers, club office (Season Ticket, tip, restore, privacy choices), not-available states | 2 |
| D. Tests: bridge cases, `shell.test.js`, `check-native` permission list | 1 |
| E. Paperwork: AdMob setup, Play declarations, privacy policy, `app-ads.txt`, products | 1 |
| F. Device testing and fixes (internal track, license testers, consent geographies, low memory) | 1.5 |
| **Total** | **about 10.5** |

Later work: R3 and R4 placements plus the cosmetic and pack products (v1.2 and v1.3), about 2 days each.
Subscriptions with RevenueCat (not planned), 4 to 6 days. iOS adverts and purchases with App Store paperwork, 4 to 5
days.

### 5.2 Risks

| Risk | Likelihood | Mitigation |
| --- | --- | --- |
| Payments profile or bank verification takes days | Medium | Do it on 22 Dec. Products cannot be created without it [V 19]. |
| AdMob serves little or nothing in the first days after launch (app readiness review; account verification can take up to 2 weeks for new accounts) [V 15] | High for the first days | Graceful `no-fill` path; the owner's existing AdMob account is already verified [A]. |
| A library breaks on SDK 58 / RN 0.88 | Low | expo-iap is built against Expo 58.1 / RN 0.88.1; the ads library requires RN >= 0.86 [V]. Run `check-native` and a CI release build on day 1. |
| R8 strips something in release only [V 3] | Medium | Test the release `.aab`; keep rules if needed; `expo-build-properties` can opt out. |
| WebView renderer killed under advert memory pressure | Medium on low-end phones | Existing rebuild plus the outbox; one preload only. |
| Holiday review delays at Google | Medium | Apply for production independently of 1.1.0; keep 1.0.0 as a fallback production build only if the owner accepts a launch without monetisation. |
| POPIA reading on teen ad data | Low to medium | Section 3.4 options; `ads.json` switch for non-personalised ads in South Africa. |
| Billing Library deadline | None until Aug 2028 | Billing 9.1.0 [V 1]. |
| Declarations do not match the binary (AD_ID, data types) | Medium | Update every section in section 3.1 before sending for review; `check-native` lists the exact permissions. |
| Fee rate confusion around 31 Dec 2026 (new SA structure) | Low | Price for the old 15% / new 10% + billing fee; check Play Console's fee page after 31 Dec [V 8]. |

---

## Sources (all read 21 Dec 2026 unless noted; "stored copy" dates are what the fetch tool reported)

1. Google Play Billing deprecation FAQ (version deadlines table): https://developer.android.com/google/play/billing/deprecation-faq
2. Play Console Help, Advertising ID (AD_ID permission, SDK manifest merge): https://support.google.com/googleplay/android-developer/answer/6048248?hl=en-GB
3. Expo SDK 58 changelog (15 Oct 2026, RN 0.88, R8 on by default): https://expo.dev/changelog/sdk-58
4. AdMob Help, consent management requirements for the EEA, UK and Switzerland: https://support.google.com/admob/answer/13554116?hl=en
5. AdMob Help, European regulations messages (UMP, TCF v2.3, limited ads): https://support.google.com/admob/answer/10113207?hl=en-GB
6. AdMob Help, US state privacy (RDP, GPP, Privacy and messaging): https://support.google.com/admob/answer/9561022
7. Google Developers, AdMob US states privacy compliance (GPP via UMP, rdp extra): https://developers.google.com/admob/flutter/privacy/us-states
8. Play Console Help, lower service fees by region (South Africa 31 Dec 2026; rate table): https://support.google.com/googleplay/android-developer/answer/16954621
9. Play Console Help, service fees (new and existing rates, 5% billing fee, remaining markets): https://support.google.com/googleplay/android-developer/answer/112622?hl=en ; Engadget summary of the announcement: https://www.engadget.com/apps/google-ends-is-30-percent-app-store-fee-and-welcomes-third-party-app-stores-185248673.html
10. RevenueCat pricing ($2.5k MTR free, then 1%): https://www.revenuecat.com/pricing.md
11. Play Console Help, tax rates and VAT (South Africa: Google remits VAT; tax-inclusive prices): https://support.google.com/googleplay/android-developer/answer/138000?hl=en-GB
12. Play Console Help, supported locations for developer and merchant registration (South Africa, ZAR): https://support.google.com/googleplay/android-developer/answer/9306917
13. Play Console Help, create a payments profile: https://support.google.com/googleplay/android-developer/answer/7161426?hl=en-GB
14. Android Developers, test your Play Billing integration (license testers, test cards, 3-minute refund, Play Billing Lab): https://developer.android.com/google/play/billing/test
15. AdMob Help, app readiness review (published public apps only, 2 to 3 days, limited serving): https://support.google.com/admob/answer/10564477?hl=en ; 15b. AdMob Help, set up app-ads.txt (developer website in the listing, file at the domain root, up to 24 h crawl): https://support.google.com/admob/answer/9363762?hl=en
16. Play Console Help, Ads policy (ads appropriate to the content rating, interstitial timing, 15 s rule, rewarded opt-in): https://support.google.com/googleplay/android-developer/answer/9857753?hl=en
17. Play Console Help, content ratings (redo when features change the answers): https://support.google.com/googleplay/android-developer/answer/188189?hl=en-GB
18. Play Console Help, target audience and app content (Families policy scope); read 3 Dec 2026 and recorded in `app/store/play-console-answers.md`: https://support.google.com/googleplay/android-developer/answer/9867159?hl=en-GB
19. Play Console Help, create in-app products (payments profile, BILLING permission, permanent product IDs): https://support.google.com/googleplay/android-developer/answer/1153481?hl=en
20. Google Developers, AdMob Google Play data disclosure (data types, purposes, TLS): https://developers.google.com/admob/android/play-data-disclosure?hl=en
21. AdMob Help, max ad content rating per request and defaults by tag: https://support.google.com/admob/answer/10477886
22. AdMob Help, ad-serving protections for teens: https://support.google.com/admob/answer/12171027?hl=en
23. POPIA section 35 (exceptions, competent person consent), Acts Online: https://www.acts.co.za/protection-of-personal-information-/35__general_authorisation_conc
24. Play Console Help, app testing requirements for new personal developer accounts: https://support.google.com/googleplay/android-developer/answer/14151465?hl=en-GB
25. Testers Community, "Does updating your app reset the 14-day closed testing?" (third-party): https://www.testerscommunity.com/blog/does-updating-app-reset-14-day-closed-testing
26. npm registry and package tarballs, inspected today: react-native-google-mobile-ads 17.6.1 (package.json `sdkVersions`, plugin, `TestIds`, Android manifest), expo-iap 6.8.0 (README "Play Billing 9.1.0", devDependencies Expo ^58.1.0 and RN 0.88.1, BILLING permission), react-native-iap 17.7.0, react-native-purchases 12.4.0 (purchases-hybrid-common 21.12.0).
