#!/bin/bash
# Build the Falconry Permit Exam web app (repo root, served by GitHub Pages) and the Android APK.
# Usage: build/build.sh <versionCode> <versionName> ["release notes"]
# Needs: python3, java, node/npx. Signing needs KEYSTORE=/path/release.jks and KS_PASS_FILE=/path/to/password-file
# (the key is NOT in this repo; the owner keeps it). Without them, only the web app is built.
set -e
ROOT=$(cd "$(dirname "$0")/.." && pwd); cd "$ROOT"
VC=$1; VN=$2; NOTES=${3:-}; [ -n "$VC" ] && [ -n "$VN" ] || { echo "usage: build/build.sh <versionCode> <versionName> [notes]"; exit 1; }
export VC VN NOTES OUT="$ROOT" ASSET="$ROOT/build/android/assets/index.html"
cp src/index.html index.html
python3 build/transform.py
sed "s/const CACHE = \"[^\"]*\"/const CACHE = \"falconry-v$VC\"/" build/sw.js > sw.js
echo "web app built (version $VN)"
if [ -z "$KEYSTORE" ] || [ -z "$KS_PASS_FILE" ]; then echo "KEYSTORE/KS_PASS_FILE not set: skipping APK"; rm -f "$ASSET"; exit 0; fi
TOOLS=${TOOLS:-$ROOT/.tools}; mkdir -p "$TOOLS"
if [ ! -f "$TOOLS/apktool.jar" ]; then (cd "$TOOLS" && npm pack @postar/apktool-node@0.3.4 >/dev/null && for f in *.tgz; do tar xzf "$f"; mv package "${f%.tgz}"; done && cp postar-apktool-node-0.3.4/lib/apktool.jar postar-apktool-node-0.3.4/lib/apksigner.jar .); fi
sed -i "s/versionCode: '[0-9]*'/versionCode: '$VC'/; s/versionName: '[^']*'/versionName: '$VN'/" build/android/apktool.yml
rm -rf build/android/build
java -jar "$TOOLS/apktool.jar" b build/android -o "$TOOLS/unsigned.apk" 2>&1 | grep -E "Built|rror" || true
python3 build/zipalign.py "$TOOLS/unsigned.apk" "$TOOLS/aligned.apk"
java -jar "$TOOLS/apksigner.jar" sign --ks "$KEYSTORE" --ks-pass "file:$KS_PASS_FILE" --ks-key-alias falconry --out Falconry-Permit-Exam.apk "$TOOLS/aligned.apk"
java -jar "$TOOLS/apksigner.jar" verify --print-certs Falconry-Permit-Exam.apk | grep -i "SHA-256"
rm -rf build/android/build "$ASSET"
echo "APK built: Falconry-Permit-Exam.apk (certificate SHA-256 must be 7c c2 8a 68 ... 14 85)"
