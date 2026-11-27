#!/usr/bin/env bash
# Build NeoTube locally and install it on the Android TV via ADB.
#   neo/scripts/install_tv.sh [tv-ip]     (default: 192.168.178.48 = Xiaomi Mi Box S)
# Needs: ~/Android/Sdk, keystore.properties in repo root (copy from .neo-secrets/).
set -euo pipefail
cd "$(dirname "$0")/../.."
TV="${1:-192.168.178.48}:5555"
export ANDROID_HOME="${ANDROID_HOME:-$HOME/Android/Sdk}"
[ -f keystore.properties ] || cp .neo-secrets/keystore.properties keystore.properties
[ -f local.properties ] || echo "sdk.dir=$ANDROID_HOME" > local.properties
./gradlew --no-daemon -q assembleStstableRelease 2>&1 | grep -v "Multiple substitutions" || true
APK=$(ls smarttubetv/build/outputs/apk/ststable/release/*_armeabi-v7a.apk)
adb connect "$TV" >/dev/null
adb -s "$TV" install -r "$APK"
adb -s "$TV" shell monkey -p org.smarttube.neo -c android.intent.category.LEANBACK_LAUNCHER 1 >/dev/null 2>&1
echo "installed $APK on $TV"
