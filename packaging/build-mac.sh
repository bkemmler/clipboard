#!/usr/bin/env bash
# build-mac.sh 1.3.0 - builds Clipboard.app and Clipboard-<version>.dmg on macOS (ad-hoc signed, not notarized).
# Usage: packaging/build-mac.sh [OUTPUT_DIR]   (default: dist)
# Needs: Python with PyQt6, pyobjc-framework-Quartz, pyobjc-framework-Vision, cryptography, keyring, pyinstaller
#        and pillow (pip; pillow turns the icon into .icns).
# Changelog:
#   1.3.0 2026-12-20  Bundles the Vision framework bindings (text recognition in images, P18); clipboard.py imports
#                     them only when used, so they are named explicitly.
#   1.2.0 2026-12-18  Bundles cryptography and keyring (encrypted history); the keyring backends are found
#                     through package metadata, so both are collected explicitly.
#   1.1.0 2026-12-18  Own app icon from clipboard.svg, the SVG is bundled for the tray and window icon.
#   1.0.0 2026-12-17  First version: PyInstaller app with version and bundle id, ad-hoc signature, DMG.
set -euo pipefail

root="$(cd "$(dirname "$0")/.." && pwd)"
out="${1:-$root/dist}"
version="$(sed -n 's/^VERSION = "\(.*\)"$/\1/p' "$root/clipboard.py")"
[ -n "$version" ] || { echo "ERROR: no VERSION line in clipboard.py" >&2; exit 1; }

work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT

# The app icon is rendered from the SVG with Qt (offscreen), PyInstaller converts the PNG with pillow.
python3 -c "import sys; from PyQt6.QtGui import QGuiApplication, QIcon; app = QGuiApplication(['x', '-platform', 'offscreen']); \
pixmap = QIcon(sys.argv[1]).pixmap(1024, 1024); sys.exit(0 if not pixmap.isNull() and pixmap.save(sys.argv[2]) else 1)" \
    "$root/clipboard.svg" "$work/clipboard.png" || { echo "ERROR: rendering the icon failed" >&2; exit 1; }
python3 -m PyInstaller --noconfirm --windowed --name Clipboard \
    --osx-bundle-identifier io.github.bkemmler.clipboard \
    --icon "$work/clipboard.png" --add-data "$root/clipboard.svg:." \
    --collect-submodules keyring.backends --copy-metadata keyring --hidden-import Vision \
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
