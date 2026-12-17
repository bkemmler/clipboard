#!/usr/bin/env bash
# build-mac.sh 1.0.0 - builds Clipboard.app and Clipboard-<version>.dmg on macOS (ad-hoc signed, not notarized).
# Usage: packaging/build-mac.sh [OUTPUT_DIR]   (default: dist)
# Needs: Python with PyQt6, pyobjc-framework-Quartz and pyinstaller (pip).
# Changelog:
#   1.0.0 2026-12-17  First version: PyInstaller app with version and bundle id, ad-hoc signature, DMG.
set -euo pipefail

root="$(cd "$(dirname "$0")/.." && pwd)"
out="${1:-$root/dist}"
version="$(sed -n 's/^VERSION = "\(.*\)"$/\1/p' "$root/clipboard.py")"
[ -n "$version" ] || { echo "ERROR: no VERSION line in clipboard.py" >&2; exit 1; }

work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT

python3 -m PyInstaller --noconfirm --windowed --name Clipboard \
    --osx-bundle-identifier io.github.bkemmler.clipboard \
    --distpath "$work/dist" --workpath "$work/build" --specpath "$work" "$root/clipboard.py"
app="$work/dist/Clipboard.app"
plutil -replace CFBundleShortVersionString -string "$version" "$app/Contents/Info.plist"
plutil -replace CFBundleVersion -string "$version" "$app/Contents/Info.plist"
# shortcut: ad-hoc signature, macOS warns on first start and asks for the permissions again after
# each update; sign with a Developer ID and notarize once there is an Apple developer account.
codesign --force --deep --sign - "$app"
codesign --verify --deep --strict "$app"

mkdir -p "$work/dmg" "$out"
cp -R "$app" "$work/dmg/"
ln -s /Applications "$work/dmg/Applications"
hdiutil create -volname Clipboard -srcfolder "$work/dmg" -format UDZO -ov "$out/Clipboard-$version.dmg"
echo "Built $out/Clipboard-$version.dmg"
