#!/usr/bin/env bash
# build-deb.sh 1.4.0 - builds clipboard_<version>_all.deb from clipboard.py (version read from the script).
# Usage: packaging/build-deb.sh [OUTPUT_DIR]   (default: dist)
# Changelog:
#   1.4.0 2026-12-22  Depends on python3-xlib directly (terminal detection, P7); so far it only came with pynput.
#   1.3.0 2026-12-20  Recommends tesseract-ocr with German and English data (text recognition in images, P18).
#   1.2.0 2026-12-18  Depends on python3-cryptography and python3-keyring (encrypted history, key in the keyring).
#   1.1.0 2026-12-18  Own icon (clipboard.svg) for the app and the menu entry, needs Qt's SVG support.
#   1.0.0 2026-12-17  First version: script, launcher, menu entry, license; uses the Debian Python/Qt packages.
set -euo pipefail

root="$(cd "$(dirname "$0")/.." && pwd)"
out="${1:-$root/dist}"
version="$(sed -n 's/^VERSION = "\(.*\)"$/\1/p' "$root/clipboard.py")"
[ -n "$version" ] || { echo "ERROR: no VERSION line in clipboard.py" >&2; exit 1; }

stage="$(mktemp -d)"
trap 'rm -rf "$stage"' EXIT
pkg="$stage/clipboard"

install -D -m 644 "$root/clipboard.py" "$pkg/usr/share/clipboard/clipboard.py"
install -D -m 644 "$root/clipboard.svg" "$pkg/usr/share/clipboard/clipboard.svg"
install -D -m 644 "$root/clipboard.svg" "$pkg/usr/share/icons/hicolor/scalable/apps/clipboard.svg"
install -D -m 755 "$root/packaging/clipboard.sh" "$pkg/usr/bin/clipboard"
install -D -m 644 "$root/packaging/clipboard.desktop" "$pkg/usr/share/applications/clipboard.desktop"
install -D -m 644 "$root/LICENSE" "$pkg/usr/share/doc/clipboard/copyright"
mkdir -p "$pkg/DEBIAN"
cat > "$pkg/DEBIAN/control" <<EOF
Package: clipboard
Version: $version
Architecture: all
Section: utils
Priority: optional
Depends: python3 (>= 3.9), python3-pyqt6, python3-pynput, python3-xlib, python3-cryptography, python3-keyring, libxcb-cursor0, qt6-svg-plugins
Recommends: tesseract-ocr, tesseract-ocr-deu, tesseract-ocr-eng
Maintainer: bkemmler <bkemmler@users.noreply.github.com>
Homepage: https://github.com/bkemmler/clipboard
Description: Clipboard history with a global hotkey
 Records everything copied to the clipboard (text, images, files, all formats)
 and pastes an older entry into the current application via a hotkey (X11).
EOF

mkdir -p "$out"
dpkg-deb --root-owner-group --build "$pkg" "$out/clipboard_${version}_all.deb"
echo "Built $out/clipboard_${version}_all.deb"
