# One-Man Team: Play Console answers, section by section

For the first Google Play release, version 1.0.0, package `com.ollywoodgames.onemanteam`. Written 3 December 2026
against the build in this repository at that date. Every answer describes **this build**; when adverts, purchases,
statistics (`statsUrl`) or anything else that touches data is added, redo the sections marked "changes if".

Open each section from Play Console, your app, **Policy and programmes, App content** (Google moves menus around; the
Dashboard's "Set up your app" list links to every one of them). The step-by-step order is in `PLAY-RELEASE-STEPS.md`.

`ollywoodgames@gmail.com` is a placeholder for the public contact address the owner has not chosen yet. Replace it
everywhere (list at the end) before submitting.

What the build contains, for reference (checked by `npm run check-native` on 3 Dec 2026):

| Item | This build |
| --- | --- |
| Android permissions | `INTERNET` (Daily Move monthly files), `VIBRATE` (haptics). Nothing else; no `AD_ID`. |
| Network use | Only `https://onemanteam.app/one-man-team/daily/YYYY-MM.json`, fetched when the 90 bundled Daily Moves (30 Nov 2026 to 27 Feb 2027) do not cover the coming week. The request carries only the file name. |
| Statistics | Code present, switched off: `statsUrl` is empty in `one-man-team/js/config.js`, so nothing is collected, queued or sent. |
| Adverts, purchases, accounts, crash reporting, third-party SDKs that collect data | None |
| Storage | Progress and settings in the app's own storage (AsyncStorage and the WebView's localStorage), included in Android device backup |
| Target SDK | 36 (React Native 0.88 default), which meets Google's requirement for new apps from 31 Aug 2026 |

---

## 1. Create app (Home, Create app)

| Field | Answer |
| --- | --- |
| App name | `One-Man Team: Football Puzzle` |
| Default language | English (United Kingdom), en-GB |
| App or game | **Game** |
| Free or paid | **Owner decision. Cannot be changed from Free to Paid later.** Free still allows adverts or purchases to be added later; Paid means an upfront price and can later become Free. Monetisation is not decided, so decide this before creating the app. If unsure, Free keeps more options open (adverts or purchases can still come later), but it rules out ever charging upfront. |
| Declarations | Tick that the app meets the Developer Programme Policies and that you accept US export laws. |

## 2. App access

**"All functionality in my app is available without any special access restrictions."**

No sign-in, no account, no paywall, no location gate. Nothing else to provide. (Optional note if a field is
offered: "The Daily Move appears on the fixture list after fixtures 1-4 are won. To unlock every fixture at once,
tap the title 'One-Man Team' on the fixture list seven times.")

## 3. Ads

**"No, my app does not contain ads."**

True for this build: no advert SDK, no house adverts, no sponsored content. **Changes if** adverts are added: answer
Yes in the same release (and redo Data safety, the Advertising ID declaration and the privacy policy).

## 4. Advertising ID

If Play Console shows this declaration (it does for apps targeting Android 13 or later):

**"Does your app use advertising ID?" No.**

The manifest has no `com.google.android.gms.permission.AD_ID` permission (asserted by `check-native`). **Changes if**
an advert or analytics SDK is added: most of them add that permission.

## 5. Content rating (IARC questionnaire)

| Field | Answer |
| --- | --- |
| Email address | `ollywoodgames@gmail.com` (used by IARC to send the rating certificate; any address the owner reads will do, it is not shown on the store) |
| Category | **Game** (the option for games, not "Social or communication", not "Reference, news or educational", not "Entertainment / all other app types") |

Answers, by topic. The questionnaire's wording changes; match these to the nearest question. Every answer is No.

| Topic | Answer | Why |
| --- | --- | --- |
| Violence (any kind, including cartoon or fantasy, blood, weapons) | **No** | Tabletop football figures; a tackle wins the ball, nobody is hurt. |
| Fear, horror | **No** | |
| Sexuality, nudity, suggestive themes | **No** | |
| Language (profanity, crude humour, discriminatory language) | **No** | Plain football commentary text. |
| Controlled substances (alcohol, tobacco, drugs) | **No** | |
| Gambling, simulated gambling, real-money contests, loot boxes | **No** | Stars are a personal score; no prizes, no wagering, no randomised rewards. |
| Does the app let users interact or exchange content (chat, voice, images, user-generated content)? | **No** | Sharing a Daily Move result hands a line of text to the phone's own share sheet; nothing is exchanged inside the app. |
| Does the app share the user's current location with other users? | **No** | |
| Does the app allow users to purchase digital goods? | **No** | **Changes if** purchases are added. |
| Unrestricted internet access (a browser or search) | **No** | The only outside link (privacy policy) opens the system browser; the Daily Move download is a fixed file. |
| Does the app contain or promote NFTs, crypto or blockchain? | **No** | |
| Is the app a web browser or search engine? | **No** | |

Expected result: the lowest age band in each system (for example PEGI 3, ESRB Everyone, USK 0). The certificate
is what counts; if a rating authority later overrides it, the email tells you how to appeal. **Redo** the
questionnaire whenever a change affects an answer (Google requires it).

## 6. Target audience and content

| Question | Answer |
| --- | --- |
| Target age groups | **13-15, 16-17, 18 and over.** Do **not** tick 5 and under, 6-8 or 9-12. |
| Could your store listing unintentionally appeal to children? (asked when no under-13 group is chosen) | **No.** The listing uses tabletop football figures and a printed-programme style, no young characters, no child-oriented wording. |
| Store presence / "Appeals to children" follow-ups | Accept the defaults that follow from "not designed for children". |

What this means (Google's help, read 3 Dec 2026):

- The game is **not designed for children under 13**, unless the owner decides otherwise. Choosing only 13 and over
  keeps the app outside the **Families policy**: no requirement to use only Families self-certified advert SDKs, no
  neutral age screen, no Teacher Approved / Expert Approved programme.
- The app still has to meet the normal Developer Programme Policies. Google may still reject the listing if its
  graphics look aimed at children ("youthful animation or young characters"). If that happens, the choices are to
  change the graphics or to target under-13s and comply with Families policy.
- 13-15 and 16-17 may count as children under some countries' laws. The game collects no personal data, so that
  changes nothing for this build; it matters when adverts or statistics arrive.
- If the owner wants children under 13 as an audience: tick the younger groups, and before any advert ships, use
  only Families self-certified advert SDKs and add the required disclosures. Say so before the app is created.

## 7. News apps

**"Is your app a news app?" No.**

## 8. Data safety

The form lists the questions in order. Answers for this build:

| Step and question | Answer |
| --- | --- |
| Overview | Read and continue. |
| **Data collection and security: "Does your app collect or share any of the required user data types?"** | **No.** |
| (The encryption-in-transit, deletion and data-type questions appear only after a Yes. They are skipped.) | |
| Account creation (if asked) | "My app does not allow users to create an account." |
| Independent security review (optional badge) | Leave off. |
| Data types | None selected. |
| Preview | The store will show "No data collected" and "No data shared with third parties". Submit. |

Why "No" is truthful, field by field (our reading of Google's definitions, not legal advice):

- **"Collect" means transmitting data from your app off the user's device** (Google's definition). Progress,
  settings, play log and downloaded Daily Move files stay on the device. On-device-only data is out of scope.
- **The Daily Move request** asks onemanteam.app for a public file named by month. It sends no user data: no
  identifier, no progress, no settings, no location. Like every internet request it reveals the device's IP address
  to the server (GitHub Pages). Google says IP addresses are to be disclosed "based on their particular usage", and
  must be declared as location when used to determine location. Ollywood Games does not receive, store or use the
  IP address for anything, does not use it for location, and has no access to GitHub's server logs; the use is a
  transient, real-time request for content, which Google's FAQ says need not be included when it is ephemeral. So no
  data type is declared. If you prefer the most cautious reading, nothing in the form fits better anyway: there is
  no "IP address" data type, and declaring "Approximate location" would be untrue.
- **Statistics:** switched off (`statsUrl` empty). Nothing is collected while it is empty.
- **Device backup:** the player's Google device backup is theirs, not collection by the developer.
- **Advertising ID:** not used (section 4).
- **Privacy policy** (required even with no data collected): `https://onemanteam.app/privacy.html` (section 12).

**Changes if** `statsUrl` is set: then answer Yes; App activity, App interactions; collected, not shared, not
ephemeral; optional (users can turn it off); purpose Analytics; encrypted in transit Yes (HTTPS); deletion: No
(messages carry no identifier). Full wording is in `app/README.md`, "Data safety answers once the statistics address
is set". Adverts or purchases need their SDKs' own disclosures.

## 9. Government apps

**"Is your app developed by or on behalf of a government?" No.**

## 10. Financial features

**"My app doesn't provide any financial features."** (Select that option; no loans, payments, banking, crypto,
trading or insurance.)

## 11. Health apps

**"My app does not have any health features."** (Select that option; none of the health categories apply. A
football game is not a fitness or health app.)

If Play Console also shows a COVID-19 contact tracing and status declaration: **No, it is not a publicly available
COVID-19 contact tracing or status app.**

## 12. Privacy policy

`https://onemanteam.app/privacy.html`

The page was rewritten on 3 Dec 2026 for the Android app, the iPhone app and the web version. Before submitting:
replace `ollywoodgames@gmail.com` on the page with the real address, push, and open the URL on a phone to check it is live
(GitHub Pages can take a few minutes).

## 13. App category and tags (Grow users, Store presence, Store settings)

| Field | Answer |
| --- | --- |
| App or game | Game |
| Category | **Sports** |
| Tags | Up to five from Google's list, nearest to: Football (soccer), Sports, Puzzle, Casual, Single player |

## 14. Store listing contact details (Store settings)

| Field | Answer |
| --- | --- |
| Email address (required, shown publicly) | `ollywoodgames@gmail.com` |
| Phone number (optional) | Leave empty |
| Website (optional) | `https://onemanteam.app/` |
| External marketing (Play advertising your app outside Play) | Leave on (default) unless you object |

## 15. Main store listing (Grow users, Store presence, Main store listing)

All text and graphics are in `app/store/play-store-listing.md`:

| Field | Source |
| --- | --- |
| App name | `One-Man Team: Football Puzzle` |
| Short description | The 78-character block (starts with the tagline) |
| Full description | The full description block |
| App icon | `app/store/play-icon-512.png` |
| Feature graphic | `app/store/feature-graphic-1024x500.png` |
| Video (optional) | Leave empty |
| Phone screenshots | `app/store/screenshots/android/01-goal.png` to `08-practice.png`, in that order, with the alt text from the table |
| 7-inch and 10-inch tablet, Chromebook screenshots | Leave empty (optional) |
| Translation | Add English (United States) with the US title, short and full description |

## 16. Countries and regions (Test and release, Production, Countries / regions)

**Add all countries and regions** offered. Nothing in the game is region-specific, it has no real clubs or players,
and it has no adverts or purchases that would need tax or consent work per country. Do the same for the closed test
track (testers outside the selected countries cannot install).

## 17. Release ("What's new")

Release notes for 1.0.0: the block in `play-store-listing.md`. Use it for internal, closed and production releases.

## 18. Things Play Console may also ask (answer if shown)

| Prompt | Answer |
| --- | --- |
| Photo and video permissions declaration | Not applicable: the app requests no media permissions. |
| Foreground service, exact alarm, full-screen intent, accessibility, VPN, SMS / call log, all-files access, location in the background | Not applicable: none are used. |
| "Restrict minor access" | Leave off (only relevant when 18 and over is the sole audience). |
| Developer identity / contact verification | Complete whatever Play Console asks for on the account (Google verifies personal accounts). |
| Pre-registration | Not needed. |
| Managed publishing | Optional. Turn it on if you want to choose the exact moment an approved release goes live. |

---

## Where `ollywoodgames@gmail.com` appears (replace all before submitting)

| File | Where |
| --- | --- |
| `privacy.html` | "Who we are" and "Your rights" (2 places) |
| `app/store/play-console-answers.md` | This file: content rating email (section 5), store contact email (section 14), section 12, and the intro and this list |
| `app/store/play-store-listing.md` | Category, tags and contact details table |
| `app/store/app-store-listing.md` | READ FIRST, App Privacy answers, URLs table (support and privacy URL rows) |
| `app/store/PLAY-RELEASE-STEPS.md` | Step 1 and step 16 (where it is replaced and pasted into Play Console) |
| `app/store/release-checklist.md` | The note at the top of the Google Play section |

In Play Console it goes into: Store settings, Email address; Content rating, Email address.
`grep -rn ollywoodgames@gmail.com .` from the repository root lists every occurrence.

## Sources (all read 3 December 2026)

- Provide information for Google Play's Data safety section (definitions of collection, sharing and ephemeral processing; IP addresses; privacy policy required even with no data): Play Console Help, https://support.google.com/googleplay/android-developer/answer/10787469?hl=en
- Target audience and app content (age groups, Families policy, appeal to children): Play Console Help, https://support.google.com/googleplay/android-developer/answer/9867159?hl=en-GB
- Content ratings (IARC questionnaire, email for IARC, redo on change, misrepresentation): Play Console Help, https://support.google.com/googleplay/android-developer/answer/188189?hl=en-GB and https://support.google.com/googleplay/android-developer/answer/9898843?hl=en
- Prepare your app for review (privacy policy, ads, app access, target audience, content rating declarations): Play Console Help, https://support.google.com/googleplay/android-developer/answer/9859655?hl=en
- Advertising ID (AD_ID permission for apps targeting Android 13 and later): Play Console Help, https://support.google.com/googleplay/android-developer/answer/6048248?hl=en-GB
- App testing requirements for new personal developer accounts (12 testers, 14 days): Play Console Help, https://support.google.com/googleplay/android-developer/answer/14151465?hl=en-GB
- Preview assets (screenshots, feature graphic): Play Console Help, https://support.google.com/googleplay/android-developer/answer/9866151?hl=en-GB
- Target API level requirement (API 36 for new apps and updates from 31 Aug 2026): Android Developers, https://developer.android.com/google/play/requirements/target-sdk
- The game's own code for what it stores and sends: `one-man-team/js/game.js` (Daily Move fetch, statistics), `one-man-team/js/config.js`, `app/app.config.js`, `app/app.json`, `app/scripts/check-native.js`
