#!/usr/bin/env bash
# Emulator smoke test for the One-Man Team release build. Called by .github/workflows/android-aab.yml inside
# reactivecircus/android-emulator-runner, with the emulator already booted.
#
#   android-smoke-test.sh <universal.apk> <output dir>
#
# Installs the APK, launches it, waits for the game page inside the WebView, then saves a screenshot, the UI dump
# and logcat to the output dir. Passes when the game's own text ("One-Man" or "Kick off") is found, either in the
# accessibility tree (uiautomator dump) or, if the animated page never lets uiautomator go idle, by OCR of the
# screenshot. Fails if the app process dies or a fatal exception appears in logcat.
set -uo pipefail

APK="$1"
OUT="$2"
PKG=com.ollywoodgames.onemanteam
PATTERN='one-man|kick off|kick-off'
mkdir -p "$OUT"

echo "== Device"
adb shell getprop ro.build.version.release
adb shell getprop ro.build.version.sdk
adb shell dumpsys package com.google.android.webview | grep -m1 versionName || true

echo "== Install"
adb install -r "$APK" || { echo "::error::adb install failed"; exit 1; }
adb shell pm list packages | grep -q "$PKG" || { echo "::error::package not installed"; exit 1; }
adb shell dumpsys package "$PKG" | grep -E 'versionCode|versionName|targetSdk' | head -3

# Keep the screen on and unlocked for the screenshot.
adb shell svc power stayon true || true
adb shell input keyevent 82 || true
adb logcat -c || true

echo "== Launch"
adb shell am start -W -n "$PKG/.MainActivity"

found=""
how=""
for i in $(seq 1 30); do
  sleep 4
  if ! adb shell pidof "$PKG" >/dev/null 2>&1; then
    echo "::error::the app process is not running after $((i * 4)) s"
    break
  fi
  if adb shell uiautomator dump /sdcard/ui.xml >/dev/null 2>&1 && adb pull /sdcard/ui.xml "$OUT/ui.xml" >/dev/null 2>&1; then
    if grep -qiE "$PATTERN" "$OUT/ui.xml"; then found=yes; how="uiautomator dump"; break; fi
  fi
  # From 40 s on, also try OCR of a screenshot (uiautomator cannot always get an idle state on an animated page).
  if [ "$i" -ge 10 ] && command -v tesseract >/dev/null 2>&1; then
    adb exec-out screencap -p > "$OUT/probe.png" 2>/dev/null
    if tesseract "$OUT/probe.png" "$OUT/ocr" >/dev/null 2>&1 && grep -qiE "$PATTERN" "$OUT/ocr.txt"; then
      found=yes; how="OCR of the screenshot"; break
    fi
  fi
done

sleep 2
adb exec-out screencap -p > "$OUT/screenshot.png"
adb logcat -d > "$OUT/logcat.txt" 2>/dev/null || true
rm -f "$OUT/probe.png"
if command -v tesseract >/dev/null 2>&1; then tesseract "$OUT/screenshot.png" "$OUT/ocr" >/dev/null 2>&1 || true; fi

echo "== Text found on screen"
[ -f "$OUT/ui.xml" ] && grep -oE 'text="[^"]+"' "$OUT/ui.xml" | head -20
[ -f "$OUT/ocr.txt" ] && grep -v '^\s*$' "$OUT/ocr.txt" | head -20

echo "== Fatal errors in logcat"
fatal=$(grep -E "FATAL EXCEPTION|AndroidRuntime: Process: $PKG" "$OUT/logcat.txt" || true)
[ -n "$fatal" ] && echo "$fatal"
grep -iE 'chromium.*(error|uncaught)|ReactNativeJS' "$OUT/logcat.txt" | head -20 || true

if [ -n "$fatal" ]; then
  echo "== Crash"
  grep -E " E AndroidRuntime| E ReactNativeJS| F libc | F DEBUG |ReactNoCrashSoftException|SoLoader" "$OUT/logcat.txt" | head -120
  echo "::error::the app crashed (see logcat.txt)"; exit 1
fi
if ! adb shell pidof "$PKG" >/dev/null 2>&1; then echo "::error::the app is not running at the end of the test"; exit 1; fi
if [ -z "$found" ]; then echo "::error::the game's text (One-Man / Kick off) was not found on screen"; exit 1; fi
echo "SMOKE TEST PASSED: game text found by $how"
echo "PASSED ($how)" > "$OUT/result.txt"
