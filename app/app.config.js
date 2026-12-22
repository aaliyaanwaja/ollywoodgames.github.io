// Dynamic part of the Expo config. Everything static (name, identifiers, version, icons, permissions) lives in app.json.
//
// Network (decided 3 Dec 2026, store release 1.0.0): the Android build KEEPS the INTERNET permission, in every
// profile. The first 90 Daily Moves (30 Nov 2026 to 27 Feb 2027) are bundled; after that the game fetches one small
// file per month from https://onemanteam.app/one-man-team/daily/ (js/game.js, fetchMonth). Without INTERNET the Daily
// Move would quietly stop on 28 Feb 2027. The request carries nothing about the player, and play statistics stay off
// while statsUrl in one-man-team/js/config.js is empty. Play Data safety answers: app/store/play-console-answers.md.
// INTERNET is listed in app.json `android.permissions` so that it is visibly intended; check-native.js asserts it.
//
// iOS: the store Info.plist carries no local-network keys. expo-dev-client adds NSLocalNetworkUsageDescription and
// NSBonjourServices so that a development build can find Metro. Its own Xcode build phase strips them from Release
// builds; removing them here as well means the generated Info.plist never contains a usage-description string the
// shipped app does not need, whatever that build phase does. (Fetching over HTTPS needs no Info.plist key.)
const { withInfoPlist } = require('expo/config-plugins');

const DEV_ONLY_PLIST_KEYS = ['NSLocalNetworkUsageDescription', 'NSBonjourServices'];

const withoutDevOnlyPlistKeys = config =>
  withInfoPlist(config, cfg => {
    for (const key of DEV_ONLY_PLIST_KEYS) delete cfg.modResults[key];
    return cfg;
  });

// Development client (APP_VARIANT=development, set by .github/workflows/android-dev-client.yml): a separate app,
// "One-Man Team (dev)" with the id suffix .dev, so it installs next to the Play build instead of clashing with it
// (different package, different signing key). Store builds never set APP_VARIANT.
const withDevVariant = config => {
  if (process.env.APP_VARIANT !== 'development') return config;
  return {
    ...config,
    name: `${config.name} (dev)`,
    android: { ...config.android, package: `${config.android.package}.dev` },
    ios: { ...config.ios, bundleIdentifier: `${config.ios.bundleIdentifier}.dev` },
  };
};

module.exports = ({ config: base }) => {
  const config = withDevVariant(base);
  const profile = process.env.EAS_BUILD_PROFILE;
  const storeBuild = profile === 'preview' || profile === 'production';
  if (!storeBuild) return config;
  // Listed FIRST on purpose. Expo chains Info.plist modifiers so that the one registered first runs last; this entry
  // therefore sees the plist after every other plugin (including the automatically applied dev-client one) has
  // written to it. tests/shell.test.js compiles the config and checks the result rather than trusting the ordering.
  return { ...config, plugins: [withoutDevOnlyPlistKeys, ...(config.plugins ?? [])] };
};
