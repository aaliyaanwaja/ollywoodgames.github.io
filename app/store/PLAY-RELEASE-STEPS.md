# One-Man Team on Google Play: release steps

From "create the app in Play Console" to "live in production". One step per line, written to be followed on a
phone. **[OWNER]** marks steps only the owner can do (his accounts, his money, his decisions). Everything not
marked is already done in this repository or is a check.

Answers to paste: `app/store/play-console-answers.md` (called "Answers" below).
Text and images: `app/store/play-store-listing.md` (called "Listing").
App ID (permanent from the first upload): `com.ollywoodgames.onemanteam`.

Rough timeline if the 14-day closed test applies: 1 evening of setup, 1-2 days internal testing, 14+ days closed
test, up to about a week for the production application and review. About three to four weeks in all.

---

## Part A. Before you start

1. Contact email: `ollywoodgames@gmail.com` (decided 4 Dec 2026). It is already in `privacy.html` and in Answers.
2. Price: **Free** (decided 4 Dec 2026; Free can never become Paid). Version 1.0.0 has **no ads and no in-app
   purchases**, so answer "Contains ads: No" and leave in-app products empty. Ads and purchases come in a later
   version, which must update the declarations in the same release (step 46).
3. **[OWNER]** Find out when your Play developer account was created. Any one of these works:
   - Search your Gmail for the "Welcome to Google Play Console" email, or the US$25 registration receipt from
     Google Payments (payments.google.com, Activity).
   - Or create the app first (Part D) and look at the Dashboard: if it lists "Set up a closed test" / "Apply for
     production" tasks, and Test and release, Production is locked, the requirement applies to you.
4. If the account was created **after 13 November 2023**, you must run a closed test with at least 12 testers opted
   in for the last 14 days in a row before you can apply for production (Part F). Plan for it unless step 3 shows
   otherwise.
5. Check that https://onemanteam.app/privacy.html opens on your phone and shows your email.
6. **Daily Move files for after February.** The app has 90 moves bundled, up to 27 Feb 2027. After that it
   downloads `one-man-team/daily/YYYY-MM.json` from the website. Today `2027-02.json` and `2027-03.json` hold one day
   each. Full monthly files (from `tools/gen/daily.js`) must be published before about 20 Feb 2027, when the app
   starts asking for the coming week. Not needed to launch, needed by February.

## Part B. How the .aab is built (nothing to set up for the first release)

The `.aab` is built and signed on GitHub's own machines by `.github/workflows/android-aab.yml` ("Android App
Bundle (Play)" under Actions). No Expo account, no token, no Codespace. It runs when something is pushed to the
branch `android-release`, or when you press Run workflow.

7. Every run: generates the Android project (`expo prebuild`), builds `bundleRelease`, signs it with the **upload
   key**, checks the signature (`jarsigner -verify`, and that it is not the debug key), checks the package name,
   versionCode, versionName, target SDK (Google Play needs API 36 or higher) and that the only permissions are
   INTERNET and VIBRATE, then installs it on an Android emulator and checks the game appears (screenshot saved).
8. Signing, the first time: with no signing secrets in the repository, the run **creates a new upload key** and
   stores it only encrypted, in the artifact `upload-key-encrypted-<run number>`. The private RSA key that opens it
   is kept outside the repository (it was created with this workflow and handed over with the first build). Each
   such run makes a different key, so the `.aab` you upload and the key you keep must come from the **same run**.
9. Signing, every later time: once the four secrets in step 42 exist, every run signs with that same key.
10. versionCode: taken from `android.versionCode` in `app/app.json` (1 for the first release). For a later build,
    raise it in `app/app.json`, or type a number in the "versionCode" box when you press Run workflow. Play refuses
    a versionCode it has already seen. versionName is `version` in `app/app.json` ("1.0.0").
11. The older Expo route (`.github/workflows/android-build.yml`, EAS) still exists and is **optional**. Do not mix
    the two for the same app unless you move the upload key across: Play accepts only bundles signed with the
    upload key it has on record.

## Part C. Get the .aab and the upload key

12. The first build has been made. If you need to make one: github.com, the repository, Actions, "Android App
    Bundle (Play)", Run workflow, branch `main`, Run workflow. It takes about 30-45 minutes.
13. Open the finished run (green tick). The summary at the top shows the version, the target SDK and the upload
    certificate's SHA-256 fingerprint.
14. **[OWNER]** Scroll to **Artifacts** at the bottom of the run page and download (you must be signed in to GitHub):
    - `one-man-team-aab-<run>`: a zip holding `one-man-team-1.0.0-1.aab` and `build-info.txt`. Unzip it; the
      `.aab` is what you upload to Play.
    - `upload-key-encrypted-<run>` (first build only): the upload keystore and its passwords, encrypted. Decrypt it
      with the private key (instructions in the README.txt inside), or hand it to whoever holds that key.
    - `smoke-test-<run>`: the emulator screenshot, if you want to see it.
15. **[OWNER]** Keep `upload-keystore.jks` and `upload-key.txt` (alias, passwords, SHA-256) in a password manager
    or another safe place that is not this repository. Every future update must be signed with this key. If it is
    lost, Google can reset the upload key: make a new key, then in Play Console open the Play app signing page
    (Protected with Play, Play Store distribution, Go to Play app signing), "Upload key certificate", "Request upload
    key reset", and upload the new key's certificate. It takes some days; the app itself is not lost, because Google
    holds the app signing key.

## Part D. Create the app and fill in App content

16. **[OWNER]** Play Console (https://play.google.com/console), Home, Create app. Fill it in from Answers, section 1.
17. **[OWNER]** Dashboard, "Set up your app". Work through each item with Answers:
    - App access: section 2
    - Ads: section 3
    - Content rating: section 5 (IARC email `ollywoodgames@gmail.com`)
    - Target audience and content: section 6 (13-15, 16-17, 18+)
    - News apps: section 7
    - Data safety: section 8 ("No")
    - Government apps: section 9
    - Financial features: section 10
    - Health apps: section 11
    - Advertising ID (if listed): section 4
    - Privacy policy: section 12
18. **[OWNER]** Store settings: category Sports, tags, contact email (Answers, sections 13 and 14).
19. **[OWNER]** Main store listing: title, short and full description, icon, feature graphic, the eight phone
    screenshots in order with their alt text (Listing; Answers, section 15). Add the English (United States)
    translation from Listing.

## Part E. Internal testing (no review, minutes to go live)

20. **[OWNER]** Test and release, Testing, Internal testing, Testers tab: create an email list (yourself and anyone
    helping), Save.
21. **[OWNER]** Internal testing, Create new release.
22. **[OWNER]** App signing: keep the default, "Releases signed by Google Play" (Play App Signing; "Use Google-
    generated key"). Google creates and keeps the app signing key that players' phones see. The key from step 15 is
    only the **upload key**: Play records it from this first upload, and every later upload must be signed with it.
    To check, open the Play app signing page (Protected with Play, Play Store distribution, Go to Play app signing):
    the "Upload key certificate" SHA-256 must equal the one in
    `build-info.txt` / `upload-key.txt`.
23. **[OWNER]** Upload the `.aab` from step 14. The first upload of a new app must be done by hand like this.
24. **[OWNER]** Release notes: paste the 1.0.0 block from Listing. Next, Save, then "Save and publish" / Start
    rollout to Internal testing.
25. **[OWNER]** Testers tab, copy the "Join on the web" link, open it on your phone, accept, install from Play.
26. **[OWNER]** Run the phone checklist in `app/README.md` ("Checklist on a real phone (Android)"), including
    aeroplane mode for the fixtures and, with a connection, that the Daily Move shows today's move.
27. Fix anything found, then build again (step 42 first, then step 43) and upload the new `.aab` the same way.
    Raise versionCode for every upload.

## Part F. Closed test: 12+ testers for 14 days (only if step 3 says it applies)

28. **[OWNER]** Recruit 15 to 20 people, not 12, so a few dropping out does not reset the clock. Each needs an
    Android phone and a Google account. Family, friends, football friends, a WhatsApp group. Tell them what is asked:
    join, install, play a few fixtures and the Daily Move every few days, keep it installed, do not leave the test,
    for 14 days.
29. **[OWNER]** Create a Google Group for testers (groups.google.com, Create group, e.g.
    `onemanteam-testers@googlegroups.com`, anyone can ask to join or invite by email). A group is easier than an
    email list: people can be added without touching Play Console.
30. **[OWNER]** Test and release, Testing, Closed testing, Create track (or use the default "Closed testing"
    track). Countries / regions: add all. Testers: add the Google Group (or an email list). Feedback channel: your
    email or a WhatsApp link.
31. **[OWNER]** Closed testing, Create new release, "Add from library" the build tested internally (or upload a new
    `.aab`), release notes, Save, then send it for review (Publishing overview, "Send changes for review"). Closed
    releases are reviewed; allow a few days for the first.
32. **[OWNER]** When approved, copy the closed test's opt-in link and send it with the Play install link to every
    tester. Each must open the link while signed in with the Google account in the group, tap "Become a tester",
    then install from Play.
33. **[OWNER]** Count opted-in testers in Play Console (Closed testing, the track, Testers). The 14 days count only
    while at least 12 are opted in; a tester who leaves and rejoins starts again. Remind people in week one.
34. **[OWNER]** Keep notes as you go. The production application asks how easy recruiting was, how engaged testers
    were, what feedback you got and how you collected it, and what you changed. One small update during the test
    (step 43, then promote it to the closed track) gives you a real answer to "what did you change".
35. **[OWNER]** After 14 full days with 12 or more opted in: Dashboard, "Apply for production". Answer the three
    parts (about your closed test; about your game: audience 13+, what it is, a modest first-year install estimate;
    about production readiness: what you changed and why it is ready). Allow about a week for Google's
    answer.

If the account was created before 13 November 2023, skip Part F: Production is open as soon as Part D is complete.

## Part G. Production

36. **[OWNER]** Test and release, Production, Countries / regions: add all (Answers, section 16).
37. **[OWNER]** Production, Create new release, "Add from library" the tested build, paste the release notes.
38. **[OWNER]** Optional: choose a staged rollout (for example 20%) to start small; you can raise it later.
39. **[OWNER]** Next, then Publishing overview, "Send changes for review". New apps from new personal accounts can
    take several days. If "Managed publishing" is on, press Publish yourself when it is approved.
40. **[OWNER]** If Google rejects something, the email names the policy. Fix the listing, the declaration or the
    build as it says, and resubmit.
41. Once live: check the store page on a phone, that the Data safety section says no data collected, and that the
    content rating shows.

## Later releases

42. **[OWNER]** Once, before the second build: put the upload key into GitHub so that every build signs with it.
    On github.com: the repository, Settings, Secrets and variables, Actions, "New repository secret". Add four
    secrets (name exactly as written, value from `upload-key.txt`):
    - `ANDROID_KEYSTORE_BASE64`: the keystore file as base64 text, on one line. Make it with
      `base64 -w0 upload-keystore.jks > upload-keystore.b64` (Linux, Codespace), `base64 -i upload-keystore.jks -o
      upload-keystore.b64` (Mac), or in PowerShell
      `[Convert]::ToBase64String([IO.File]::ReadAllBytes("upload-keystore.jks")) > upload-keystore.b64`.
      Paste the whole content of `upload-keystore.b64`.
    - `ANDROID_KEYSTORE_PASSWORD`: the keystore password.
    - `ANDROID_KEY_ALIAS`: the key alias (`upload`).
    - `ANDROID_KEY_PASSWORD`: the key password (the same as the keystore password for this key).
    Delete the `.b64` file afterwards. Secrets cannot be read back from GitHub, only replaced; the build fails with
    a clear message if only some of the four are set.
43. Build: raise `android.versionCode` in `app/app.json` (and `version` if you want a new version name), commit,
    then either push to the branch `android-release` (`git push origin HEAD:android-release`) or press Run workflow
    (Actions, "Android App Bundle (Play)", Run workflow; you can type the versionCode there instead). Check in the run
    summary that the upload certificate SHA-256 is the same as before.
44. Upload by hand as in Part E (download the artifact as in step 14), or set up `eas submit` with a Google
    service-account key (`app/README.md`); never commit that key.
45. If a run ever says "No signing secrets: creating a NEW upload keystore", the secrets are missing: do not upload
    that `.aab` (Play will refuse it, because it is signed with a different key).
46. Redo Data safety, Ads, Advertising ID, content rating and the privacy policy in the same release that adds
    adverts, purchases, statistics or anything else that touches data (Answers, "Changes if" notes).

## What only the owner can do (summary)

Checking the account's creation date; downloading the `.aab` and the encrypted upload key from the run page and
keeping the key safe; adding the four signing secrets before the second build; starting later builds;
everything in Play Console (create app, App content, listing, uploads, Play App Signing, testers, applying for
production, sending for review); recruiting and keeping 12+ testers; testing on a real phone; publishing full
monthly Daily Move files before late February 2027.

## Sources (read 3 and 4 December 2026)

- App testing requirements for new personal developer accounts: https://support.google.com/googleplay/android-developer/answer/14151465?hl=en-GB
- Target API level requirements for Google Play apps ("Starting August 31 2026: New apps and app updates must target Android 16 (API level 36) or higher"): https://developer.android.com/google/play/requirements/target-sdk
- Play App Signing, upload key reset ("Request upload key reset"; "you are not locked out of your app"): https://support.google.com/googleplay/android-developer/answer/9842756?hl=en
- GitHub, Using secrets in GitHub Actions: https://docs.github.com/en/actions/security-for-github-actions/security-guides/using-secrets-in-github-actions
- The optional EAS route (Expo, Building on CI): https://docs.expo.dev/build/building-on-ci/
- Other Play Console sources: see the end of `play-console-answers.md`.
