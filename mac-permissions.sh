#!/bin/bash
# mac-permissions.sh 1.0.0 - checks and repairs the macOS permissions of Clipboard.app
#
# Usage:
#   bash mac-permissions.sh          check only: quarantine, signature, running copy, last hotkey log line
#   bash mac-permissions.sh --fix    reset the permissions, remove the quarantine, start Clipboard,
#                                    wait while you allow it, restart it and check again
#
# Exit code 0 when all checks pass, 1 otherwise. Output goes to the console and to
# ~/Library/Logs/clipboard-permissions.log.
#
# Changelog:
#   1.0.0  2026-12-21  First version.
set -u

app=/Applications/Clipboard.app
binary=$app/Contents/MacOS/Clipboard
bundle_id=io.github.bkemmler.clipboard
app_log="$HOME/Library/Application Support/Clipboard/clipboard.log"
own_log="$HOME/Library/Logs/clipboard-permissions.log"
problems=0

mkdir -p "$HOME/Library/Logs"
exec > >(tee -a "$own_log") 2>&1
echo "=== $(date '+%Y-%m-%d %H:%M:%S') mac-permissions.sh 1.0.0 $*"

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
        *unavailable*) bad "last start had no permission: ${last:0:120}"
                       info "if you allowed it after that start: quit Clipboard from the menu bar icon and start it again" ;;
        *active*)      ok "hotkey active at the last start (${last:0:19})" ;;
        *)             info "no hotkey line in $app_log yet" ;;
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
    echo "Starting Clipboard: macOS asks for Accessibility and Input Monitoring, allow both."
    start_app
    open "x-apple.systempreferences:com.apple.preference.security?Privacy_Accessibility"
    echo
    echo "In System Settings, switch Clipboard on under Accessibility AND Input Monitoring."
    echo "If it is not listed: add /Applications/Clipboard.app with the + button."
    echo "If an old Clipboard entry is listed twice: remove it with - and add the app again."
    read -r -p "Press Enter when both are switched on ... " _
    echo "Restarting Clipboard ..."
    quit_app
    start_app
}

case "${1:-}" in
    --fix) fix ;;
    "") ;;
    *) echo "Usage: bash $0 [--fix]"; exit 2 ;;
esac
check
if [ "$problems" -eq 0 ]; then
    echo "Result: all checks passed."
else
    echo "Result: $problems problem(s), see above. Log: $own_log"
fi
[ "$problems" -eq 0 ]
