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

1. **[OWNER]** Decide the public contact email. Replace `ollywoodgames@gmail.com` everywhere it appears (list at the end
   of Answers; `grep -rn ollywoodgames@gmail.com .` finds them all). Commit and push, so `privacy.html` goes live.
2. **[OWNER]** Decide Free or Paid (Answers, section 1). Free can never become Paid.
3. **[OWNER]** Find out when your Play developer account was created. Any one of these works:
   - Search your Gmail for the "Welcome to Google Play Console" email, or the US$25 registration receipt from
     Google Payments (payments.google.com, Activity).
   - Or create the app first (Part C) and look at the Dashboard: if it lists "Set up a closed test" / "Apply for
     production" tasks, and Test and release, Production is locked, the requirement applies to you.
4. If the account was created **after 13 November 2023**, you must run a closed test with at least 12 testers opted
   in for the last 14 days in a row before you can apply for production (Part F). Plan for it unless step 3 shows
   otherwise.
5. Check that https://onemanteam.app/privacy.html opens on your phone and shows your email.
6. **Daily Move files for after February.** The app has 90 moves bundled, up to 27 Feb 2027. After that it
   downloads `one-man-team/daily/YYYY-MM.json` from the website. Today `2027-02.json` and `2027-03.json` hold one day
   each. Full monthly files (from `tools/gen/daily.js`) must be published before about 20 Feb 2027, when the app
   starts asking for the coming week. Not needed to launch, needed by February.

## Part B. One-time build setup (Expo account, token, GitHub secret)

The build runs on Expo's servers (EAS) and is started from GitHub Actions. Signing keys stay with Expo and Google;
nothing secret goes into the repository.

7. **[OWNER]** Create a free Expo account at https://expo.dev/signup (or sign in to the one your other games use;
   using the same account keeps all credentials together).
8. **[OWNER]** Create an access token: https://expo.dev/settings/access-tokens, "Create token", name it
   `github-actions-onemanteam`, copy the token (it is shown once). Treat it like a password.
9. **[OWNER]** Add it to GitHub: the repository on github.com, Settings, Secrets and variables, Actions,
   "New repository secret". Name: `EXPO_TOKEN`. Secret: the token. Add secret.
10. **[OWNER]** Link the project and create the signing key, once. EAS cannot create a keystore in non-interactive
    mode, so this one step needs a terminal. Open a GitHub Codespace on the repository (Code, Codespaces, Create;
    a laptop is easier than a phone for this) and run:

    ```bash
    cd app
    npm ci
    export EXPO_TOKEN=paste-the-token-here
    npx eas-cli@latest init
    npx eas-cli@latest credentials -p android
    ```

    - `init` creates the EAS project. Because the project has `app.config.js`, it may print two lines
      (`extra.eas.projectId` and `owner`) to paste into `app/app.json` under `"expo"`. Paste them, then
      `git add app/app.json && git commit -m "Link EAS project" && git push`.
    - `credentials`: choose the `production` profile, then Keystore, then "Set up a new keystore" (let EAS generate
      it). This is the **upload key**. Google will hold the real app signing key (step 21).
    - Optional backup: in the same menu, "Download existing keystore" and keep it somewhere safe that is not this
      repository.
11. Nothing else to configure: `app/eas.json` already has a `production` profile that builds an `.aab`
    (`buildType: app-bundle`), uses EAS-held credentials (`credentialsSource: remote`) and raises `versionCode` on
    every build (`appVersionSource: remote`, `autoIncrement: true`). The first build will be versionCode 2; that is
    fine.

## Part C. Build the .aab

12. **[OWNER]** On github.com: the repository, Actions, "Android build (Play)", Run workflow, keep "Wait" ticked,
    Run workflow.
13. It takes about 15-30 minutes. When it finishes, open the run; the summary shows the version, the build page and
    the `.aab` download link. If it fails at "Check the EXPO_TOKEN secret" or "Check the EAS project is linked",
    redo step 9 or 10.
14. **[OWNER]** Download the `.aab`: tap the link in the run summary, or open https://expo.dev, the project
    "one-man-team", Builds, the newest Android build, Download. On a phone it saves to Downloads.

## Part D. Create the app and fill in App content

15. **[OWNER]** Play Console (https://play.google.com/console), Home, Create app. Fill it in from Answers, section 1.
16. **[OWNER]** Dashboard, "Set up your app". Work through each item with Answers:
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
17. **[OWNER]** Store settings: category Sports, tags, contact email (Answers, sections 13 and 14).
18. **[OWNER]** Main store listing: title, short and full description, icon, feature graphic, the eight phone
    screenshots in order with their alt text (Listing; Answers, section 15). Add the English (United States)
    translation from Listing.

## Part E. Internal testing (no review, minutes to go live)

19. **[OWNER]** Test and release, Testing, Internal testing, Testers tab: create an email list (yourself and anyone
    helping), Save.
20. **[OWNER]** Internal testing, Create new release.
21. **[OWNER]** If asked about app signing: keep the default, "Releases signed by Google Play" (Play App Signing).
    Google keeps the app signing key; the EAS keystore is only the upload key. If the upload key is ever lost, Google
    can reset it.
22. **[OWNER]** Upload the `.aab` from step 14. The first upload of a new app must be done by hand like this.
23. **[OWNER]** Release notes: paste the 1.0.0 block from Listing. Next, Save, then "Save and publish" / Start
    rollout to Internal testing.
24. **[OWNER]** Testers tab, copy the "Join on the web" link, open it on your phone, accept, install from Play.
25. **[OWNER]** Run the phone checklist in `app/README.md` ("Checklist on a real phone (Android)"), including
    aeroplane mode for the fixtures and, with a connection, that the Daily Move shows today's move.
26. Fix anything found, then build again (step 12) and upload the new `.aab` the same way. versionCode goes up by
    itself.

## Part F. Closed test: 12+ testers for 14 days (only if step 3 says it applies)

27. **[OWNER]** Recruit 15 to 20 people, not 12, so a few dropping out does not reset the clock. Each needs an
    Android phone and a Google account. Family, friends, football friends, a WhatsApp group. Tell them what is asked:
    join, install, play a few fixtures and the Daily Move every few days, keep it installed, do not leave the test,
    for 14 days.
28. **[OWNER]** Create a Google Group for testers (groups.google.com, Create group, e.g.
    `onemanteam-testers@googlegroups.com`, anyone can ask to join or invite by email). A group is easier than an
    email list: people can be added without touching Play Console.
29. **[OWNER]** Test and release, Testing, Closed testing, Create track (or use the default "Closed testing"
    track). Countries / regions: add all. Testers: add the Google Group (or an email list). Feedback channel: your
    email or a WhatsApp link.
30. **[OWNER]** Closed testing, Create new release, "Add from library" the build tested internally (or upload a new
    `.aab`), release notes, Save, then send it for review (Publishing overview, "Send changes for review"). Closed
    releases are reviewed; allow a few days for the first.
31. **[OWNER]** When approved, copy the closed test's opt-in link and send it with the Play install link to every
    tester. Each must open the link while signed in with the Google account in the group, tap "Become a tester",
    then install from Play.
32. **[OWNER]** Count opted-in testers in Play Console (Closed testing, the track, Testers). The 14 days count only
    while at least 12 are opted in; a tester who leaves and rejoins starts again. Remind people in week one.
33. **[OWNER]** Keep notes as you go. The production application asks how easy recruiting was, how engaged testers
    were, what feedback you got and how you collected it, and what you changed. One small update during the test
    (step 12, then promote it to the closed track) gives you a real answer to "what did you change".
34. **[OWNER]** After 14 full days with 12 or more opted in: Dashboard, "Apply for production". Answer the three
    parts (about your closed test; about your game: audience 13+, what it is, a modest first-year install estimate;
    about production readiness: what you changed and why it is ready). Allow about a week for Google's
    answer.

If the account was created before 13 November 2023, skip Part F: Production is open as soon as Part D is complete.

## Part G. Production

35. **[OWNER]** Test and release, Production, Countries / regions: add all (Answers, section 16).
36. **[OWNER]** Production, Create new release, "Add from library" the tested build, paste the release notes.
37. **[OWNER]** Optional: choose a staged rollout (for example 20%) to start small; you can raise it later.
38. **[OWNER]** Next, then Publishing overview, "Send changes for review". New apps from new personal accounts can
    take several days. If "Managed publishing" is on, press Publish yourself when it is approved.
39. **[OWNER]** If Google rejects something, the email names the policy. Fix the listing, the declaration or the
    build as it says, and resubmit.
40. Once live: check the store page on a phone, that the Data safety section says no data collected, and that the
    content rating shows.

## Later releases

41. Build: step 12. EAS raises versionCode itself.
42. Upload by hand as in Part E, or set up `eas submit` with a Google service-account key (`app/README.md`, "To a
    production AAB and Google Play"); never commit that key.
43. Redo Data safety, Ads, Advertising ID, content rating and the privacy policy in the same release that adds
    adverts, purchases, statistics or anything else that touches data (Answers, "Changes if" notes).

## What only the owner can do (summary)

Contact email; Free or Paid; checking the account's creation date; Expo account, access token and GitHub secret;
`eas init` and the keystore (one Codespace session); starting builds; everything in Play Console (create app, App
content, listing, uploads, testers, applying for production, sending for review); recruiting and keeping 12+
testers; testing on a real phone; publishing full monthly Daily Move files before late February 2027.

## Sources (read 3 December 2026)

- App testing requirements for new personal developer accounts: https://support.google.com/googleplay/android-developer/answer/14151465?hl=en-GB
- Expo, Building on CI (GitHub Actions with EXPO_TOKEN, run a local build once to create credentials): https://docs.expo.dev/build/building-on-ci/
- Expo, Programmatic access (personal access tokens at expo.dev/settings/access-tokens): https://docs.expo.dev/accounts/programmatic-access/
- Expo, App version management (remote version source and autoIncrement): https://docs.expo.dev/build-reference/app-versions/
- Expo forums, "Generating a new Keystore is not supported in --non-interactive mode": https://forums.expo.dev/t/error-generating-a-new-keystore-is-not-supported-in-non-interactive-mode/68595
- Other Play Console sources: see the end of `play-console-answers.md`.
