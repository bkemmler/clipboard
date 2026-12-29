#!/bin/bash
# install-mac.sh 1.1.0 - installs or updates Clipboard.app from the latest GitHub release (macOS, Apple Silicon)
#
# Usage:
#   curl -fsSL https://raw.githubusercontent.com/bkemmler/clipboard/main/install-mac.sh | bash
#
# Downloads the latest .dmg, checks the app in it, quits a running Clipboard, replaces the one in Applications and
# starts it. Users without administrator rights get it in the Applications folder of their home folder. If anything fails, the installed version stays. History and settings are not touched. After an update the
# old permission for direct paste is reset, because macOS no longer applies it to the new version.
#
# Exit code 0 when the latest version is installed, 1 otherwise. Output goes to the console and to
# ~/Library/Logs/clipboard-install.log.
#
# Changelog:
#   1.1.0  2026-12-29  Without administrator rights: installs to ~/Applications instead of stopping.
#   1.0.0  2026-12-27  First version.
set -euo pipefail

repo=https://github.com/bkemmler/clipboard
bundle_id=io.github.bkemmler.clipboard
shared=/Applications
apps=$shared
if [ -d "$HOME/Applications/Clipboard.app" ] || [ ! -w "$shared" ]; then apps=$HOME/Applications; fi
app=$apps/Clipboard.app
new=$apps/.Clipboard-new.app  # next to the app, so that the final move is only a rename
old=$apps/.Clipboard-old.app
own_log="$HOME/Library/Logs/clipboard-install.log"
work=

fail() { echo "ERROR: $*. Log: $own_log" >&2; exit 1; }

value() { plutil -extract "$2" raw -o - "$1/Contents/Info.plist" 2>/dev/null || true; }

cleanup() {
    [ -n "$work" ] || return 0
    hdiutil detach "$work/dmg" -quiet 2>/dev/null || hdiutil detach "$work/dmg" -force -quiet 2>/dev/null || true
    if [ ! -d "$app" ] && [ -d "$old" ]; then mv "$old" "$app"; fi  # stopped between the two moves
    rm -rf "$new"
    rm -f "$work/Clipboard.dmg"
    rmdir "$work/dmg" "$work" 2>/dev/null || true
}

main() {  # a function: a download that breaks off must not run half a script
    mkdir -p "$HOME/Library/Logs"
    exec > >(tee -a "$own_log") 2>&1
    echo "=== $(date '+%Y-%m-%d %H:%M:%S') install-mac.sh 1.1.0"
    [ "$(uname -s)" = Darwin ] || fail "this script is for macOS"
    [ "$(sysctl -n hw.optional.arm64 2>/dev/null || true)" = 1 ] || fail "Clipboard needs a Mac with Apple Silicon"
    [ "$(id -u)" != 0 ] || fail "run this without sudo"
    mkdir -p "$apps" || fail "the folder $apps cannot be created"

    local url version installed
    url=$(curl -fsSL -o /dev/null -w '%{url_effective}' "$repo/releases/latest") || fail "GitHub cannot be reached"
    version=${url##*/v}
    [[ "$version" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]] || fail "no release found at $url"
    installed=$(value "$app" CFBundleShortVersionString)
    [ -n "$installed" ] || installed=$(value "$shared/Clipboard.app" CFBundleShortVersionString)
    if [ "$installed" = "$version" ]; then
        echo "Clipboard $version is already installed, nothing to do."
        return
    fi

    work=$(mktemp -d)
    trap cleanup EXIT
    echo "Downloading Clipboard $version ..."
    curl -fL --progress-bar -o "$work/Clipboard.dmg" "$repo/releases/download/v$version/Clipboard-$version.dmg" ||
        fail "the download failed"
    mkdir "$work/dmg"
    hdiutil attach "$work/Clipboard.dmg" -nobrowse -readonly -quiet -mountpoint "$work/dmg" || fail "the .dmg cannot be opened"
    rm -rf "$new"
    ditto "$work/dmg/Clipboard.app" "$new" || fail "copying to $apps failed"
    codesign --verify --deep --strict "$new" || fail "the downloaded app is damaged"
    [ "$(value "$new" CFBundleIdentifier) $(value "$new" CFBundleShortVersionString)" = "$bundle_id $version" ] ||
        fail "the .dmg does not contain Clipboard $version"
    xattr -dr com.apple.quarantine "$new" 2>/dev/null || true  # curl sets none, some terminal programs do

    if pkill -x Clipboard; then
        echo "Quitting the running Clipboard ..."
        local i
        for i in 1 2 3 4 5 6 7 8 9 10; do
            pgrep -x Clipboard >/dev/null || break
            sleep 0.5
        done
        if pgrep -x Clipboard >/dev/null; then fail "Clipboard does not quit, quit it from the menu bar icon"; fi
    fi
    local denied="was refused. Allow your terminal program in System Settings > Privacy & Security > App Management"
    if [ -d "$app" ]; then
        rm -rf "$old"
        mv "$app" "$old" || fail "replacing $app $denied"
    fi
    mv "$new" "$app" || fail "writing $app $denied"
    rm -rf "$old" || echo "The previous version could not be removed: $old"

    if [ -n "$installed" ]; then
        tccutil reset All "$bundle_id" >/dev/null ||
            echo "The old permission could not be reset: remove Clipboard from the list in System Settings by hand."
        echo "Updated from $installed to $version. macOS may ask for:"
        echo "  - the Keychain: enter your login password and click Always Allow"
        echo "  - direct paste: allow it again in the window Clipboard permissions (optional)"
    else
        echo "Installed Clipboard $version. Direct paste is optional, see the window Clipboard permissions."
    fi
    echo "The app is in $apps."
    if [ "$apps" != "$shared" ] && [ -d "$shared/Clipboard.app" ]; then
        echo "IMPORTANT: an older copy is still in $shared, only an administrator can remove it:"
        echo "  - drag it from $shared to the Trash, the Finder asks for an administrator"
        echo "  - if Clipboard starts at login: untick and tick Start at login in its settings, else the old copy starts"
    fi
    open "$app" || fail "Clipboard is installed but did not start, open it from $apps"
}

main "$@"
