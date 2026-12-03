/* Release settings. Kept apart from the game code so the owner can change them without touching it.
   statsUrl   where the two anonymous statistics messages go (retention plan, proposal 1; privacy.html). EMPTY: nothing is
              collected, queued or sent until an endpoint exists. When one is set, update privacy.html first and switch the Play
              Data safety answers over (app/store/play-console-answers.md, section 8). The Android build already has
              INTERNET (for the Daily Move files).
   site       the public web build. Share links point here (?daily=N opens that day's move in a browser) and later Daily
              Moves are fetched from site + 'daily/YYYY-MM.json'. GitHub Pages must be switched on for the repository
              (Settings, Pages, branch main, folder /) before either works. */
window.OMT_SETTINGS = {
  statsUrl: '',
  site: 'https://onemanteam.app/one-man-team/'
};
