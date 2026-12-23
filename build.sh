#!/usr/bin/env bash
set -euo pipefail

PROJECT_DIR="$(cd "$(dirname "$0")" && pwd)"
BUILD_TOOLS="${ANDROID_HOME:-/opt/android-sdk}/build-tools/35.0.0"
PLATFORM_JAR="${ANDROID_HOME:-/opt/android-sdk}/platforms/android-35/android.jar"
OUT_APK="$PROJECT_DIR/build/PrismGrid.apk"
KEYSTORE="${KEYSTORE:-$PROJECT_DIR/prismgrid.jks}"
KEY_ALIAS="${KEY_ALIAS:-prismgrid}"
KS_PASS="${KS_PASS:?Set KS_PASS environment variable to sign the APK}"

cd "$PROJECT_DIR"
rm -rf build/gen build/obj build/res.zip build/unsigned.apk build/aligned.apk "$OUT_APK"
mkdir -p build/gen build/obj assets

if [ ! -f res/mipmap-xxxhdpi/ic_launcher.png ]; then
  python3 gen_icons.py
fi

"$BUILD_TOOLS/aapt2" compile --dir res -o build/res.zip

"$BUILD_TOOLS/aapt2" link \
  -I "$PLATFORM_JAR" \
  --manifest AndroidManifest.xml \
  --java build/gen \
  -A assets \
  -o build/unsigned.apk \
  --auto-add-overlay \
  build/res.zip

find src build/gen -name '*.java' > build/sources.txt
javac -source 11 -target 11 \
  -classpath "$PLATFORM_JAR" \
  -d build/obj \
  @build/sources.txt

CLASS_FILES=$(find build/obj -name '*.class')
"$BUILD_TOOLS/d8" \
  --release \
  --min-api 23 \
  --lib "$PLATFORM_JAR" \
  --output build \
  $CLASS_FILES

(cd build && zip -q -u unsigned.apk classes.dex)

"$BUILD_TOOLS/zipalign" -f -p 4 build/unsigned.apk build/aligned.apk

if [ ! -f "$KEYSTORE" ]; then
  keytool -genkeypair -noprompt \
    -keystore "$KEYSTORE" \
    -storetype PKCS12 \
    -storepass "$KS_PASS" \
    -keypass "$KS_PASS" \
    -alias "$KEY_ALIAS" \
    -keyalg RSA \
    -keysize 2048 \
    -validity 10000 \
    -dname "CN=Prism Grid, O=PrismGrid, C=US"
fi

"$BUILD_TOOLS/apksigner" sign \
  --ks "$KEYSTORE" \
  --ks-pass "pass:$KS_PASS" \
  --key-pass "pass:$KS_PASS" \
  --ks-key-alias "$KEY_ALIAS" \
  --v1-signing-enabled true \
  --v2-signing-enabled true \
  --v3-signing-enabled true \
  --out "$OUT_APK" \
  build/aligned.apk

echo "=== BUILD SUCCESS: $OUT_APK ==="
