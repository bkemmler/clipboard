#!/bin/bash
# mac-permissions.sh 1.2.0 - checks, repairs and removes the macOS permissions of Clipboard.app
#
# Usage:
#   bash mac-permissions.sh            check only: quarantine, signature, running copy, last log lines
#                                      about the hotkey and direct paste
#   bash mac-permissions.sh --fix      reset the permissions, remove the quarantine, start Clipboard,
#                                      wait while you allow direct paste, restart it and check again
#   bash mac-permissions.sh --remove   quit Clipboard and remove all its permissions
#
# Exit code 0 when all checks pass (--remove: when the reset worked), 1 otherwise. Output goes to the
# console and to ~/Library/Logs/clipboard-permissions.log.
#
# Changelog:
#   1.2.0  2026-12-29  Finds Clipboard in ~/Applications too.
#   1.1.0  2026-12-23  --remove; Clipboard 1.4.0: only direct paste needs a permission, new page names
#                      of macOS 27.
#   1.0.0  2026-12-21  First version.
set -u

app=/Applications/Clipboard.app
if [ -d "$HOME/Applications/Clipboard.app" ]; then app=$HOME/Applications/Clipboard.app; fi  # see install-mac.sh
binary=$app/Contents/MacOS/Clipboard
bundle_id=io.github.bkemmler.clipboard
app_log="$HOME/Library/Application Support/Clipboard/clipboard.log"
own_log="$HOME/Library/Logs/clipboard-permissions.log"
problems=0

mkdir -p "$HOME/Library/Logs"
exec > >(tee -a "$own_log") 2>&1
echo "=== $(date '+%Y-%m-%d %H:%M:%S') mac-permissions.sh 1.2.0 $*"

ok() { echo "OK       $*"; }
info() { echo "INFO     $*"; }
bad() { echo "PROBLEM  $*"; problems=$((problems + 1)); }

check() {
    problems=0
    if [ ! -d "$app" ]; then
        bad "$app not found: open the .dmg and drag Clipboard onto Applications"
        return
    fi
    if xattr "$app" 2>/dev/null | grep -q com.apple.quarantine; then
        bad "download quarantine is set: macOS runs a hidden copy, the permissions do not count (fix: --fix)"
    else
        ok "no download quarantine"
    fi
    local ident
    ident=$(codesign -dv "$app" 2>&1 | grep '^Identifier=' | cut -d= -f2)
    if [ "$ident" = "$bundle_id" ]; then
        ok "signature identifier $ident"
    else
        bad "signature identifier '$ident', expected $bundle_id: reinstall the app from the .dmg"
    fi
    local running
    running=$(ps -axo command | grep -i '[C]lipboard.app/Contents/MacOS/Clipboard')
    if [ -z "$running" ]; then
        info "Clipboard is not running"
    elif [[ "$running" == "$binary"* ]]; then
        ok "Clipboard runs from $app"
    else
        bad "Clipboard runs from another copy: $running (quit it, start the one in Applications)"
    fi
    local last
    last=$(grep 'Global hotkey' "$app_log" 2>/dev/null | tail -n 1)
    case "$last" in
        *unavailable*) bad "the hotkey did not work at the last start: ${last:0:200}" ;;
        *active*)      ok "hotkey active at the last start (${last:0:19})" ;;
        *)             info "no hotkey line in $app_log yet" ;;
    esac
    last=$(grep 'Direct paste' "$app_log" 2>/dev/null | tail -n 1)
    case "$last" in
        *missing*) if [ "${1:-}" = --fix ]; then
                       bad "direct paste is still not allowed (logged ${last:0:19})"
                   else  # optional, so not a problem
                       info "direct paste is off (logged ${last:0:19}): press Cmd+V yourself, or allow it with --fix"
                   fi ;;
        *allowed*) ok "direct paste was allowed when last logged (${last:0:19})" ;;
        *)         info "no direct paste line in $app_log yet (written since Clipboard 1.4.0)" ;;
    esac
}

quit_app() {
    osascript -e 'quit app "Clipboard"' >/dev/null 2>&1
    sleep 2
    pkill -f "$binary" 2>/dev/null  # tray-only apps may ignore the quit event
    sleep 1
}

# Starts the app and waits up to 30 s for its hotkey log line.
start_app() {
    local before=0
    [ -f "$app_log" ] && before=$(wc -l < "$app_log")
    open "$app"
    local i
    for i in $(seq 30); do
        sleep 1
        tail -n +"$((before + 1))" "$app_log" 2>/dev/null | grep -q 'Global hotkey' && return
    done
    info "no hotkey log line after 30 s"
}

fix() {
    if [ ! -d "$app" ]; then
        bad "$app not found: open the .dmg and drag Clipboard onto Applications"
        return
    fi
    echo "Quitting Clipboard ..."
    quit_app
    echo "Resetting the permissions of $bundle_id ..."
    tccutil reset All "$bundle_id"
    echo "Removing the download quarantine ..."
    xattr -dr com.apple.quarantine "$app"
    echo "Starting Clipboard ..."
    start_app
    open "x-apple.systempreferences:com.apple.preference.security?Privacy_Accessibility"
    echo
    echo "In System Settings > Privacy & Security, switch Clipboard on in this list:"
    echo "  macOS 27.3 or later:  System & App Protection Override"
    echo "  macOS 27.0 to 27.2:   Device Control and Data Access"
    echo "  macOS 26 or older:    Accessibility"
    echo "If another page opened: go back to Privacy & Security and choose the one above."
    echo "If it is not listed: add $app with the + button."
    echo "If an old Clipboard entry is listed: remove it with - and add the app again."
    read -r -p "Press Enter when it is switched on ... " _
    echo "Restarting Clipboard ..."
    quit_app
    start_app
}

remove() {
    echo "Quitting Clipboard ..."
    quit_app
    echo "Removing the permissions of $bundle_id ..."
    if ! tccutil reset All "$bundle_id"; then
        bad "tccutil failed (it needs the app in Applications): remove Clipboard by hand, see below"
    fi
    echo "Check System Settings > Privacy & Security and remove a leftover Clipboard with the - button:"
    echo "  System & App Protection Override (macOS 27.3 or later), Device Control and Data Access"
    echo "  (27.0 to 27.2) or Accessibility (26 or older), and Input Monitoring (Clipboard 1.3.0 or older)."
}

case "${1:-}" in
    --fix) fix ;;
    --remove) remove; [ "$problems" -eq 0 ]; exit ;;
    "") ;;
    *) echo "Usage: bash $0 [--fix | --remove]"; exit 2 ;;
esac
check "${1:-}"
if [ "$problems" -eq 0 ]; then
    echo "Result: all checks passed."
else
    echo "Result: $problems problem(s), see above. Log: $own_log"
fi
[ "$problems" -eq 0 ]
