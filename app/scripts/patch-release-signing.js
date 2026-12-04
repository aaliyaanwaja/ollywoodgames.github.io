#!/usr/bin/env node
/* Makes the generated Android project sign RELEASE builds with the upload key, never with the debug key.

     node scripts/patch-release-signing.js android/app/build.gradle

   Run after `expo prebuild` (which writes android/ from Expo's template). The template's release build type uses
   signingConfigs.debug, so an unpatched `./gradlew bundleRelease` gives a bundle signed with the public debug key,
   which Play refuses. This adds signingConfigs.release, filled from four environment variables, and points the
   release build type at it:

     OMT_UPLOAD_STORE_FILE      absolute path of the upload keystore (.jks)
     OMT_UPLOAD_STORE_PASSWORD  keystore password
     OMT_UPLOAD_KEY_ALIAS       key alias
     OMT_UPLOAD_KEY_PASSWORD    key password

   Gradle stops with a clear error if a release task runs without them. Used by .github/workflows/android-aab.yml;
   android/ is generated and git-ignored, so nothing here is ever committed. */
const fs = require('fs');

const file = process.argv[2];
if (!file) { console.error('usage: patch-release-signing.js <path to android/app/build.gradle>'); process.exit(2); }
let src = fs.readFileSync(file, 'utf8');
if (src.includes('OMT_UPLOAD_STORE_FILE')) { console.log('patch-release-signing: already patched'); process.exit(0); }

const RELEASE_CONFIG = `
        release {
            def omtEnv = { String name ->
                def v = System.getenv(name)
                if (!v && gradle.startParameter.taskNames.any { it.toLowerCase().contains('release') }) {
                    throw new GradleException("Release signing: environment variable " + name + " is not set. See app/scripts/patch-release-signing.js.")
                }
                return v
            }
            def omtStore = omtEnv('OMT_UPLOAD_STORE_FILE')
            if (omtStore) storeFile file(omtStore)
            storePassword omtEnv('OMT_UPLOAD_STORE_PASSWORD')
            keyAlias omtEnv('OMT_UPLOAD_KEY_ALIAS')
            keyPassword omtEnv('OMT_UPLOAD_KEY_PASSWORD')
        }`;

// 1. Add signingConfigs.release next to the template's debug config.
const sc = src.indexOf('signingConfigs {');
if (sc < 0) throw new Error('patch-release-signing: no "signingConfigs {" block in ' + file);
const scEnd = sc + 'signingConfigs {'.length;
src = src.slice(0, scEnd) + RELEASE_CONFIG + src.slice(scEnd);

// 2. Point buildTypes.release at it.
const bt = src.indexOf('buildTypes {');
if (bt < 0) throw new Error('patch-release-signing: no "buildTypes {" block');
const rel = src.indexOf('release {', bt);
if (rel < 0) throw new Error('patch-release-signing: no release build type');
const DEBUG_LINE = 'signingConfig signingConfigs.debug';
const line = src.indexOf(DEBUG_LINE, rel);
const nextBlockClose = src.indexOf('}', rel);
if (line < 0 || line > nextBlockClose) throw new Error('patch-release-signing: the release build type no longer sets "' + DEBUG_LINE + '"; check the template');
src = src.slice(0, line) + 'signingConfig signingConfigs.release' + src.slice(line + DEBUG_LINE.length);

// 3. Nothing in the release build type may still mention the debug config.
const relBlock = src.slice(src.indexOf('release {', src.indexOf('buildTypes {')), src.indexOf('}', src.indexOf('release {', src.indexOf('buildTypes {'))));
if (relBlock.includes('signingConfigs.debug')) throw new Error('patch-release-signing: release still uses the debug key');

fs.writeFileSync(file, src);
console.log('patch-release-signing: release builds now sign with signingConfigs.release (upload key from the environment)');
