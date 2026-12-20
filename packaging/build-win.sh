#!/usr/bin/env bash
# build-win.sh 1.0.0 - builds Clipboard-<version>-windows.zip (folder Clipboard\ with Clipboard.exe, unsigned).
# Usage: packaging/build-win.sh [OUTPUT_DIR]   (default: dist; run in Git Bash on Windows 11 x64)
# Needs: Python with PyQt6, pynput, cryptography, keyring, the winrt packages for text recognition (see README.md),
#        pyinstaller and pillow (pip; pillow turns the icon into .ico).
# Changelog:
#   1.0.0 2026-12-20  First version: PyInstaller folder build without console window, zipped without version in the
#                     folder name, so an update replaces the folder contents.
set -euo pipefail

root="$(cd "$(dirname "$0")/.." && pwd -W)"  # C:/... form, native Python does not understand /c/...
out="${1:-$root/dist}"
version="$(sed -n 's/^VERSION = "\(.*\)"\r\?$/\1/p' "$root/clipboard.py")"
[ -n "$version" ] || { echo "ERROR: no VERSION line in clipboard.py" >&2; exit 1; }

work="$(cygpath -m "$(mktemp -d)")"
trap 'rm -rf "$work"' EXIT

# The icon is rendered from the SVG with Qt (offscreen), PyInstaller converts the PNG with pillow.
python -c "import sys; from PyQt6.QtGui import QGuiApplication, QIcon; app = QGuiApplication(['x', '-platform', 'offscreen']); \
pixmap = QIcon(sys.argv[1]).pixmap(256, 256); sys.exit(0 if not pixmap.isNull() and pixmap.save(sys.argv[2]) else 1)" \
    "$root/clipboard.svg" "$work/clipboard.png" || { echo "ERROR: rendering the icon failed" >&2; exit 1; }
# pynput picks its backend at run time and the winrt modules are namespace packages, so both are named explicitly.
python -m PyInstaller --noconfirm --windowed --name Clipboard \
    --icon "$work/clipboard.png" --add-data "$root/clipboard.svg;." \
    --collect-submodules keyring.backends --copy-metadata keyring \
    --hidden-import pynput.keyboard._win32 --hidden-import pynput.mouse._win32 --collect-submodules winrt \
    --distpath "$work/dist" --workpath "$work/build" --specpath "$work" "$root/clipboard.py"
[ -f "$work/dist/Clipboard/Clipboard.exe" ] || { echo "ERROR: Clipboard.exe was not built" >&2; exit 1; }

mkdir -p "$out"
rm -f "$out/Clipboard-$version-windows.zip"
# zipfile keeps the folder name: the zip contains Clipboard\Clipboard.exe and Clipboard\_internal\...
python -m zipfile -c "$out/Clipboard-$version-windows.zip" "$work/dist/Clipboard"
echo "Built $out/Clipboard-$version-windows.zip"
