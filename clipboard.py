#!/usr/bin/env python3
"""Clipboard - clipboard history with global hotkey (Linux/X11, macOS, Windows 11).

Version: 1.8.0
Changelog:
  1.9.0  2026-12-27  Pinned entries stand out: yellow tint and a yellow star (H3, P12). macOS: install-mac.sh installs and
                     updates the app with one command (O10).
  1.8.0  2026-12-23  Second hotkey "Paste without formatting" (P26, off until set in the settings): pastes the current
                     clipboard as plain text without opening the picker. The search takes several words, each must occur,
                     in any order, in the name or the text (P2). Snippets: choice lists {input:Name=One|Two} (P24) and
                     dates like {date+14} or {date:DD.MM.YYYY} (P15). Pause for 15 minutes or 1 hour (S2).
  1.7.0  2026-12-23  Export and import of snippets as text files (P25): "Export snippets..." in the context menu, "Export
                     all..." and "Import..." in the settings. One .txt per snippet, the file name is the name; an
                     import only adds. Fix: a new snippet no longer pushes the oldest entry out of a full history.
  1.6.0  2026-12-23  Several entries at once: Ctrl/Cmd+click, Shift+click and Shift+Up/Down mark them, Enter pastes them
                     in the order of selection, one per line; files become one file list (P22). Ctrl/Cmd+Z brings
                     deleted entries back until the picker closes, from memory only (P23). Snippets ask for
                     {input:Name} and {input:Name=Default} when pasted (P24).
  1.5.0  2026-12-23  The settings dialog records the hotkey: click the field and press the keys, "Reset to default"
                     brings the standard one back; now on macOS too (P1, O1). Ctrl/Cmd+C, X and V are refused, F1 to
                     F12 work without a modifier. Linux: hotkeys with Shift and a digit or sign, or with Alt and
                     Shift, no longer get stuck or depend on the order of the keys. Linux and Windows: the hotkey no
                     longer fires with further modifiers held (F4 is not Alt+F4).
  1.4.0  2026-12-23  macOS: the hotkey is registered with the system (RegisterEventHotKey) instead of reading the
                     keyboard, so it needs no permission; Input Monitoring is no longer used. Only direct paste needs
                     one, which macOS 27.3 moved to "System & App Protection Override": the permission window names
                     the right list and can be switched off at start (O9).
  1.3.0  2026-12-22  Linux terminals get Ctrl+Shift+V instead of Ctrl+V, recognized by their window class (P7).
                     "Paste transformed" in the context menu: upper/lower case, trim, join lines, format and minify
                     JSON (P19). "Open" (Ctrl/Cmd+O) for a web or mail link or a single file, "Show in folder";
                     programs and scripts are never opened (P20). "Save image as..." (Ctrl/Cmd+S) as PNG (P21).
                     macOS: a window at start lists missing permissions with buttons to the settings pages and
                     turns the hotkey on once they are allowed; tray menu "Permissions..." (O9).
  1.2.0  2026-12-20  Windows 11 (W1): hotkey Win+Alt+V and paste via pynput, the picker takes the focus from the
                     front app, start at login via HKCU\\...\\Run, single instance via a named pipe, text
                     recognition with the built-in Windows OCR in the user's language (German or English),
                     content with CanIncludeInClipboardHistory=0 is skipped like password-manager content (S1),
                     process-bound Windows formats (OLE data, Preferred DropEffect) are not stored, file paths
                     are shown with native separators.
  1.1.0  2026-12-20  Text recognition (P18): Ctrl/Cmd+E or "Recognize text and paste..." on an image entry reads
                     its German and English text (tesseract on Linux, Apple Vision on macOS) in the background and
                     opens it in the "Edit and paste" dialog. Nothing is written to disk or stored, the log gets
                     the duration only; a missing tesseract shows the install command.
  1.0.0  2026-12-19  Settings "Skip passwords from password managers" (S1, on by default) and "Open at: mouse
                     pointer / last position" (P1; position and size are kept, off-screen falls back to the
                     pointer). Placeholders {date}, {time} and {clipboard} in snippets, filled in when pasted
                     (P15; a password in {clipboard} stays out of the history). Filter tabs All / Pinned / Snippets / Images in the picker, Ctrl+Tab for the
                     next (P16). "Edit and paste..." (Ctrl/Cmd+E) edits the text once and pastes it as plain
                     text, the entry stays unchanged (P17, was wish W6).
  0.18.0 2026-12-19  Fix: a click on the title bar (to move the window) closed the picker on X11 (Cinnamon); losing
                     the focus closes it only with the pointer outside the window frame.
  0.17.0 2026-12-19  Clear the search (P14): ✕ button in the search field; Esc first empties the search, then
                     closes the picker.
  0.16.0 2026-12-18  Snippets (P13): "New snippet..." (tray, context menu, Ctrl/Cmd+N) stores typed plain
                     text as a pinned entry with its own icon; "Edit snippet..." changes it. The same text
                     as an existing entry turns that entry into the snippet (plain text only). New column
                     "snippet".
  0.15.0 2026-12-18  Encrypted history (S6): content, names, labels, thumbnails and formats are stored
                     with AES-GCM, the duplicate check uses HMAC-SHA256; the key lives in the system
                     keyring (Secret Service, macOS Keychain). Older databases are encrypted once on
                     start. Without the keyring nothing is recorded until it is available; a database
                     the key does not fit is moved aside and a new history is started.
  0.14.0 2026-12-18  Modern look: two-line rows (bold name or first line, grey snippet, image size or
                     file paths; thumbnail or type icon; time, star and Alt+1..9 on the right),
                     rounded style, follows the system light/dark setting and accent colour, own
                     icon (clipboard.svg) for window, tray, Debian menu and macOS app. The rename
                     editor starts with the shown title.
  0.13.0 2026-12-17  Rename entries: F2 or "Rename..." in the context menu edits the name in the row
                     (Enter saves, Esc cancels, empty name shows the preview again). The name is shown
                     in bold, found by the search, kept on re-copy and never changes what is pasted.
                     New database column "name", older databases are upgraded.
  0.12.0 2026-12-17  Packages: start at login also works from the macOS app (PyInstaller), which is
                     its own executable. Debian package and macOS app are built by GitHub Actions.
  0.11.0 2026-12-17  Review fixes M3: a non-numeric value in settings.ini falls back to the default
                     instead of stopping the app, picker opens faster (uniform row sizes, O6),
                     autostart Exec line escaped and keeps --db, instance socket in the private
                     runtime folder instead of /tmp, hotkey without modifier rejected, hotkey
                     fallback message tells when no hotkey is active.
  0.10.0 2026-12-17  Milestone 3: settings dialog in the tray (history size, size limit per entry,
                     hotkey, start at login), autostart entry created/removed by the app, single
                     instance (a second start opens the running window), log rotation (1 MB x 4).
  0.9.0  2026-12-17  Review fixes M2: unhandled errors are logged instead of aborting, context
                     menu survives a list rebuild, picker re-checks missing files on every open,
                     Delete after select-all edits the search, re-copy adds new formats (HTML),
                     selection kept on clipboard changes, text+image entries preview the text,
                     file existence checked once per popup.
  0.8.0  2026-12-17  Milestone 2: keyboard picker (arrows, Enter, Shift+Enter plain text, Alt+1..9,
                     Delete, Ctrl/Cmd+P pin), preview pane, pinned block, type icon and time per
                     line, missing files marked and not pasted, pause (persistent, tray icon),
                     clear history, history size setting (100-500), hint when direct paste is off,
                     click outside closes. Re-copy keeps the stored formats (order by time).
  0.7.0  2026-12-17  Review fixes: 20 MB limit per entry incl. generated PNG (skip + log line),
                     whitespace-only text ignored, single click no longer restores (broke
                     double-click), secure_delete, folder 700 / database 600 enforced, LIKE
                     wildcards escaped, formats index; macOS tap: no autorepeat, errors caught.
  0.6.0  2026-12-17  macOS: without permission, ask the system for Input Monitoring and
                     Accessibility so the right program appears in System Settings.
  0.5.0  2026-12-17  macOS: hotkey via CGEventTap that swallows Cmd+Shift+V (apps used it too);
                     missing Accessibility permission now means "hotkey unavailable".
  0.4.0  2026-12-17  macOS: hotkey via NSEvent monitor and paste via CGEvent on the main
                     thread instead of pynput (pynput segfaulted). Linux keeps pynput.
  0.3.0  2026-12-17  Ignore QT_PLUGIN_PATH / QT_QPA_PLATFORM_PLUGIN_PATH: plugins of another
                     Qt (e.g. a PySide6 app) crashed PyQt6 on macOS.
  0.2.0  2026-12-17  Milestone 1 spike: renamed from ClipHistory, global hotkey opens the
                     window at the mouse pointer, Enter pastes into the previous app (pynput).
  0.1.0  2026-12-17  First prototype: capture all clipboard formats, keep the
                     last 500 entries, list with search, click to restore.

Usage:
  python3 clipboard.py [--db PATH] [--selftest]

Requires: Python 3.9+, PyQt6, cryptography, keyring, pynput (Linux, Windows) or pyobjc (macOS), winrt packages
(Windows text recognition). See README.md.
"""
import argparse
import contextlib
import datetime
import hashlib
import hmac
import json
import logging
import logging.handlers
import math
import os
import plistlib
import re
import sqlite3
import subprocess
import sys
import tempfile
import threading
import time
import unicodedata

import keyring
from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from PyQt6.QtCore import (QBuffer, QByteArray, QDir, QEvent, QIODevice, QItemSelectionModel, QMimeData, QMimeDatabase,
                          QPoint, QPointF, QRect, QSaveFile, QSettings, QSignalBlocker, QSize, QStandardPaths, Qt, QTimer, QUrl, pyqtSignal)
from PyQt6.QtGui import (QColor, QCursor, QDesktopServices, QFocusEvent, QFont, QFontMetrics, QIcon, QImage, QKeyEvent,
                         QKeySequence, QPainter, QPalette, QPixmap, QPolygonF, QShortcut)
from PyQt6.QtNetwork import QLocalServer, QLocalSocket
from PyQt6.QtWidgets import (QAbstractItemView, QApplication, QCheckBox, QComboBox, QDialog, QDialogButtonBox,
                             QFileDialog, QFormLayout, QHBoxLayout, QLabel, QLineEdit, QListWidget, QListWidgetItem, QMenu, QMessageBox,
                             QPlainTextEdit, QPushButton, QSpinBox, QSplitter, QStackedWidget, QStyle,
                             QStyledItemDelegate, QStyleOptionViewItem, QSystemTrayIcon, QTabBar, QToolButton,
                             QVBoxLayout, QWidget)

VERSION = "1.9.0"
MAX_ITEMS = 500  # H1: default and upper end of the "history_size" setting (100-500)
# C9: larger entries (all formats together) are skipped with one log line; setting "max_entry_mb" (1-200)
MAX_ENTRY_MB = 20
MAX_ENTRY_BYTES = MAX_ENTRY_MB * 1024 * 1024
# Password managers set these formats so that histories do not record the copy.
SECRET_MARKERS = ("x-kde-passwordManagerHint", "ConcealedType",
                  "ExcludeClipboardContentFromMonitorProcessing", "Clipboard Viewer Ignore")
OPT_OUT = "CanIncludeInClipboardHistory"  # Windows: counts as secret only with the value 0 (a 4-byte DWORD)
# Windows formats bound to the source process or the copy action: stale or harmful when pasted later
# (Preferred DropEffect would turn a restored Explorer "cut" into a move). Other registered formats stay (C5).
WIN_TRANSIENT = ("Ole Private Data", "Object Descriptor", "Link Source", "Link Source Descriptor", "DataObject",
                 "Embed Source", "Preferred DropEffect", OPT_OUT)
MAC = sys.platform == "darwin"
WIN = sys.platform == "win32"
# Default hotkey in pynput syntax (<cmd> = Super/Windows key), see hotkey_text() for the display. macOS registers the
# key code stored next to it. Windows: Win+V is the system's own history, Ctrl+Shift+V and Ctrl+Alt+V are taken by Office.
HOTKEY = "<cmd>+<shift>+v" if MAC else "<cmd>+<alt>+v" if WIN else "<cmd>+v"
# P1: modifiers in the order of the display, with their Carbon flag (macOS) and the name users know
MODIFIERS = {"<cmd>": (0x100, "Cmd" if MAC else "Win" if WIN else "Super"), "<ctrl>": (0x1000, "Control" if MAC else "Ctrl"),
             "<alt>": (0x800, "Option" if MAC else "Alt"), "<shift>": (0x200, "Shift")}
# Copy and paste keys; Clipboard sends the paste ones itself, as a hotkey they would open its window again. Windows: many
# apps paste with Ctrl+Shift+V and get the key too, the text would arrive twice
RESERVED = {("<cmd>" if MAC else "<ctrl>") + "+" + key for key in "cxv"} | (
    set() if MAC else {"<ctrl>+<shift>+v"} if WIN else {"<ctrl>+<shift>+c", "<ctrl>+<shift>+v"})
# shortcut: fixed wait for the previous app to regain focus, make it a setting if slow machines miss pastes
PASTE_DELAY_MS = 150
# shortcut: key code 9 is the V key on QWERTY/QWERTZ, map it via the layout for Dvorak & co.
MAC_KEY_V = 9
MAX_NAME = 100  # characters of an entry name (rename)
PASTE_HINT = ("Direct paste is off: the entry goes to the clipboard, press Cmd+V. To turn it on: "
              "tray menu > Permissions..." if MAC else
              "Direct paste is off (see clipboard.log): the entry goes to the clipboard, press Ctrl+V.")
ITEM_COLUMNS = "id, ts, hash, text, thumb, label, pinned, name, snippet"  # P23: what undo_delete() writes back
NOT_TOGETHER = "Images cannot be pasted together with other entries, nor files together with text."  # P22
# P15, P24: what a snippet may contain, e.g. {date+14:DD.MM.YYYY} or {input:Name=Default}. A date format with other
# letters (MMMM, hh) is no placeholder, so the typo stays visible in the pasted text.
PLACEHOLDER = re.compile(
    r"\{(?:(?P<word>time|clipboard)"
    r"|(?P<date>date)(?P<days>[+-][0-9]{1,5})?(?::(?=[^{}]*[YMD])(?P<format>(?:YYYY(?!Y)|(?<!Y)YY(?!Y)|(?<!M)MM(?!M)"
    r"|(?<!D)DD(?!D)|(?![{}\r\n])[\W\d_])+))?"
    r"|input:[ \t]*(?P<name>[^{}=\s][^{}=\r\n]*)(?:=(?P<default>[^{}\r\n]*))?)\}")
# P25: what a file name must not contain on any of the systems, written as %XX: forbidden characters, a % that looks like
# such a code, a leading dot (hidden file) and the first letter of a Windows device name
NOT_IN_FILE_NAMES = re.compile(r'[\x00-\x1f\x7f<>:"/\\|?*]|%(?=[0-7][0-9A-F])|^\.|'
                               r'^(?=(?:con|prn|aux|nul|(?:com|lpt)[0-9¹²³]) *(?:\.|$)).', re.IGNORECASE)
# P16: filter tabs of the picker and their SQL condition (Pinned includes snippets, Images includes text+image)
FILTERS = (("All", "1"), ("Pinned", "(pinned=1 OR snippet=1)"), ("Snippets", "snippet=1"), ("Images", "thumb IS NOT NULL"))
# P7: window classes (lower case) of Linux terminals that paste with Ctrl+Shift+V. Not xterm, urxvt and st: they do not
# know it. shortcut: fixed list, make it a setting if users miss their terminal
TERMINALS = frozenset((
    "alacritty", "com.mitchellh.ghostty", "com.raggesilver.blackbox", "cool-retro-term", "deepin-terminal",
    "gnome-terminal", "gnome-terminal-server", "guake", "kgx", "kitty", "konsole", "lxterminal", "mate-terminal",
    "org.gnome.console", "org.gnome.ptyxis", "org.wezfurlong.wezterm", "ptyxis", "qterminal", "terminator", "tilda",
    "tilix", "xfce4-terminal", "yakuake"))
# P20: files that run code when opened are only shown in their folder
PROGRAMS = frozenset((
    # Windows
    "appinstaller", "application", "appref-ms", "appx", "appxbundle", "bat", "chm", "cmd", "com", "cpl", "diagcab",
    "exe", "gadget", "hta", "inf", "js", "jse", "library-ms", "lnk", "msc", "msi", "msix", "msixbundle", "msp", "mst",
    "pif", "ps1", "psm1", "rdp", "reg", "scf", "scr", "search-ms", "searchconnector-ms", "settingcontent-ms", "url",
    "vb", "vbe", "vbs", "website", "ws", "wsf", "wsh", "xbap", "xll",
    # macOS
    "action", "afploc", "app", "applescript", "command", "fileloc", "ftploc", "inetloc", "mobileconfig", "mpkg", "pkg",
    "prefpane", "saver", "scpt", "scptd", "terminal", "tool", "webloc", "workflow",
    # Linux and scripts everywhere
    "appimage", "bash", "bin", "csh", "deb", "desktop", "fish", "flatpakref", "jar", "jnlp", "ksh", "php", "pl", "py",
    "pyc", "pyw", "pyz", "pyzw", "rb", "rpm", "run", "sh", "snap", "tcsh", "zsh"))
BUNDLES = frozenset(("action", "app", "mpkg", "pkg", "prefpane", "saver", "scptd", "workflow"))  # macOS: folders that run
OCR_TIMEOUT = 30  # P18: seconds until text recognition is given up
OCR_MISSING = ("Text recognition needs pyobjc-framework-Vision: pip install pyobjc-framework-Vision" if MAC else
               "Text recognition needs German or English in Windows: Settings > Time & language > Language & region "
               "> Add a language" if WIN else
               "Text recognition needs tesseract: sudo apt install tesseract-ocr tesseract-ocr-deu tesseract-ocr-eng")
ID = Qt.ItemDataRole.UserRole
SNIPPET, STAMP, BADGE = (Qt.ItemDataRole(Qt.ItemDataRole.UserRole + n) for n in (1, 2, 3))  # P12 row parts
STAR = QColor(245, 180, 0)  # H3: the star of pinned entries, readable on light, dark and selected rows
# Its shape around (0, 0), 14 pixels wide; as the character ★ it would depend on the fonts of the system
STAR_SHAPE = QPolygonF([QPointF(r * math.sin(n * math.pi / 5), -r * math.cos(n * math.pi / 5))
                        for n, r in enumerate((7, 3) * 5)])
ICON_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "clipboard.svg")
STYLE = """
QLineEdit#search { padding: 6px 10px; border: 1px solid palette(mid); border-radius: 8px; background: palette(base); }
QLineEdit#search:focus { border-color: palette(highlight); }
QListWidget, QPlainTextEdit, QStackedWidget > QLabel { border: 1px solid palette(midlight); border-radius: 8px;
    background: palette(base); }
QListWidget::item { border-radius: 6px; }
QListWidget::item:selected { background: palette(highlight); }
QSplitter::handle { width: 8px; background: transparent; }
"""

log = logging.getLogger("clipboard")


def ns_app():
    """The macOS NSApplication (pyobjc), or None elsewhere."""
    if not MAC:
        return None
    try:
        from AppKit import NSApplication
        return NSApplication.sharedApplication()
    except ImportError:
        return None


def force_foreground(hwnd):
    """Windows: only the app that got the last input may take the focus, and the hotkey arrives through a keyboard
    hook. Sharing the input state of the front window for the call lets the picker take it (else it only flashes)."""
    import ctypes
    from ctypes import wintypes
    user32, kernel32 = ctypes.windll.user32, ctypes.windll.kernel32
    user32.GetForegroundWindow.restype = wintypes.HWND
    user32.GetWindowThreadProcessId.argtypes = (wintypes.HWND, ctypes.c_void_p)
    user32.SetForegroundWindow.argtypes = (wintypes.HWND,)
    front = user32.GetWindowThreadProcessId(user32.GetForegroundWindow(), None)
    me = kernel32.GetCurrentThreadId()
    attached = front not in (0, me) and user32.AttachThreadInput(me, front, True)
    user32.SetForegroundWindow(hwnd)
    if attached:
        user32.AttachThreadInput(me, front, False)


def marked_secret(md):
    """S1: a password manager or (Windows) the copying app asks histories not to record this content."""
    return any(marker in name for name in md.formats() for marker in SECRET_MARKERS) or any(
        OPT_OUT in name and bytes(md.data(name))[:4] == bytes(4) for name in md.formats())


def secret_marks(md):
    """S1: the password-manager formats of this content (name -> data), to keep them on text made from it."""
    return {name: md.data(name) for name in (md.formats() if md else ())
            if any(marker in name for marker in SECRET_MARKERS + (OPT_OUT,))}


class WrongKey(Exception):
    """The history was encrypted with another key (keyring reset, database copied from another machine)."""


def is_encrypted(path):
    """True if `path` holds a history of 0.15.0 or newer (it has the key check row)."""
    if not os.path.exists(path):
        return False
    db = sqlite3.connect(path)
    try:
        return db.execute("SELECT 1 FROM meta WHERE name='check'").fetchone() is not None
    except sqlite3.Error:  # no meta table: older or damaged database
        return False
    finally:
        db.close()


def history_key(create):
    """S6: the 64-byte history key (32 AES-GCM + 32 HMAC) from the system keyring. Created only if `create`:
    when an encrypted history exists, a missing key means another keyring or collection answered, and a new key
    would make the app move the good history aside."""
    backend = keyring.get_keyring()
    if backend.priority < 1:  # "fail" when there is none, keyrings.alt would keep the key as a plain file
        raise RuntimeError(f"no secure system keyring available ({type(backend).__module__})")
    stored = keyring.get_password("Clipboard", "history key")
    if stored is None:
        if not create:
            raise RuntimeError("the key of the encrypted history is missing from the system keyring")
        stored = os.urandom(64).hex()
        keyring.set_password("Clipboard", "history key", stored)
    return bytes.fromhex(stored)


def open_db(path, key):
    """Opens the history. S6: SQL functions enc() (text or bytes -> blob), dec() (-> bytes), dect() (-> text) and
    mac() (keyed duplicate hash) en- and decrypt with `key`; a database of 0.14.0 or older is encrypted once.
    Raises WrongKey if the database was encrypted with another key."""
    aes, mac_key = AESGCM(key[:32]), key[32:]

    def enc(value):
        if value is None:
            return None
        nonce = os.urandom(12)
        return nonce + aes.encrypt(nonce, value.encode() if isinstance(value, str) else bytes(value), None)

    def dec(value):
        return None if value is None else aes.decrypt(value[:12], value[12:], None)

    def sql_dec(value):
        try:
            return dec(value)
        except (InvalidTag, TypeError):  # e.g. a plain row written by 0.14.0 after a downgrade: show it empty
            log.warning("An entry could not be decrypted and is shown empty")
            return None

    db = sqlite3.connect(path)
    db.create_function("enc", 1, enc)
    db.create_function("dec", 1, sql_dec, deterministic=True)
    db.create_function("dect", 1, lambda value: None if (data := sql_dec(value)) is None else
                       data.decode(errors="replace"), deterministic=True)
    db.create_function("mac", 1, lambda value: None if value is None else
                       hmac.new(mac_key, value.encode(), "sha256").hexdigest(), deterministic=True)
    db.execute("PRAGMA foreign_keys=ON")
    db.execute("PRAGMA secure_delete=ON")  # S4: deleted entries are overwritten in the file, not just unlinked
    db.executescript("""
        CREATE TABLE IF NOT EXISTS items(
            id INTEGER PRIMARY KEY AUTOINCREMENT, ts REAL, hash TEXT UNIQUE,
            text TEXT, thumb BLOB, label TEXT, pinned INTEGER NOT NULL DEFAULT 0, name TEXT,
            snippet INTEGER NOT NULL DEFAULT 0);
        CREATE TABLE IF NOT EXISTS formats(
            item_id INTEGER REFERENCES items(id) ON DELETE CASCADE, mime TEXT, data BLOB);
        CREATE INDEX IF NOT EXISTS formats_item ON formats(item_id);
        CREATE TABLE IF NOT EXISTS meta(name TEXT PRIMARY KEY, value BLOB);
    """)
    columns = [row[1] for row in db.execute("PRAGMA table_info(items)")]
    if "pinned" not in columns:  # database of 0.7.0 or older
        db.execute("ALTER TABLE items ADD COLUMN pinned INTEGER NOT NULL DEFAULT 0")
    if "name" not in columns:  # database of 0.12.0 or older; NULL = no name, the label is shown
        db.execute("ALTER TABLE items ADD COLUMN name TEXT")
    if "snippet" not in columns:  # database of 0.15.0 or older; 1 = typed in the snippet dialog (P13)
        db.execute("ALTER TABLE items ADD COLUMN snippet INTEGER NOT NULL DEFAULT 0")
    check = db.execute("SELECT value FROM meta WHERE name='check'").fetchone()
    if check:
        try:
            dec(check[0])
        except InvalidTag:
            db.close()
            raise WrongKey(path) from None
        return db
    # New database, or one of 0.14.0 or older: encrypt all content in one transaction (a crash keeps it plain)
    with db:
        plain = db.execute("UPDATE items SET hash=mac(hash), text=enc(text), thumb=enc(thumb), label=enc(label), "
                           "name=enc(name)").rowcount
        db.execute("UPDATE formats SET data=enc(data)")
        db.execute("INSERT INTO meta VALUES('check', enc('clipboard'))")
    if plain:
        db.execute("VACUUM")  # rebuilds the file, so no page with the old plain text is left in it
        log.info("History encrypted: %d entries", plain)
    return db


def png_bytes(img):
    ba = QByteArray()
    buf = QBuffer(ba)
    buf.open(QIODevice.OpenModeFlag.WriteOnly)
    img.save(buf, "PNG")
    return bytes(ba)


def local_paths(uri_list):
    """Local file paths of a text/uri-list; other URLs (http, smb) are left out."""
    uris = bytes(uri_list).decode("utf-8", "replace").split()
    # Native separators: toLocalFile() gives C:/... on Windows, shown as C:\... like Explorer does
    return [QDir.toNativeSeparators(path) for path in (QUrl(u).toLocalFile() for u in uris if not u.startswith("#")) if path]


NEWEST = "max(?, coalesce((SELECT max(ts) FROM items), 0) + 1e-6)"  # SQL: strictly newest, even on clock ties


def keyed_hash(db, seen):
    """The keyed hash (S6) of the content of a "seen" token, see save()."""
    return str(db.execute("SELECT mac(?)", (seen.partition("|")[0],)).fetchone()[0])


def save(db, md, last=None, store=True, max_items=MAX_ITEMS, max_bytes=MAX_ENTRY_BYTES, skip_secrets=True,
         paused_hash=""):
    """Store one clipboard content. Returns a "seen" token (hash + format names) for `last`, or None.

    store=False only computes the token (pause: the content counts as seen, nothing is written).
    paused_hash: S2, keyed hash of content from a pause, it is not stored later either.
    skip_secrets: S1, content a password manager marks as secret is not stored (setting "skip_secrets")."""
    if md is None:  # empty clipboard
        return None
    names = md.formats()
    if skip_secrets and marked_secret(md):
        if last != "secret":  # once per copy, macOS polls the clipboard twice a second
            log.info("Skipped content marked as secret by a password manager")  # O4: never the content
        return "secret"
    has_text = md.hasText()
    text = md.text() if has_text else None
    if text is not None and not text.strip():
        text = None  # C7: whitespace only counts as empty
    formats = {}
    for name in names:
        # No "/" = X11 housekeeping target. x-qt-image is Qt-internal, text is kept in its own column.
        if "/" not in name or name == "application/x-qt-image" or (has_text and name.startswith("text/plain")):
            continue
        if any(name.endswith(f'value="{t}"') for t in WIN_TRANSIENT):
            continue
        data = bytes(md.data(name))
        if data:
            formats[name] = data
    img = md.imageData() if md.hasImage() else None
    if not isinstance(img, QImage) or img.isNull():
        img = None
    elif "image/png" not in formats:
        formats["image/png"] = png_bytes(img)
    if not text and not formats:
        return None

    # Same text or same picture counts as the same entry, whatever extra formats the source app adds.
    h = hashlib.sha256()
    if text:
        h.update(text.encode("utf-8", "surrogatepass"))
    elif "image/png" in formats:
        h.update(formats["image/png"])
    else:
        for name in sorted(formats):
            h.update(name.encode())
            h.update(formats[name])
    digest = h.hexdigest()
    # "Already seen" also depends on the format names: the same text copied again with HTML is news.
    seen = digest + "|" + ",".join(sorted(formats))
    if seen == last or not store or paused_hash and paused_hash == keyed_hash(db, seen):
        return seen

    row = db.execute("SELECT id FROM items WHERE hash=mac(?)", (digest,)).fetchone()  # S6: only the keyed hash
    if row:
        # Re-copy moves the entry up and keeps its stored formats (a plain-text paste must not strip them);
        # formats it did not have yet, e.g. HTML when the same text comes from a browser, are added.
        # (length() of the encrypted data is 28 bytes more per format, negligible against the limit)
        stored = dict(db.execute("SELECT mime, length(data) FROM formats WHERE item_id=?", row))
        extra = [(row[0], n, d) for n, d in formats.items() if n not in stored]
        with db:
            db.execute(f"UPDATE items SET ts={NEWEST} WHERE id=?", (time.time(), row[0]))
            if sum(stored.values()) + sum(len(d) for _, _, d in extra) <= max_bytes:
                db.executemany("INSERT INTO formats VALUES(?,?,enc(?))", extra)
        return seen

    size = sum(map(len, formats.values())) + (len(text.encode("utf-8", "surrogatepass")) if text else 0)
    if size > max_bytes:
        log.info("Skipped clipboard content of %d bytes (limit %d)", size, max_bytes)
        return seen  # remembered as last, so polling does not log it again
    label = " ".join(text.split())[:200] if text else ""
    thumb = None
    if img is not None:
        thumb = png_bytes(img.scaled(64, 64, Qt.AspectRatioMode.KeepAspectRatio))
        label = label or f"Image {img.width()}x{img.height()}"
    label = label or ", ".join(sorted(formats))

    with db:
        cur = db.execute(f"INSERT INTO items(ts, hash, text, thumb, label) VALUES({NEWEST},mac(?),enc(?),enc(?),enc(?))",
                         (time.time(), digest, text, thumb, label))
        db.executemany("INSERT INTO formats VALUES(?,?,enc(?))",
                       [(cur.lastrowid, n, d) for n, d in formats.items()])
        # H1/H3: only unpinned entries count towards the history size
        db.execute("DELETE FROM items WHERE pinned=0 AND id NOT IN "
                   "(SELECT id FROM items WHERE pinned=0 ORDER BY ts DESC, id DESC LIMIT ?)", (max_items,))
    return seen


def load(db, item_id):
    """Rebuild the clipboard content of one stored entry."""
    md = QMimeData()
    for mime, data in db.execute("SELECT mime, dec(data) FROM formats WHERE item_id=?", (item_id,)):
        if data is not None:  # undecryptable format (see open_db)
            md.setData(mime, data)
    png = md.data("image/png")
    if len(png):
        md.setImageData(QImage.fromData(png))  # lets Qt offer the native image type (TIFF on macOS)
    row = db.execute("SELECT dect(text) FROM items WHERE id=?", (item_id,)).fetchone()
    if row and row[0] is not None:
        md.setText(row[0])
    return md


def clean_name(name):
    """P11, P13: a name as it is stored: one line, trimmed, at most MAX_NAME characters, None if empty. NFC because
    macOS may split accents, the search would not find them."""
    return " ".join(unicodedata.normalize("NFC", name).split())[:MAX_NAME] or None


def save_snippet(db, text, name, item_id=None, max_bytes=MAX_ENTRY_BYTES):
    """P13: stores a typed plain-text snippet as a pinned entry and returns its id. item_id=None creates one (an
    entry with the same text becomes the snippet); otherwise that snippet gets the new text. Either way the snippet
    is plain text only: other formats (HTML, file list) and the thumbnail go. text=None with an item_id changes only
    the name. Raises ValueError with a message for the dialog."""
    name = clean_name(name)
    if text is None:  # the dialog left the text untouched: keep it byte-exact, a re-read text may differ (nbsp, \r)
        with db:
            if not db.execute("UPDATE items SET name=enc(?) WHERE id=?", (name, item_id)).rowcount:
                raise ValueError("The entry no longer exists.")
        return item_id
    if not text.strip():
        raise ValueError("The text is empty.")
    md = QMimeData()
    md.setText(text)
    digest = save(db, md, store=False).partition("|")[0]  # the same hash as a copy of this text
    row = db.execute("SELECT id FROM items WHERE hash=mac(?)", (digest,)).fetchone()
    if item_id is not None and row is not None and row[0] != item_id:
        raise ValueError("This text already exists as another entry.")
    if (item_id is not None or row is None) and len(text.encode("utf-8", "surrogatepass")) > max_bytes:
        raise ValueError(f"The text is larger than the size limit of {max_bytes // (1024 * 1024)} MB.")
    if item_id is None:
        with db:  # all or nothing: an error must not leave a plain entry behind
            new_id = row[0] if row else db.execute(
                f"INSERT INTO items(ts, hash, text, label) VALUES({NEWEST},mac(?),enc(?),enc(?))",
                (time.time(), digest, md.text(), " ".join(text.split())[:200])).lastrowid
            # an empty name keeps the name the existing entry may have
            db.execute("UPDATE items SET pinned=1, snippet=1, name=coalesce(enc(?), name), thumb=NULL WHERE id=?",
                       (name, new_id))
            db.execute("DELETE FROM formats WHERE item_id=?", (new_id,))  # e.g. a file list would paste files
        return new_id
    with db:
        if not db.execute("UPDATE items SET hash=mac(?), text=enc(?), label=enc(?), name=enc(?), thumb=NULL "
                          "WHERE id=?", (digest, text, " ".join(text.split())[:200], name, item_id)).rowcount:
            raise ValueError("The entry no longer exists.")  # unpinned and trimmed away while the dialog was open
        db.execute("DELETE FROM formats WHERE item_id=?", (item_id,))  # e.g. HTML of the old text
    return item_id


def file_stem(name):
    """P25: a snippet name as file name without ".txt"; import_snippets() turns the %XX back."""
    name = name.encode("utf-8", "replace").decode()  # half an emoji
    while True:
        stem = NOT_IN_FILE_NAMES.sub(lambda m: f"%{ord(m[0]):02X}", name)
        if len(stem.encode()) <= 240:  # file systems allow 255 bytes, the rest is for " (2).txt"
            return stem
        name = name[:-1]


def export_snippets(db, parent, ids=None):
    """P25: writes the snippets (of `ids`, else all) as text files into a new folder in `parent`. Returns the folder,
    the number of files and the snippets that are missing as (name, reason). Raises OSError or sqlite3.Error, then
    nothing was written."""
    rows = db.execute("SELECT id, dect(name), dect(text) FROM items WHERE snippet=1 ORDER BY id").fetchall()
    folder = os.path.join(parent, time.strftime("Clipboard-Snippets-%Y-%m-%d-%H%M%S"))
    os.mkdir(folder)  # usual permissions: 0o700 would lock out the other computer on an NTFS or ext4 stick
    used, written, skipped = set(), 0, []
    # Windows and macOS do not tell upper from lower case, macOS not even one-character from two-character accents
    same_file = lambda stem: unicodedata.normalize("NFD", stem).casefold()
    for item_id, name, text in rows:
        if ids is not None and item_id not in ids:
            continue
        if text is None:
            skipped.append((name or "(no name)", "It could not be decrypted."))
            continue
        name = name or " ".join(text.split())[:50].rstrip()
        stem = unique = file_stem(name)
        number = 1
        while same_file(unique) in used:
            number += 1
            unique = f"{stem} ({number})"
        path, exists = os.path.join(folder, unique + ".txt"), False
        try:
            with open(path, "xb") as f:
                exists = True
                f.write(text.encode())
            written += 1
        except OSError as e:  # e.g. path too long on Windows: the others are still written
            reason = f"The file cannot be written: {e.strerror}."
            if exists:  # half a text must not look like a copy
                try:
                    os.remove(path)
                    exists = False
                except OSError:  # e.g. the stick was pulled out
                    reason += " An incomplete file may be left in the folder."
            skipped.append((name, reason))
        if exists:
            used.add(same_file(unique))
    if not written:
        with contextlib.suppress(OSError):  # not empty: an incomplete file, see above
            os.rmdir(folder)
    return folder, written, skipped


def import_snippets(db, paths, max_bytes=MAX_ENTRY_BYTES):
    """P25: adds text files as snippets, never changes one. Returns the number of new ones, the number of texts that
    already were snippets and the skipped files as (file name, reason)."""
    added, known, skipped = 0, 0, []
    for path in paths:
        base = os.path.basename(path)
        try:
            if os.path.getsize(path) > max_bytes:  # before reading it
                raise ValueError(f"The text is larger than the size limit of {max_bytes // (1024 * 1024)} MB.")
            with open(path, "rb") as f:
                text = f.read().decode("utf-8-sig")  # -sig: without the mark some editors put in front
            md = QMimeData()
            md.setText(text)
            digest = (save(db, md, store=False) or "").partition("|")[0]  # empty text: refused by save_snippet()
            row = db.execute("SELECT snippet, name IS NOT NULL FROM items WHERE hash=mac(?)", (digest,)).fetchone()
            if row and row[0]:
                known += 1
                continue
            name = re.sub(r"%([0-7][0-9A-F])", lambda m: chr(int(m[1], 16)), re.sub(r"(?i)\.txt$", "", base))
            save_snippet(db, text, "" if row and row[1] else name, max_bytes=max_bytes)
            added += 1
        except UnicodeDecodeError:
            skipped.append((base, "This is not a UTF-8 text file."))
        except OSError as e:
            skipped.append((base, f"The file cannot be read: {e.strerror}."))
        except (ValueError, sqlite3.Error) as e:  # e.g. disk full: the message must still tell what was imported
            skipped.append((base, str(e)))
    return added, known, skipped


def input_fields(texts):
    """P24: the input fields of snippets as name -> default, each name once (the first default that is not empty)."""
    fields = {}
    for text in texts:
        for match in PLACEHOLDER.finditer(text):
            if match["name"]:
                name = match["name"].strip()
                fields[name] = fields.get(name) or match["default"] or ""
    return fields


def fill_placeholders(text, clipboard, inputs=None):
    """P15: {date}, {time} and {clipboard} (the text on the clipboard, empty if none) in a snippet at paste time,
    P24: {input:Name} from `inputs`. Other braces stay as typed. One pass, so braces in the values are not replaced."""
    now = datetime.datetime.now()

    def value(match):
        if match["name"]:
            return (inputs or {}).get(match["name"].strip(), "")
        if match["word"]:
            return clipboard if match["word"] == "clipboard" else f"{now:%H:%M}"
        day = now.date() + datetime.timedelta(days=int(match["days"] or 0))
        parts = {"YYYY": f"{day.year}", "YY": f"{day:%y}", "MM": f"{day:%m}", "DD": f"{day:%d}"}
        return re.sub("YYYY|YY|MM|DD", lambda part: parts[part[0]], match["format"] or "YYYY-MM-DD")
    return PLACEHOLDER.sub(value, text)


def join_entries(texts):
    """P22: one line break between the texts; a text that already ends with one gets no second."""
    return "".join(text if text.endswith("\n") else text + "\n" for text in texts[:-1]) + texts[-1]


def trim(text):
    """P19: no blanks at line ends, single blanks inside, no blank lines around; line breaks stay."""
    return "\n".join(" ".join(line.split()) for line in text.splitlines()).strip("\n")


def join_lines(text):
    """P19: line breaks between two lines of text become a blank; blank lines (paragraphs) stay."""
    return re.sub(r"(?<=\S)[ \t]*\n[ \t]*(?=\S)", " ", text.replace("\r\n", "\n").strip())


JSON_STRING = r'"[^"\\]*(?:\\.[^"\\]*)*"'


def minify_json(text):
    """P19: removes the blanks outside of strings. Not json.dumps: it would change numbers (1.10, 1e5) and drop
    duplicate keys. Raises ValueError if the text is not valid JSON."""
    def refuse(name):
        raise ValueError(f"{name} is not JSON")
    try:
        # NaN and Infinity are a Python extension; int() refuses more than 4300 digits
        json.loads(text, parse_constant=refuse, parse_int=str)
    except RecursionError:
        raise ValueError("nested too deeply") from None
    return re.sub(rf"({JSON_STRING})|\s+", lambda match: match[1] or "", text)


def format_json(text):
    """P19: one value per line, indented by two blanks; content as in minify_json()."""
    out, depth = [], 0
    for token in re.findall(rf'{JSON_STRING}|\[\]|{{}}|[\[\]{{}},:]|[^"\[\]{{}},:]+', minify_json(text)):
        if token in ("[", "{"):
            depth += 1
            token += "\n" + "  " * depth
        elif token in ("]", "}"):
            depth -= 1
            token = "\n" + "  " * depth + token
        elif token == ",":
            token += "\n" + "  " * depth
        elif token == ":":
            token = ": "
        out.append(token)
    return "".join(out)


TRANSFORMS = (("UPPERCASE", str.upper), ("lowercase", str.lower), ("Trim whitespace", trim), ("Join lines", join_lines),
              ("Format JSON", format_json), ("Minify JSON", minify_json))


def web_link(text):
    """P20: the QUrl if the whole text is one http, https or mailto link, else None. Other protocols can start
    programs (file:, ms-msdt:, ...)."""
    url = QUrl(text.strip()) if text and len(text.split()) == 1 else QUrl()
    scheme = url.scheme().lower()
    return url if (scheme in ("http", "https") and url.host()) or (scheme == "mailto" and url.path()) else None


def runs_code(path):
    """P20: True for programs and scripts, also behind a symbolic link; opening them could execute them."""
    real = os.path.realpath(path)
    if os.path.isdir(real):  # only macOS starts folders; elsewhere a folder may well be named example.com
        return MAC and os.path.splitext(real)[1].lower()[1:] in BUNDLES
    if MAC:  # a Finder alias is a normal file for Python, but `open` follows it, maybe to an app
        from Foundation import NSURL, NSURLIsAliasFileKey
        if NSURL.fileURLWithPath_(real).getResourceValue_forKey_error_(None, NSURLIsAliasFileKey, None)[1]:
            return True
    # Windows ignores dots and blanks at the end of a name: "x.exe." is x.exe
    endings = [os.path.splitext(name.rstrip(". "))[1].lower() for name in (path, real)]
    if any(ending[1:] in PROGRAMS for ending in endings):
        return True
    # Linux and macOS: an executable of no known type (macOS runs it in Terminal), also python3.13. With a known type
    # the flag means nothing, on USB sticks every file has it.
    return (not WIN and os.path.isfile(real) and os.access(real, os.X_OK)
            and (not re.search("[a-z]", endings[1])
                 or QMimeDatabase().mimeTypeForFile(real, QMimeDatabase.MatchMode.MatchExtension).isDefault()))


def show_in_folder(path):
    """P20: opens the folder of `path` in the file manager, on macOS and Windows with the file selected."""
    if MAC:
        subprocess.Popen(["open", "-R", path])
    elif WIN:  # one string: explorer wants its own quoting; a Windows file name cannot contain quotes
        explorer = os.path.join(os.environ.get("WINDIR", r"C:\Windows"), "explorer.exe")  # never one next to the app
        subprocess.Popen(f'"{explorer}" /select,"{path}"')
    else:  # shortcut: does not select the file, call org.freedesktop.FileManager1.ShowItems (D-Bus) if that is missed
        QDesktopServices.openUrl(QUrl.fromLocalFile(os.path.dirname(path.rstrip("/"))))


class OcrMissing(Exception):
    """P18: the OCR engine or a language pack is not installed."""


def ocr_tesseract(png):
    """P18 Linux: German and English text of a PNG image. The image goes in via stdin, nothing is written to disk."""
    try:  # the process timeout only stops tesseract, the picker gives up after OCR_TIMEOUT already
        run = subprocess.run(["tesseract", "stdin", "stdout", "-l", "deu+eng"], input=png, capture_output=True,
                             timeout=OCR_TIMEOUT + 5)
    except FileNotFoundError:
        raise OcrMissing(OCR_MISSING) from None
    error = run.stderr.decode("utf-8", "replace")
    # without deu tesseract still reads with eng and exits 0, so the message counts, not the exit code
    if "Failed loading language" in error or "Error opening data file" in error:
        raise OcrMissing(OCR_MISSING)
    if run.returncode:
        raise RuntimeError(f"tesseract exit code {run.returncode}: {error.strip()[-300:]}")  # messages, no image text
    return run.stdout.decode("utf-8", "replace")


def ocr_vision(png):
    """P18 macOS: German and English text of a PNG image with Apple's Vision framework, in memory only."""
    try:
        import objc
        import Vision
        from Foundation import NSData
    except ImportError:
        raise OcrMissing(OCR_MISSING) from None
    with objc.autorelease_pool():  # runs in a worker thread, which has no pool of its own
        handler = Vision.VNImageRequestHandler.alloc().initWithData_options_(
            NSData.dataWithBytes_length_(png, len(png)), None)
        request = Vision.VNRecognizeTextRequest.alloc().init()
        request.setRecognitionLevel_(Vision.VNRequestTextRecognitionLevelAccurate)
        request.setRecognitionLanguages_(["de-DE", "en-US"])
        request.setUsesLanguageCorrection_(True)
        ok, error = handler.performRequests_error_([request], None)
        if not ok:
            raise RuntimeError(f"Vision: {error}")
        # shortcut: lines in Vision's order (top to bottom), columns side by side may interleave; sort by
        # boundingBox if users report mixed-up columns
        return "\n".join(str(found.topCandidates_(1)[0].string()) for found in request.results() or ()
                         if found.topCandidates_(1))


def ocr_language(profile, available):
    """P18 Windows: the user's OCR language if it is German or English, else German, else English, else None."""
    if profile and profile.lower()[:2] in ("de", "en"):
        return profile
    return next((tag for prefix in ("de", "en") for tag in available if tag.lower().startswith(prefix)), None)


def ocr_windows(png):
    """P18 Windows: text of a PNG image with the built-in Windows OCR (Windows.Media.Ocr), in memory only."""
    try:
        import asyncio
        import ctypes
        import winrt.windows.foundation.collections  # noqa: F401 - projects the language list
        from winrt.windows.globalization import Language
        from winrt.windows.graphics.imaging import BitmapDecoder
        from winrt.windows.media.ocr import OcrEngine
        from winrt.windows.storage.streams import DataWriter, InMemoryRandomAccessStream
    except ImportError:
        raise OcrMissing("Text recognition needs the winrt packages, see README.md") from None
    ctypes.windll.ole32.CoInitializeEx(None, 0)  # this worker thread joins the multithreaded COM apartment
    engine = OcrEngine.try_create_from_user_profile_languages()  # first language in Settings with OCR installed
    profile = engine.recognizer_language.language_tag if engine else None
    tag = ocr_language(profile, [language.language_tag for language in OcrEngine.available_recognizer_languages])
    if tag is None:
        raise OcrMissing(OCR_MISSING)
    if tag != profile:
        engine = OcrEngine.try_create_from_language(Language(tag))
    image, limit = QImage.fromData(png), OcrEngine.max_image_dimension
    if max(image.width(), image.height()) > limit:  # larger images are refused by the engine
        png = png_bytes(image.scaled(limit, limit, Qt.AspectRatioMode.KeepAspectRatio,
                                     Qt.TransformationMode.SmoothTransformation))

    async def recognize():
        stream = InMemoryRandomAccessStream()
        writer = DataWriter(stream)
        writer.write_bytes(png)
        await writer.store_async()
        writer.detach_stream()
        stream.seek(0)
        bitmap = await (await BitmapDecoder.create_async(stream)).get_software_bitmap_async()
        return "\n".join(line.text for line in (await engine.recognize_async(bitmap)).lines)
    return asyncio.run(recognize())


ocr_image = ocr_vision if MAC else ocr_windows if WIN else ocr_tesseract


def tidy_ocr(text):
    """P18: keeps line breaks, no spaces at line ends, at most one blank line in a row, no blank lines around."""
    lines = []
    for line in text.replace("\f", "\n").splitlines():  # tesseract ends a page with a form feed
        line = line.rstrip()
        if line or (lines and lines[-1]):
            lines.append(line)
    return "\n".join(lines).rstrip()


class Row(QStyledItemDelegate):
    """P12: draws an entry as a two-line card; P11: edits only its name (the row text is never edited)."""
    HEIGHT, ICON, RIGHT = 52, 32, 84  # pixels: row height, thumbnail, right column (time, star, Alt+n)

    def __init__(self, win):
        super().__init__(win.list)
        self.win = win

    def sizeHint(self, option, index):
        return QSize(0, self.HEIGHT)  # fixed, so uniformItemSizes keeps the picker fast (O6)

    def paint(self, painter, option, index):
        opt = QStyleOptionViewItem(option)
        self.initStyleOption(opt, index)
        icon = QIcon(opt.icon)  # a copy: opt.icon is a reference that the next line empties
        opt.text, opt.icon = "", QIcon()
        widget = option.widget
        widget.style().drawControl(QStyle.ControlElement.CE_ItemViewItem, opt, painter, widget)  # background only
        selected = bool(option.state & QStyle.StateFlag.State_Selected)
        pinned = self.win.info.get(index.data(ID), (False,))[0]
        if pinned and not selected:  # a yellow tint, see-through so that it fits light and dark mode
            painter.save()
            painter.setRenderHint(QPainter.RenderHint.Antialiasing)
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(QColor(255, 193, 7, 45))
            painter.drawRoundedRect(option.rect, 6, 6)
            painter.restore()
        main = opt.palette.color(QPalette.ColorRole.HighlightedText if selected else QPalette.ColorRole.Text)
        if index.data(Qt.ItemDataRole.ForegroundRole) is not None and not selected:
            main = index.data(Qt.ItemDataRole.ForegroundRole).color()  # H4: missing files in grey
        grey = QColor(main)
        grey.setAlphaF(0.6)
        r = option.rect.adjusted(10, 6, -10, -6)
        icon.paint(painter, QRect(r.left(), r.center().y() - self.ICON // 2, self.ICON, self.ICON))
        half = r.height() // 2
        text_rect = QRect(r.left() + self.ICON + 10, r.top(), r.width() - self.ICON - 10 - self.RIGHT, half)
        right = QRect(r.right() - self.RIGHT + 8, r.top(), self.RIGHT - 8, half)
        title_font = QFont(opt.font)  # keeps the strike-out of missing files
        title_font.setBold(True)
        small = QFont(opt.font)
        small.setBold(False)
        if small.pointSizeF() > 0:
            small.setPointSizeF(small.pointSizeF() * 0.9)
        else:  # font given in pixels
            small.setPixelSize(max(1, int(small.pixelSize() * 0.9)))
        badge = right.translated(0, half)
        gap = QFontMetrics(small).horizontalAdvance(index.data(BADGE) + "  ") if index.data(BADGE) else 0
        painter.save()
        for font, color, rect, text, align in (
                (title_font, main, text_rect, index.data(Qt.ItemDataRole.DisplayRole), Qt.AlignmentFlag.AlignLeft),
                (small, grey, text_rect.translated(0, half), index.data(SNIPPET), Qt.AlignmentFlag.AlignLeft),
                (small, grey, right, index.data(STAMP), Qt.AlignmentFlag.AlignRight),
                (small, grey, badge, index.data(BADGE), Qt.AlignmentFlag.AlignRight)):
            painter.setFont(font)
            painter.setPen(color)
            painter.drawText(rect, align | Qt.AlignmentFlag.AlignVCenter,
                             QFontMetrics(font).elidedText(text or "", Qt.TextElideMode.ElideRight, rect.width()))
        if pinned:
            painter.setRenderHint(QPainter.RenderHint.Antialiasing)
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(STAR)
            painter.drawPolygon(STAR_SHAPE.translated(badge.right() - gap - 7, badge.center().y()))
        painter.restore()

    def updateEditorGeometry(self, editor, option, index):
        r = option.rect
        editor.setGeometry(r.left() + self.ICON + 16, r.top() + 4, r.width() - self.ICON - 22 - self.RIGHT,
                           r.height() // 2 + 2)  # over the title line, the snippet stays visible

    def createEditor(self, parent, option, index):
        editor = super().createEditor(parent, option, index)
        editor.setMaxLength(MAX_NAME)
        return editor

    def setEditorData(self, editor, index):
        editor.setText(index.data(Qt.ItemDataRole.DisplayRole)[:MAX_NAME])  # the name or the title, typing replaces it
        editor.setProperty("start", editor.text())
        editor.selectAll()

    def setModelData(self, editor, model, index):
        if editor.text() != editor.property("start"):  # Enter on the untouched title stores no name
            self.win.rename(index.data(ID), editor.text())  # stored in the database, not in the row text


def shows_db_error(method):
    """For methods of Window that change entries: a database error (e.g. disk full) shows in the hint line."""
    def wrapper(self, *args):
        try:
            return method(self, *args)
        except sqlite3.Error as e:
            log.error("Changing entries failed (%s): %s", method.__name__, e)
            self.show_hint(f"This could not be saved: {e}.")
    return wrapper


class Window(QWidget):
    hotkey = pyqtSignal()  # Linux: emitted from the pynput thread, Qt queues it into the GUI thread
    plain_hotkey = pyqtSignal()  # P26: the second hotkey, like `hotkey`
    pause_changed = pyqtSignal()  # S2: for the tray icon, a timed pause ends by itself
    ocr_done = pyqtSignal(object, int, object)  # P18: job, item id, text or exception; from the OCR thread

    def __init__(self, db, settings, db_path=None):
        """db=None: open the encrypted history at db_path with the key from the system keyring (S6)."""
        super().__init__()
        self.db, self.settings, self.last = db, settings, None
        self.db_path, self.locked, self.notice, self.get_key = db_path, db is None, None, history_key
        self.order = []  # P22: ids of the selected entries in the order of selection
        self.deleted = []  # P23: (rows of items, rows of formats) per deletion, still encrypted, until the picker closes
        if self.locked:
            self.unlock()
        self.info = {}  # item id -> (pinned, files missing, snippet) of the rows shown
        # File existence, checked once per popup, not per keystroke.
        # shortcut: a hanging network mount still stalls the popup once, skip such paths if that happens
        self.exists = {}
        self.paused = settings.value("paused", False, type=bool)
        # S2: what was copied last in a pause stays unrecorded until something else is copied, also after a restart
        self.paused_hash = settings.value("paused_hash", "", type=str)
        # S2: checks the clock, one long timer would stand still while the computer sleeps. Runs in a timed pause only.
        self.pause_timer = QTimer(self, interval=1000, timeout=self.check_pause)
        self.release_timer = QTimer(self, interval=20, timeout=self.paste_when_released)  # P26
        self.load_settings()
        self.send_paste = None  # set by start_hotkey(); None = clipboard-only mode
        self.ocr, self.ocr_job = ocr_image, None  # P18: engine (the selftest puts in a stub), running recognition
        self.hotkey_off = None  # function that switches the running hotkey off, see stop_hotkey()
        self.hotkey_parts = None  # macOS: Carbon library and event handler, installed once
        self.db_arg = None  # --db of this start, passed on to the autostart entry
        self.permissions, self.restart = None, False  # O9: the permission window, start again after quitting
        self.setWindowTitle(f"Clipboard {VERSION}")
        self.resize(820, 580)  # about 9 rows (P12)
        self.search = QLineEdit(placeholderText="Search...", objectName="search")  # styled, see STYLE
        self.search.setClearButtonEnabled(True)  # P14: the ✕ shows while there is text
        self.filter = QTabBar(drawBase=False, expanding=False, focusPolicy=Qt.FocusPolicy.NoFocus)  # P16
        for title, _ in FILTERS:
            self.filter.addTab(title)
        self.list = QListWidget(uniformItemSizes=True)  # O6: 500 rows of mixed fonts took ~0.3 s to measure
        self.list.setIconSize(QSize(Row.ICON, Row.ICON))
        self.list.setSpacing(1)
        self.list.setSelectionMode(QAbstractItemView.SelectionMode.ExtendedSelection)  # P22
        self.list.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.list.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)  # rename only via F2 / menu
        self.list.setItemDelegate(Row(self))
        # after renaming (saved or cancelled) typing goes to the search again
        self.list.itemDelegate().closeEditor.connect(lambda *_: QTimer.singleShot(0, self.end_rename))  # after Qt left EditingState
        self.preview_text = QPlainTextEdit(readOnly=True)
        self.preview_image = QLabel(alignment=Qt.AlignmentFlag.AlignCenter)
        self.preview = QStackedWidget()
        self.preview.addWidget(self.preview_text)
        self.preview.addWidget(self.preview_image)
        splitter = QSplitter()
        splitter.addWidget(self.list)
        splitter.addWidget(self.preview)
        splitter.setSizes([450, 350])
        self.hint = QLabel(wordWrap=True)
        self.hint.hide()
        layout = QVBoxLayout(self)
        layout.addWidget(self.search)
        layout.addWidget(self.filter)
        layout.addWidget(splitter)
        layout.addWidget(self.hint)

        self.search.textChanged.connect(self.refresh)
        self.filter.currentChanged.connect(self.refresh)
        # P14: the ✕ takes no focus; after it emptied the search, typing goes there even if the list had the focus
        self.search.textEdited.connect(lambda text: text or self.search.setFocus())
        self.search.installEventFilter(self)
        self.list.installEventFilter(self)
        # No single-click restore: it reorders the list, so the second click of a double-click hit another row.
        # Enter is handled in eventFilter; itemActivated would fire on Ctrl+click where one click activates (KDE)
        self.list.itemDoubleClicked.connect(self.paste)
        self.list.itemSelectionChanged.connect(self.selection_changed)
        self.list.customContextMenuRequested.connect(self.context_menu)
        QShortcut(QKeySequence("Esc"), self).activated.connect(self.escape)
        QShortcut(QKeySequence("Ctrl+P"), self).activated.connect(lambda: self.toggle_pin(self.chosen()))
        QShortcut(QKeySequence("F2"), self).activated.connect(lambda: self.start_rename(self.single()))
        QShortcut(QKeySequence("Ctrl+N"), self).activated.connect(lambda: self.edit_snippet(None))  # P13
        QShortcut(QKeySequence("Ctrl+E"), self).activated.connect(lambda: self.edit_and_paste(self.chosen()))
        QShortcut(QKeySequence("Ctrl+O"), self).activated.connect(lambda: self.open_entry(self.single()))  # P20
        QShortcut(QKeySequence("Ctrl+S"), self).activated.connect(lambda: self.save_image(self.single()))  # P21
        # P23: with the focus in the preview; the search field keeps this key for itself, see eventFilter
        QShortcut(QKeySequence("Ctrl+Z"), self).activated.connect(self.undo_delete)
        # P16: next filter; the physical Control key on macOS too (Qt's Meta), Cmd+Tab is the app switcher there
        QShortcut(QKeySequence("Meta+Tab" if MAC else "Ctrl+Tab"), self).activated.connect(
            lambda: self.filter.setCurrentIndex((self.filter.currentIndex() + 1) % self.filter.count()))
        for n in range(1, 10):  # P5; Qt maps Ctrl to Cmd on macOS, Alt is Option there
            QShortcut(QKeySequence(f"Alt+{n}"), self).activated.connect(lambda n=n: self.paste_row(n - 1))
        self.hotkey.connect(self.popup)
        self.plain_hotkey.connect(self.paste_plain)
        self.ocr_done.connect(self.ocr_finished)

        QApplication.clipboard().dataChanged.connect(self.capture)
        if MAC:
            # Qt on macOS only notices clipboard changes while this app is active, so poll.
            # shortcut: reads the whole clipboard twice a second, switch to NSPasteboard.changeCount
            # (pyobjc) if that costs noticeable CPU with large images.
            self.timer = QTimer(self, interval=500, timeout=self.capture)
            self.timer.start()
        self.capture()
        if self.paused and self.paused_until:
            self.pause_timer.start()
            self.check_pause()
        self.refresh()

    def load_settings(self):
        """O1: values from settings.ini, clamped to their allowed range."""
        s = self.settings

        def number(name, default, low, high):
            try:
                return max(low, min(high, s.value(name, default, type=int)))
            except (TypeError, ValueError):  # hand-edited typo must not stop the app (autostart starts unseen)
                log.warning("Setting %s is not a whole number, using %d", name, default)
                return default
        self.max_items = number("history_size", MAX_ITEMS, 100, MAX_ITEMS)
        self.max_bytes = number("max_entry_mb", MAX_ENTRY_MB, 1, 200) * 1024 * 1024
        self.hotkey_spec, self.hotkey_code = s.value("hotkey", HOTKEY, type=str), MAC_KEY_V
        if MAC:  # the key code counts there, the text is only for the display and the modifiers
            if s.contains("hotkey_keycode"):
                self.hotkey_code = number("hotkey_keycode", MAC_KEY_V, 0, 127)
            else:
                self.hotkey_spec = HOTKEY
        self.plain_spec, self.plain_code = s.value("plain_hotkey", "", type=str), MAC_KEY_V  # P26, "" = none
        if MAC:
            if s.contains("plain_hotkey_keycode"):
                self.plain_code = number("plain_hotkey_keycode", MAC_KEY_V, 0, 127)
            else:
                self.plain_spec = ""
        self.paused_until = number("paused_until", 0, 0, 2 ** 31 - 1)  # S2: Unix time, 0 = until resumed
        self.skip_secrets = s.value("skip_secrets", True, type=bool)  # S1
        self.open_at = "last" if s.value("open_at", "mouse", type=str) == "last" else "mouse"  # P1

    def eventFilter(self, obj, event):
        """P2: keyboard picker. The search field keeps the focus, list keys are forwarded to the list."""
        if event.type() != QEvent.Type.KeyPress or self.renaming():
            return False  # while renaming, Enter and Delete belong to the name editor
        key = event.key()
        if key in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
            self.paste(self.chosen(), plain=bool(event.modifiers() & Qt.KeyboardModifier.ShiftModifier))
            return True
        if self.deleted and event.matches(QKeySequence.StandardKey.Undo):  # P23; else it undoes typing in the search
            self.undo_delete()
            return True
        if obj is self.search and key in (Qt.Key.Key_Up, Qt.Key.Key_Down, Qt.Key.Key_PageUp, Qt.Key.Key_PageDown):
            if not event.modifiers() & Qt.KeyboardModifier.ControlModifier:  # would move without selecting, unseen
                QApplication.sendEvent(self.list, event)
            return True
        # In the search field Delete removes the entry only with the cursor at the end, where it edits nothing.
        if key == Qt.Key.Key_Delete and (obj is self.list or (self.search.cursorPosition() == len(self.search.text())
                                                              and not self.search.hasSelectedText())):
            self.delete(self.chosen())
            return True
        return False

    def selection_changed(self):
        """P22: keeps the order of selection. What a range adds counts from its start to the row reached last."""
        rows = sorted(index.row() for index in self.list.selectedIndexes())
        last = self.chosen() or self.list.currentItem()
        if not rows and last is not None:  # Ctrl+click on the only selected entry or a click below the list
            last.setSelected(True)  # comes back here
            return
        place = {self.list.item(row).data(ID): row for row in rows}
        kept = [item_id for item_id in self.order if item_id in place]
        new = [item_id for item_id in place if item_id not in kept]
        if kept and new and place[new[-1]] < place[kept[-1]]:  # marked upwards
            new.reverse()
        self.order = kept + new
        self.show_preview()

    def chosen(self):
        """The row an action on the selection starts from, None if the list is empty. See group()."""
        return self.find(self.order[-1]) if self.order else None

    def single(self):
        """chosen() for actions that work with one entry only."""
        if len(self.order) > 1:
            self.show_hint("This works with a single entry only.")
            return None
        return self.chosen()

    def group(self, item):
        """P22: ids an action on this row applies to: the whole selection if the row is part of it."""
        return list(self.order) if item.data(ID) in self.order else [item.data(ID)]

    def escape(self):
        """P14: Esc first empties the search (full list, top entry selected), then closes the picker."""
        if self.search.text():
            self.search.clear()  # textChanged refreshes the list
            self.search.setFocus()
        else:
            self.hide()

    def changeEvent(self, event):
        # P2: a click outside closes the picker (menus and dialogs of this app do not count). The pointer must be
        # outside the frame: a click on the title bar also takes the focus away on X11 (Cinnamon), to move the window.
        # shortcut: switching away by keyboard with the pointer over the picker leaves it open, Esc closes it then
        if (event.type() == QEvent.Type.ActivationChange and self.isVisible() and not self.isActiveWindow()
                and not QApplication.activePopupWidget() and not QApplication.activeModalWidget()
                and not self.frameGeometry().contains(QCursor.pos())):
            self.hide()
        super().changeEvent(event)

    def hideEvent(self, event):
        self.ocr_job = None  # P18: a result arriving after the picker closed is dropped
        self.deleted.clear()  # P23: from here on deleted entries are gone for good
        if self.open_at == "last":  # P1: position and size for the next popup
            self.settings.setValue("geometry", self.saveGeometry())
            self.settings.sync()  # survives a kill or logout
        super().hideEvent(event)

    def unlock(self):
        """S6: opens the history once the system keyring gives the key. Until then an empty in-memory list stands
        in and nothing is recorded (what is copied meanwhile counts as seen, as in a pause); popup() retries.
        A history the key does not fit is moved aside, not deleted: the old key may turn up again."""
        try:
            key = self.get_key(not is_encrypted(self.db_path))
            try:
                db = open_db(self.db_path, key)
                self.notice = None
            except WrongKey:
                moved = f"{self.db_path}.unreadable-{time.strftime('%Y-%m-%d-%H%M%S')}"
                os.replace(self.db_path, moved)
                db = open_db(self.db_path, key)
                self.notice = ("The history could not be decrypted with the key in the system keyring. "
                               f"It was moved to {moved} and a new history was started.")
                log.warning(self.notice)
            os.chmod(self.db_path, 0o600)  # --db may point outside the private folder
        except Exception as e:
            log.exception("History locked, nothing is recorded")
            self.notice = f"History locked, nothing is recorded: {e}. Details in clipboard.log."
            self.db = self.db or open_db(":memory:", os.urandom(64))
            return
        self.db, self.locked = db, False
        self.deleted.clear()  # P23: rows of the stand-in list do not belong into the history

    def capture(self):
        try:
            digest = save(self.db, QApplication.clipboard().mimeData(), self.last, not (self.paused or self.locked),
                          self.max_items, self.max_bytes, self.skip_secrets, self.paused_hash)
        except Exception:
            log.exception("Capturing the clipboard failed")
            return
        if digest and digest != self.last:
            self.last = digest
            if not self.locked and (  # locked: the stand-in list has another key
                    self.paused or self.paused_hash and self.paused_hash != keyed_hash(self.db, digest)):
                self.paused_hash = keyed_hash(self.db, digest) if self.paused else ""
                self.settings.setValue("paused_hash", self.paused_hash)
            if not (self.paused or self.locked):
                self.refresh(select=self.order if self.isVisible() else ())  # keep the choice

    def refresh(self, *_, select=(), row=0):
        """Rebuild the list: pinned block first, then the history, newest first. Selects the ids `select` or `row`."""
        if self.renaming():  # clear() would store the half-typed name; end_rename() catches up
            return
        blocker = QSignalBlocker(self.list)  # until the end, also after an error; the selection is set there in order
        self.list.clear()
        self.info.clear()
        words = [f"%{word}%" for word in  # P2: each must occur, in the name or the content
                 self.search.text().replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_").split()]
        # S6: content is decrypted in SQL functions; without a search term nothing is decrypted for the filter (O6)
        rows = self.db.execute(  # O6: only the start of long texts, the row shows two lines
            "SELECT id, dect(name), dect(label), dec(thumb), ts, pinned, substr(dect(text), 1, 400), "
            "(SELECT dec(data) FROM formats WHERE item_id=items.id AND mime='text/uri-list'), snippet "
            f"FROM items WHERE {FILTERS[max(0, self.filter.currentIndex())][1]} AND NOT EXISTS (SELECT 1 FROM json_each(?) "
            "WHERE NOT (coalesce(dect(items.text), dect(items.label), '') LIKE value ESCAPE '\\' "
            "OR coalesce(dect(items.name), '') LIKE value ESCAPE '\\')) "
            "ORDER BY pinned DESC, ts DESC, id DESC", (json.dumps(words),))
        style, today = self.style(), time.strftime("%Y-%m-%d")
        alt = "⌥" if MAC else "Alt+"
        for n, (item_id, name, label, thumb, ts, pinned, text, uris, typed) in enumerate(rows):  # typed: P13 snippet
            paths = local_paths(uris) if uris is not None else []
            missing = uris is not None and not all(map(self.file_exists, paths))
            day = time.strftime("%Y-%m-%d", time.localtime(ts))
            if paths:  # P12: top line name or first line, below more text, the image size or the paths
                title, snippet = ", ".join(os.path.basename(p.rstrip("/")) or p for p in paths), "  ".join(paths)
            elif text:
                first, _, rest = text.strip().partition("\n")
                title, snippet = " ".join(first.split()) or "(blank)", " ".join(rest.split())
            elif thumb:
                title, snippet = "Image", label.removeprefix("Image ") + " pixels"
            else:
                title, snippet = "Application data", label
            if name:
                title, snippet = name, " ".join(f"{title} {snippet}".split()) if text and not paths else snippet
            item = QListWidgetItem(title)
            item.setData(SNIPPET, snippet)
            item.setData(STAMP, time.strftime("%H:%M", time.localtime(ts)) if day == today else day)
            item.setData(BADGE, f"{alt}{n + 1}" if n < 9 else "")
            item.setData(ID, item_id)
            item.setToolTip(time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(ts))
                            + (" - files no longer exist" if missing else ""))
            if thumb and not typed:
                pixmap = QPixmap()
                pixmap.loadFromData(thumb)
                item.setIcon(QIcon(pixmap))
            else:  # P8: type icon, P13: own icon for snippets
                kind = (QStyle.StandardPixmap.SP_FileDialogDetailedView if typed else
                        QStyle.StandardPixmap.SP_DirIcon if uris else QStyle.StandardPixmap.SP_FileIcon if text
                        else QStyle.StandardPixmap.SP_DriveHDIcon)
                item.setIcon(style.standardIcon(kind))
            if missing:  # H4
                font = item.font()
                font.setStrikeOut(True)
                item.setFont(font)
                item.setForeground(QColor("gray"))
            self.info[item_id] = (bool(pinned), missing, bool(typed))
            self.list.addItem(item)
        place = {self.list.item(i).data(ID): i for i in range(self.list.count())}
        self.order = [item_id for item_id in select if item_id in place] or list(place)[:row + 1][-1:]
        if self.order:
            self.list.setCurrentRow(place[self.order[-1]])
        for item_id in self.order:
            self.list.item(place[item_id]).setSelected(True)
        blocker.unblock()
        self.show_preview()

    def file_exists(self, path):
        if path not in self.exists:
            self.exists[path] = os.path.exists(path)
        return self.exists[path]

    def find(self, item_id):
        """The list row of an entry, or None (the list is rebuilt whenever the clipboard changes)."""
        return next((self.list.item(i) for i in range(self.list.count()) if self.list.item(i).data(ID) == item_id),
                    None)

    def show_preview(self):
        """P9: full text, fitted image, file paths, and the stored formats. P22: several entries as pasted together."""
        if len(self.order) != 1:
            texts, paths = self.contents(self.order)
            if texts is None:
                body = NOT_TOGETHER
            elif paths:
                body = "\n".join(p + ("" if self.file_exists(p) else "   (missing)") for p in paths)
            else:
                body = join_entries([text for _, text in texts]) if texts else ""
            self.preview_text.setPlainText(body)
            self.preview.setCurrentWidget(self.preview_text)
            return
        item_id = self.order[0]
        text, thumb = self.db.execute("SELECT dect(text), thumb FROM items WHERE id=?", (item_id,)).fetchone()
        formats = dict(self.db.execute("SELECT mime, dec(data) FROM formats WHERE item_id=?", (item_id,)))
        if thumb and "image/png" in formats and text is None:  # with text (e.g. spreadsheet cells) show text + formats
            pixmap = QPixmap()
            pixmap.loadFromData(formats["image/png"])
            # shortcut: fitted when selected, not on window resize; add a resizeEvent if that bothers
            self.preview_image.setPixmap(pixmap.scaled(self.preview.size(), Qt.AspectRatioMode.KeepAspectRatio,
                                                       Qt.TransformationMode.SmoothTransformation))
            self.preview.setCurrentWidget(self.preview_image)
            return
        if "text/uri-list" in formats:
            body = "\n".join(p + ("" if self.file_exists(p) else "   (missing)")
                             for p in local_paths(formats["text/uri-list"])) or (text or "")
        else:
            body = text or ""
        body += "\n\nFormats:\n" + "\n".join(f"  {mime}  ({len(data)} bytes)" for mime, data in sorted(formats.items()))
        self.preview_text.setPlainText(body.lstrip("\n"))
        self.preview.setCurrentWidget(self.preview_text)

    def context_menu(self, pos):
        item = self.list.itemAt(pos)
        if item is None:
            return
        item_id = item.data(ID)
        menu, actions = self.entry_menu(item_id)
        chosen = menu.exec(self.list.viewport().mapToGlobal(pos))
        item = self.find(item_id)  # the old row object may be gone: the list is rebuilt on clipboard changes
        if chosen in actions and item is not None:
            actions[chosen](item)

    def entry_menu(self, item_id):
        """The context menu of an entry and what each action does with its row."""
        menu = QMenu(self)
        native = lambda keys: QKeySequence(keys).toString(QKeySequence.SequenceFormat.NativeText)
        actions = {menu.addAction("Paste"): self.paste,
                   menu.addAction("Paste as plain text"): lambda it: self.paste(it, plain=True)}
        # P17 for text, P18 for images; the entry may have been trimmed away meanwhile
        row = self.db.execute("SELECT text IS NOT NULL, thumb IS NOT NULL FROM items WHERE id=?", (item_id,)).fetchone()
        ids = self.order if item_id in self.order else [item_id]
        several = len(ids) > 1  # P22
        image = bool(row and not row[0] and row[1]) and not several
        edit = menu.addAction(("Recognize text and paste..." if image else "Edit and paste...") + "\t" + native("Ctrl+E"))
        edit.setEnabled(bool(row and (row[0] or row[1])))
        actions[edit] = self.edit_and_paste
        transformed = menu.addMenu("Paste transformed")  # P19
        link, paths = self.link_or_files(item_id)
        transformed.setEnabled(bool(row and row[0]) and not paths)  # FILE:///... is of no use
        if several and self.contents(ids)[0] is None:
            for action in (*actions, transformed.menuAction()):
                action.setEnabled(False)
        for title, change in TRANSFORMS:
            actions[transformed.addAction(title)] = lambda it, change=change: self.paste_transformed(it, change)
        if link or paths:  # P20
            opens = menu.addAction("Open\t" + native("Ctrl+O"))
            opens.setEnabled(bool(link) or len(paths) == 1 and self.file_exists(paths[0]) and not runs_code(paths[0]))
            actions[opens] = self.open_entry
        if paths:
            folder = menu.addAction("Show in folder")
            folder.setEnabled(any(map(self.file_exists, paths)) and not several)
            actions[folder] = lambda it: self.show_files(paths)
        if row and row[1]:
            actions[menu.addAction("Save image as...\t" + native("Ctrl+S"))] = self.save_image  # P21
        actions[menu.addAction("Unpin" if all(self.info[i][0] for i in ids) else "Pin")] = self.toggle_pin
        actions[menu.addAction("Rename...\tF2")] = self.start_rename
        if self.info[item_id][2]:
            actions[menu.addAction("Edit snippet...")] = self.edit_snippet
        actions[menu.addAction("New snippet...\t" + native("Ctrl+N"))] = lambda it: self.edit_snippet(None)
        export = menu.addAction("Export snippets...")  # P25
        snippets = [i for i in ids if self.info[i][2]]
        export.setEnabled(bool(snippets))
        actions[export] = lambda it: self.export_dialog(self, snippets)
        actions[menu.addAction("Delete")] = self.delete
        undo = menu.addAction("Undo delete\t" + native("Ctrl+Z"))  # P23
        undo.setEnabled(bool(self.deleted))
        actions[undo] = lambda it: self.undo_delete()
        for action, work in actions.items() if several else ():
            if work in (self.open_entry, self.save_image, self.start_rename, self.edit_snippet):
                action.setEnabled(False)
        return menu, actions

    def paste_transformed(self, item, change):
        """P19: pastes the text of an entry as plain text after `change`; the entry itself stays unchanged."""
        text = self.paste_text(self.group(item))
        if text is None:
            return
        try:
            text = change(text)
        except ValueError:  # the message may quote the content, so it is neither shown nor logged (O4)
            self.show_hint("The text is not valid JSON, nothing was pasted.")
            return
        self.paste(None, text=text)

    def link_or_files(self, item_id):
        """P20: (QUrl, []) for a text that is one web or mail link, (None, paths) for a file entry."""
        md = load(self.db, item_id)
        paths = local_paths(md.data("text/uri-list"))
        if paths:
            return None, paths
        text = md.text()
        if self.info.get(item_id, (False, False, False))[2] and fill_placeholders(text, "") != text:
            return None, []  # a snippet with placeholders: {clipboard} would send the clipboard to a website
        return web_link(text), []

    def open_entry(self, item):
        """P20: opens a link, or a single file that is no program, in its default application."""
        if item is None:
            return
        link, paths = self.link_or_files(item.data(ID))
        if link is None:
            if len(paths) != 1:
                self.show_hint("Only a single web or mail link or a single file can be opened.")
                return
            if not os.path.exists(paths[0]):
                self.show_hint("The file no longer exists.")
                return
            if runs_code(paths[0]):
                self.show_hint("Programs and scripts are not opened from here. Right click > Show in folder.")
                return
            link = QUrl.fromLocalFile(paths[0])
        if QDesktopServices.openUrl(link):
            self.hide()
        else:
            log.warning("The system could not open a %s entry", link.scheme())  # O4: never the address
            self.show_hint("The system could not open this entry.")

    def show_files(self, paths):
        """P20: the folder of the first file that still exists."""
        path = next(filter(os.path.exists, paths), None)
        if path is None:
            self.show_hint("The files of this entry no longer exist.")
            return
        show_in_folder(path)
        self.hide()

    def save_image(self, item):
        """P21: saves the image of an entry as a PNG file."""
        if item is None:
            return
        item_id = item.data(ID)
        png = bytes(load(self.db, item_id).data("image/png"))
        if not png:
            self.show_hint("This entry has no image to save.")
            return
        ts = self.db.execute("SELECT ts FROM items WHERE id=?", (item_id,)).fetchone()[0]
        pictures = QStandardPaths.writableLocation(QStandardPaths.StandardLocation.PicturesLocation)
        dialog = QFileDialog(self, "Save image as", pictures, "PNG image (*.png)")
        dialog.setAcceptMode(QFileDialog.AcceptMode.AcceptSave)  # asks before it overwrites a file
        dialog.setDefaultSuffix("png")
        dialog.selectFile(time.strftime("Clipboard-%Y-%m-%d-%H%M%S.png", time.localtime(ts)))
        if not dialog.exec():
            return
        file = QSaveFile(dialog.selectedFiles()[0])  # replaces an existing file only once all is written
        if not (file.open(QIODevice.OpenModeFlag.WriteOnly) and file.write(png) == len(png) and file.commit()):
            log.error("Saving an image failed: %s", file.error())  # O4: errorString() may contain the path
            self.show_hint(f"The image could not be saved: {file.errorString()}.")
            return
        log.info("Image of entry %d saved", item_id)
        self.show_hint("Image saved.")

    @shows_db_error
    def toggle_pin(self, item):
        if item is None:
            return
        ids = self.group(item)
        pin = not all(self.info[i][0] for i in ids)  # P22: one that is not pinned yet pins them all
        with self.db:
            self.db.executemany("UPDATE items SET pinned=? WHERE id=?", [(pin, i) for i in ids])
        self.refresh(select=ids)

    def still_locked(self, parent):
        """S6: True, with a message, if the history is not available: a snippet would only land in the stand-in list."""
        if self.locked:  # the keyring may be open by now, as in popup()
            self.unlock()
        if self.locked:
            QMessageBox.warning(parent, "Clipboard", self.notice)
        return self.locked

    def export_dialog(self, parent, ids=None):
        """P25: asks for a folder and exports the snippets (of `ids`, else all) into a new folder in it."""
        if self.still_locked(parent):
            return
        try:
            if not self.db.execute("SELECT count(*) FROM items WHERE snippet=1").fetchone()[0]:
                show_message(parent, "There are no snippets to export.")
                return
            documents = QStandardPaths.writableLocation(QStandardPaths.StandardLocation.DocumentsLocation)
            target = QFileDialog.getExistingDirectory(parent, "Export snippets to a folder (not encrypted)", documents)
            if not target:
                return
            folder, written, skipped = export_snippets(self.db, target, ids)
        except (OSError, sqlite3.Error) as e:
            reason = e.strerror if isinstance(e, OSError) else e  # O4: str() of an OSError contains the path
            log.error("Exporting snippets failed: %s", reason)
            show_message(parent, f"The export failed, nothing was written: {reason}.", icon=QMessageBox.Icon.Warning)
            return
        reasons = sorted({reason for _, reason in skipped})
        log.info("Snippets exported: %d, failed: %d %s", written, len(skipped), reasons or "")  # O4: no names
        if not written:
            show_message(parent, "The export failed, no snippet was exported.", skipped, QMessageBox.Icon.Warning)
            return
        show_message(parent, f"{written} exported to\n{QDir.toNativeSeparators(folder)}\n\nThe files are not encrypted."
                     + (f"\n{len(skipped)} could not be exported and are missing:" if skipped else ""), skipped,
                     QMessageBox.Icon.Warning if skipped else QMessageBox.Icon.Information)

    def import_dialog(self, parent):
        """P25: asks for text files and adds them as snippets."""
        if self.still_locked(parent):
            return
        documents = QStandardPaths.writableLocation(QStandardPaths.StandardLocation.DocumentsLocation)
        paths, _ = QFileDialog.getOpenFileNames(parent, "Import snippets", documents, "Text files (*.txt)")
        if not paths:
            return
        added, known, skipped = import_snippets(self.db, paths, self.max_bytes)
        log.info("Snippets imported: %d, already there: %d, skipped: %d %s", added, known, len(skipped),
                 sorted({reason for _, reason in skipped}) or "")  # O4: no names
        self.refresh()
        show_message(parent, f"{added} imported, {known} already there, {len(skipped)} skipped.", skipped)

    def edit_snippet(self, item):
        """P13: dialog for a new snippet (item None) or for editing the snippet `item`."""
        if self.still_locked(self):
            return
        item_id = item.data(ID) if item is not None else None
        saved = snippet_dialog(self, item_id)
        if saved is not None:
            log.info("Snippet %d %s", saved, "created" if item_id is None else "edited")  # O4: never the text
            self.refresh(select=[saved])

    def edit_and_paste(self, item):
        """P17: edits the text of an entry once and pastes it as plain text; the entry itself stays unchanged.
        P18: an image entry gets its text recognized first (in the background), then the same dialog opens."""
        if item is None or self.ocr_job is not None:  # P18: no second dialog while a recognition runs
            return
        ids = self.group(item)
        texts, _ = self.contents(ids)
        if texts != [(0, None)]:  # not a single image
            text = self.paste_text(ids)
            edited = None if text is None else edit_dialog(self, text)
            if edited is not None:  # no row object: a copy while the dialog was open rebuilt the list
                self.paste(None, text=edited)
            return
        png = bytes(load(self.db, ids[0]).data("image/png"))
        if not png:
            self.show_hint("This entry has no text to edit.")
            return
        self.ocr_job = job = (ids[0], time.monotonic())
        self.show_hint("Recognizing text...")

        def work():
            try:
                result = self.ocr(png)
            except Exception as error:  # delivered to the GUI thread, handled there
                result = error
            self.ocr_done.emit(job, job[0], result)
        threading.Thread(target=work, daemon=True).start()
        # Vision cannot be stopped, so the picker gives up on its own; a late result finds another job and is dropped
        QTimer.singleShot(int(OCR_TIMEOUT * 1000), lambda: self.ocr_finished(job, job[0], TimeoutError()))

    def show_hint(self, text):
        self.hint.setText(text)
        self.hint.show()

    def ocr_finished(self, job, item_id, result):
        """P18: result of edit_and_paste's text recognition: dialog, or a hint. Never logs the text."""
        if job is not self.ocr_job:  # picker closed, timed out or already done
            return
        self.ocr_job = None
        seconds = time.monotonic() - job[1]
        if isinstance(result, TimeoutError):
            log.warning("Text recognition stopped after %g s", OCR_TIMEOUT)
            self.show_hint(f"Text recognition took longer than {OCR_TIMEOUT} s and was stopped.")
        elif isinstance(result, OcrMissing):
            log.warning("Text recognition unavailable: engine or language pack missing")
            self.show_hint(str(result))
        elif isinstance(result, Exception):
            log.error("Text recognition failed: %s", result)
            self.show_hint("Text recognition failed (see clipboard.log).")
        else:
            text = tidy_ocr(result)
            log.info("Text recognition done in %.1f s, %s", seconds, "text found" if text else "no text")
            if not text:
                self.show_hint("No text found in this image.")
            elif QApplication.activeModalWidget():  # e.g. the settings dialog: no second dialog on top
                self.show_hint("Text recognition finished while another dialog was open, press Ctrl+E again.")
            else:
                self.hint.hide()
                edited = edit_dialog(self, text)
                if edited is not None:
                    self.paste(None, text=edited)

    def start_rename(self, item):
        """Opens the name editor in the row (Enter saves, Esc cancels). See NameEditor and rename()."""
        if item is None:
            return
        item.setFlags(item.flags() | Qt.ItemFlag.ItemIsEditable)
        self.list.editItem(item)

    def end_rename(self):
        """After the editor closed: show the new name and what was copied meanwhile, typing goes to the search."""
        self.refresh(select=self.order)
        self.search.setFocus()

    def renaming(self):
        """True while the name editor is open (its Enter reaches the list before the editor closes)."""
        return self.list.state() == QAbstractItemView.State.EditingState

    @shows_db_error
    def rename(self, item_id, text):
        """Stores a name (see clean_name()); an empty name shows the preview again."""
        row = self.db.execute("SELECT dect(name) FROM items WHERE id=?", (item_id,)).fetchone()
        if row is None:  # deleted meanwhile
            return
        name = clean_name(text)
        if name == row[0]:
            return
        with self.db:
            self.db.execute("UPDATE items SET name=enc(?) WHERE id=?", (name, item_id))
        log.info("Entry %d %s", item_id, "renamed" if name else "name removed")  # O4: never the name itself
        if not self.renaming():  # called directly, not from the editor (which refreshes in end_rename)
            self.refresh(select=[item_id])

    @shows_db_error
    def delete(self, item):
        """P6: removes the entry, P22: or all selected ones. P23: their rows stay in memory for undo_delete()."""
        if item is None:
            return
        ids = self.group(item)
        row = min(self.list.row(self.find(item_id)) for item_id in ids)
        items, formats = [], []
        with self.db:
            for item_id in ids:
                items += self.db.execute(f"SELECT {ITEM_COLUMNS} FROM items WHERE id=?", (item_id,))
                formats += self.db.execute("SELECT item_id, mime, data FROM formats WHERE item_id=?", (item_id,))
                self.db.execute("DELETE FROM items WHERE id=?", (item_id,))
        self.refresh(row=row)
        if items:
            self.deleted.append((items, formats))
            undo = QKeySequence("Ctrl+Z").toString(QKeySequence.SequenceFormat.NativeText)
            self.show_hint(f"Entry deleted, {undo} restores it." if len(items) == 1 else
                           f"{len(items)} entries deleted, {undo} restores them.")

    @shows_db_error
    def undo_delete(self):
        """P23: brings back what the last delete() removed, with name, pin and place. An entry that was copied again
        meanwhile stays where it is and gets back the name, the pin and the formats it lacks."""
        if not self.deleted:
            return
        items, formats = self.deleted[-1]
        ids = {}  # old id -> id now
        with self.db:
            for item in items:
                old_id, _, digest, _, _, _, pinned, name, typed = item
                again = self.db.execute("SELECT id FROM items WHERE hash=?", (digest,)).fetchone()
                ids[old_id] = again[0] if again else old_id
                if again is None:
                    self.db.execute(f"INSERT INTO items({ITEM_COLUMNS}) VALUES(?,?,?,?,?,?,?,?,?)", item)
                    continue
                self.db.execute("UPDATE items SET pinned=max(pinned, ?), name=coalesce(name, ?), "
                                "snippet=max(snippet, ?) WHERE id=?", (pinned, name, typed, again[0]))
                if typed:  # P13: a snippet is plain text only
                    self.db.execute("DELETE FROM formats WHERE item_id=?", again)
                    self.db.execute("UPDATE items SET thumb=NULL WHERE id=?", again)
            for old_id, mime, data in formats:
                self.db.execute("INSERT INTO formats SELECT ?1, ?2, ?3 WHERE NOT EXISTS "
                                "(SELECT 1 FROM formats WHERE item_id=?1 AND mime=?2) AND NOT EXISTS "
                                "(SELECT 1 FROM items WHERE id=?1 AND snippet=1)", (ids[old_id], mime, data))
        self.deleted.pop()  # only now: after an error the next try still has them
        self.refresh(select=list(ids.values()))
        self.show_hint("Entry restored." if len(items) == 1 else f"{len(items)} entries restored.")

    def clear_history(self):
        """S3: removes all unpinned entries (the caller asks for confirmation)."""
        with self.db:
            count = self.db.execute("DELETE FROM items WHERE pinned=0").rowcount
        self.deleted.clear()  # P23: clearing is final, also for what was deleted before
        log.info("History cleared, %d entries removed", count)
        self.refresh()

    def set_paused(self, paused, minutes=0):
        """S2: stops recording, for some minutes or (0) until resumed; kept across restarts."""
        self.capture()  # copied before the switch but not seen yet: belongs to the state until now
        self.paused = paused
        self.paused_until = int(time.time()) + minutes * 60 if paused and minutes else 0
        self.settings.setValue("paused", paused)
        self.settings.setValue("paused_until", self.paused_until)
        self.settings.sync()
        if self.paused_until:
            self.pause_timer.start()
        else:
            self.pause_timer.stop()
        log.info("Recording %s", self.pause_text() or "resumed")
        self.pause_changed.emit()

    def check_pause(self):
        if time.time() >= self.paused_until:  # noticed up to 1 s late: what is copied in that second is not recorded
            self.set_paused(False)

    def pause_text(self):
        """S2: "paused", "paused until 14:05" or "" for the tray icon and the log."""
        if not self.paused:
            return ""
        return "paused" + time.strftime(" until %H:%M", time.localtime(self.paused_until)) * bool(self.paused_until)

    def contents(self, ids):
        """P22: ([(snippet, text or None)], file paths) of the entries. Paths only if all of them are files; texts is
        None if several entries cannot be pasted together (images, or files and text)."""
        texts, paths, files = [], [], 0
        for item_id in ids:
            row = self.db.execute("SELECT snippet, dect(text), (SELECT dec(data) FROM formats WHERE item_id=items.id "
                                  "AND mime='text/uri-list') FROM items WHERE id=?", (item_id,)).fetchone()
            if row is None:  # trimmed away meanwhile
                continue
            own = local_paths(row[2]) if row[2] is not None else []
            texts.append((row[0], row[1] if row[1] is not None or not own else "\n".join(own)))
            paths += own
            files += bool(own)
        if len(ids) > 1 and (files not in (0, len(texts)) or any(text is None for _, text in texts)):
            return None, []
        return texts, list(dict.fromkeys(paths))

    def paste_text(self, ids):
        """The text these entries paste, joined (P22), with the placeholders of snippets filled in (P15). None if
        there is none, or the user cancelled the dialog for the input fields (P24)."""
        texts, _ = self.contents(ids)
        if texts is None:
            self.show_hint(NOT_TOGETHER)
        if not texts or texts[0][1] is None:
            return None
        inputs = input_fields(text for typed, text in texts if typed)
        if inputs:
            inputs = input_dialog(self, inputs)
            if inputs is None:
                return None
        clip = QApplication.clipboard().text()
        return join_entries([fill_placeholders(text, clip, inputs) if typed else text for typed, text in texts])

    def restore(self, item, plain=False, text=None, files=()):
        """Puts an entry on the clipboard; `text` instead pastes that plain text (P17: edited before pasting; P15:
        built from a snippet; P22: from several entries), `files` that list of files (P22)."""
        try:
            # S1: text built from a secret clipboard ({clipboard}, edited) keeps its password-manager marks
            secrets = secret_marks(QApplication.clipboard().mimeData())
            md = load(self.db, item.data(ID)) if text is None and not files else QMimeData()
            built = text is not None
            if built:
                md.setText(text)
            elif files:
                urls = [QUrl.fromLocalFile(path) for path in files]
                md.setUrls(urls)
                md.setText("\n".join(files))
                if not (MAC or WIN):  # Nemo and Nautilus read this; always "copy", a stored "cut" would move the files
                    md.setData("x-special/gnome-copied-files",
                               b"\n".join([b"copy"] + [url.toEncoded().data() for url in urls]))
            if plain and md.hasText():  # P4; entries without text are pasted unchanged
                text = md.text()
                md = QMimeData()
                md.setText(text)
            for name, value in secrets.items() if built else ():
                md.setData(name, value)
            QApplication.clipboard().setMimeData(md)
        except Exception:
            log.exception("Restoring an entry failed")

    def paste(self, item, plain=False, text=None):
        """Direct paste: entry (P22: or all selected ones; or the edited `text`, then item may be None) to the
        clipboard, give focus back, send the paste keystroke."""
        if item is None and text is None:
            return
        files = []
        if text is None:
            ids = self.group(item)
            if any(self.info.get(item_id, (False, False))[1] for item_id in ids):
                self.show_hint("The files of this entry no longer exist, it cannot be pasted." if len(ids) == 1 else
                               "Files of the selected entries no longer exist, nothing was pasted.")  # H4
                return
            texts, files = self.contents(ids)
            if len(ids) == 1:
                files = []  # one entry is pasted with all its stored formats
            if texts is None or len(ids) > 1 and (plain or not files) or any(typed for typed, _ in texts):
                text, files = self.paste_text(ids), []
                if text is None:  # cannot be pasted together, or cancelled
                    return
        self.restore(item, plain, text, files)
        self.hide()
        if ns_app():
            ns_app().hide_(None)  # macOS only returns focus to the previous app when this app hides
        if self.send_paste:
            QTimer.singleShot(PASTE_DELAY_MS, self.send_keystroke)

    def paste_row(self, row):
        """P5: Alt+n pastes that one entry, whatever is selected."""
        if row < self.list.count():
            self.list.setCurrentRow(row, QItemSelectionModel.SelectionFlag.ClearAndSelect)
            self.paste(self.list.item(row))

    def send_keystroke(self):
        try:
            self.send_paste()
        except Exception:
            log.exception("Sending the paste keystroke failed")

    def paste_plain(self):
        """P26: the second hotkey pastes the current clipboard as plain text and leaves only that text on it. Nothing
        happens with images, files or an empty clipboard."""
        if self.release_timer.isActive():  # X11 repeats a held hotkey
            return
        try:
            self.capture()  # macOS polls: what was copied just now still belongs into the history as it is
            clip = QApplication.clipboard().mimeData()
            if (clip is None or not clip.text() or any(url.isLocalFile() for url in clip.urls())
                    or clip.hasImage() and not clip.hasFormat("text/plain")):  # an image with its address
                return
            md = QMimeData()
            md.setText(clip.text())
            for name, value in secret_marks(clip).items():
                md.setData(name, value)
            # counts as seen: it may be from a pause or deleted, and must not enter the history this way
            self.last = save(self.db, md, self.last, store=False, skip_secrets=self.skip_secrets) or self.last
            QApplication.clipboard().setMimeData(md)
        except Exception:
            log.exception("Pasting without formatting failed")
            return
        self.release_by = time.monotonic() + 3
        self.release_timer.start()

    def paste_when_released(self):
        """P26: the keys of the hotkey are still down, Ctrl+V would arrive as Ctrl+Alt+V."""
        if keys_held():
            if time.monotonic() > self.release_by:
                self.release_timer.stop()
                log.info("Paste without formatting: the keys were held too long, the text is on the clipboard")
            return
        self.release_timer.stop()
        if MAC and QApplication.platformName() == "cocoa":  # not in the offscreen selftest
            update_paste(self)
        if self.send_paste:
            self.send_keystroke()

    def popup(self):
        """Hotkey: show the window at the mouse pointer, kept inside the screen."""
        self.exists.clear()
        if self.locked:
            self.unlock()  # the keyring may be unlocked by now
        for widget in (self.search, self.filter):  # P14/P16: every popup starts with an empty search and "All"
            widget.blockSignals(True)
        self.search.clear()
        self.filter.setCurrentIndex(0)
        for widget in (self.search, self.filter):
            widget.blockSignals(False)
        self.refresh()  # always: files may have been deleted since the last refresh (H4)
        # P1: at the last position if set and still on a screen (a monitor may be unplugged), else at the pointer
        if not (self.open_at == "last" and self.restoreGeometry(self.settings.value("geometry", QByteArray(), type=QByteArray))
                and QApplication.screenAt(self.geometry().center())):
            pos = QCursor.pos()
            geo = (QApplication.screenAt(pos) or QApplication.primaryScreen()).availableGeometry()
            self.move(max(geo.left(), min(pos.x(), geo.right() - self.width())),
                      max(geo.top(), min(pos.y(), geo.bottom() - self.height())))
        self.show_front()
        self.search.setFocus()

    def show_front(self):
        if MAC and QApplication.platformName() == "cocoa":  # not in the offscreen selftest
            update_paste(self)  # may have been allowed or taken away in System Settings meanwhile
        notes = [self.notice] if self.notice else []  # S6: locked history or a history moved aside
        notes += [PASTE_HINT] if self.send_paste is None else []  # P7
        self.hint.setText("\n".join(notes))
        self.hint.setVisible(bool(notes))
        if not self.locked:
            self.notice = None  # "moved aside" is shown once, "locked" until the history opens
        if ns_app():
            ns_app().activateIgnoringOtherApps_(True)  # a background app cannot raise its window otherwise
        self.show()
        self.raise_()
        self.activateWindow()
        if WIN and QApplication.platformName() == "windows":  # not in the offscreen selftest
            force_foreground(int(self.winId()))


def hotkey_text(spec):
    """P1: a hotkey for people: "<cmd>+<alt>+v" -> "Win+Alt+V"."""
    names = []
    for part in re.findall(r"<[^>]+>|[^+]|\+$", spec):  # the key itself may be a plus sign
        if part in MODIFIERS:
            names.append(MODIFIERS[part][1])
        else:  # "ß".upper() is "SS"
            names.append(part if part == "ß" else part.strip("<>").capitalize())
    return "+".join(names)


def hotkey_from_event(event):
    """P1: the hotkey of a Qt key press in pynput syntax, None if the key cannot be used as one.
    shortcut: non-Latin layouts on Linux and Windows: this reports the Latin letter, pynput the other one, so such a
    hotkey does not fire; take the letter from the keysym or scan code if users need it."""
    key, held, Mod = event.key(), event.modifiers(), Qt.KeyboardModifier
    if Qt.Key.Key_F1 <= key <= Qt.Key.Key_F12:
        name = f"<f{key - Qt.Key.Key_F1 + 1}>"
    else:
        if held & Mod.KeypadModifier:  # pynput has other codes for the number pad
            return None
        if WIN:  # pynput compares the character without Shift there, on Linux the one with Shift
            import ctypes
            key = ctypes.windll.user32.MapVirtualKeyW(event.nativeVirtualKey(), 2)  # MAPVK_VK_TO_CHAR, dead keys: bit 31
        name = chr(key).lower() if 0x20 < key < 0x110000 else ""
        if len(name) != 1 or not name.isprintable():
            return None
    # Qt swaps them on macOS: Control is the Cmd key there and Meta the Control key
    flags = {"<cmd>": Mod.ControlModifier if MAC else Mod.MetaModifier,
             "<ctrl>": Mod.MetaModifier if MAC else Mod.ControlModifier, "<alt>": Mod.AltModifier, "<shift>": Mod.ShiftModifier}
    return "+".join([part for part in MODIFIERS if held & flags[part]] + [name])


def hotkey_problem(spec):
    """P1: why a recorded hotkey is refused, or None."""
    if spec is None:
        return "This key cannot be used, take a letter, digit, sign or F1 to F12."
    if spec in RESERVED:
        return f"{hotkey_text(spec)} is needed for copy and paste."
    if not re.search(r"<(cmd|ctrl|alt|f\d+)>", spec):
        names = [MODIFIERS[part][1] for part in ("<ctrl>", "<alt>", "<cmd>")]
        return f"{hotkey_text(spec)} is used for typing. Add {names[0]}, {names[1]} or {names[2]}."
    return None


def same_keys(spec, other):
    """P26: the same hotkey, however it was typed: "<shift>+<ctrl>+K" is "<ctrl>+<shift>+k"."""
    return set(spec.lower().split("+")) == set(other.lower().split("+"))


def keys_held():
    """P26: whether a key that disturbs Ctrl+V is down right now, also while another app has the focus: Ctrl, Alt, Shift
    or Cmd/Win, on X11 also V, because the system drops the press of a key that is already down."""
    if WIN:  # Qt's answer is only up to date for the active window there
        import ctypes
        return any(ctypes.windll.user32.GetAsyncKeyState(vk) & 0x8000 for vk in (0x10, 0x11, 0x12, 0x5B, 0x5C))
    Mod = Qt.KeyboardModifier
    if QApplication.queryKeyboardModifiers() & (Mod.ShiftModifier | Mod.ControlModifier | Mod.AltModifier | Mod.MetaModifier):
        return True
    if QApplication.platformName() != "xcb":
        return False
    try:
        from Xlib import XK, display
        screen = display.Display()
        try:
            code = screen.keysym_to_keycode(XK.XK_v)
            return bool(screen.query_keymap()[code // 8] >> code % 8 & 1)
        finally:
            screen.close()
    except Exception as e:  # then paste right away
        log.warning("Reading the pressed keys failed: %r", e)
        return False


class HotkeyEdit(QLineEdit):
    """P1: records a hotkey. After a click or Tab it waits for the first usable combination; Esc keeps the old one.
    An empty `spec` means no hotkey (P26)."""
    HINT = "To change a hotkey, click its field and press the keys."
    MODIFIER_KEYS = (Qt.Key.Key_Control, Qt.Key.Key_Shift, Qt.Key.Key_Alt, Qt.Key.Key_Meta, Qt.Key.Key_AltGr,
                     Qt.Key.Key_Super_L, Qt.Key.Key_Super_R, Qt.Key.Key_CapsLock, Qt.Key.Key_NumLock)

    def __init__(self, spec, code, hint, name="Hotkey", other=None):
        super().__init__(readOnly=True, accessibleName=name)
        self.hint = hint  # label for the instruction or the reason of a refusal
        self.other = other  # P26: the field of the other hotkey, both must differ
        self.set(spec, code)

    def take(self, spec, code):
        """Sets a hotkey the user chose, or tells why not."""
        problem = hotkey_problem(spec)
        if not problem and self.other and same_keys(spec, self.other.spec):
            problem = f"{hotkey_text(spec)} is already the other hotkey."
        if problem:
            self.hint.setText(problem)
        else:
            self.set(spec, code)

    def set(self, spec, code):
        self.spec, self.code = spec, code
        self.stop()

    def start(self):
        self.recording = True
        self.setPlaceholderText("Press the keys, Esc cancels")
        self.clear()

    def stop(self):
        self.recording = False
        self.setPlaceholderText("None")
        self.setText(hotkey_text(self.spec))
        self.hint.setText(self.HINT)

    def focusInEvent(self, event):
        super().focusInEvent(event)
        if event.reason() in (Qt.FocusReason.TabFocusReason, Qt.FocusReason.BacktabFocusReason):
            self.start()  # not when the user only comes back from another window

    def focusOutEvent(self, event):
        super().focusOutEvent(event)
        if self.recording:
            self.stop()

    def mousePressEvent(self, event):
        super().mousePressEvent(event)
        self.start()  # again, the field may still have the focus

    def event(self, event):
        if event.type() == QEvent.Type.ShortcutOverride and self.recording:
            event.accept()  # the keys come here, not to a shortcut of the dialog
            return True
        return super().event(event)

    def keyPressEvent(self, event):
        if event.isAutoRepeat():
            return  # Esc held a moment too long must not close the dialog
        if not self.recording:
            super().keyPressEvent(event)  # Enter and Esc reach the dialog
        elif event.key() == Qt.Key.Key_Escape:
            self.stop()
        elif event.key() not in self.MODIFIER_KEYS:
            self.take(hotkey_from_event(event), event.nativeVirtualKey())


def hotkey_matcher(keyboard, spec, emit, canonical):
    """P1: the press and release callbacks for a pynput listener, like its GlobalHotKeys (ValueError on a bad hotkey), but
    right on X11, where a key arrives as the character it has with Shift: "!" is pressed, "1" released if Shift went
    first. pynput would keep the "!" and fire on Ctrl+Shift alone. Alt with Shift held arrives as Meta. Unlike pynput it
    does not fire with further modifiers held: F4 is not Alt+F4."""
    keys, Key = keyboard.HotKey.parse(spec), keyboard.Key
    plain = [key for key in keys if isinstance(key, keyboard.KeyCode)]
    codes = {Key.cmd: (0x5B, 0x5C), Key.ctrl: (0x11,), Key.alt: (0x12,), Key.shift: (0x10,)}  # Windows key codes
    allowed, held = set(keys), set()
    if plain and plain[-1].char and not plain[-1].char.isalnum():
        allowed.add(Key.shift)  # "<ctrl>+!" typed in before 1.5.0: the sign itself needs Shift

    def exact():
        down = held
        if WIN:  # ask the system: after Win+L the release goes to the lock screen and never arrives here
            import ctypes
            down = {key for key, vks in codes.items() if any(ctypes.windll.user32.GetAsyncKeyState(vk) & 0x8000 for vk in vks)}
        if down <= allowed:
            emit()
    hotkey = keyboard.HotKey(keys, exact)

    def known(key):
        if not WIN and getattr(key, "vk", None) in (0xFFE7, 0xFFE8):  # Meta_L, Meta_R
            return keyboard.Key.alt
        return canonical(key)

    def press(key, injected=False):  # older pynput versions pass no second argument
        if not injected:
            key = known(key)
            if key in codes:
                held.add(key)
            hotkey.press(key)

    def release(key, injected=False):
        if not injected:
            key = known(key)
            held.discard(key)
            for one in plain if isinstance(key, keyboard.KeyCode) else [key]:
                hotkey.release(one)
    return press, release


def hotkey_pynput(win, hotkeys):
    """Linux/X11 and Windows: listener thread for the hotkeys (see start_hotkey) and paste keystroke (XTest, SendInput)
    via pynput. Returns the paste function. Windows: neither reaches windows that run as administrator (UIPI)."""
    from pynput import keyboard
    matchers = [hotkey_matcher(keyboard, spec, signal.emit, lambda key: listener.canonical(key))
                for spec, _, signal in hotkeys]

    def on_press(key, injected=False):
        for press, _ in matchers:
            press(key, injected)

    def on_release(key, injected=False):
        for _, release in matchers:
            release(key, injected)
    listener = keyboard.Listener(on_press=on_press, on_release=on_release)
    listener.daemon = True
    listener.start()
    win.hotkey_off = listener.stop
    kb = keyboard.Controller()

    def send_paste():
        if not WIN and paste_in_terminal():
            return
        with kb.pressed(keyboard.Key.ctrl):
            kb.tap("v")
    return send_paste


def is_terminal(wm_class):
    """P7: True if WM_CLASS (instance, class) or None names a terminal of TERMINALS."""
    return not TERMINALS.isdisjoint(name.lower() for name in wm_class or ())


def paste_in_terminal():
    """P7: sends Ctrl+Shift+V if a Linux terminal (see TERMINALS) is the active window. Returns False if not, or if
    the window cannot be determined; the caller then sends the normal Ctrl+V."""
    try:
        from Xlib import X, XK, display
        from Xlib.ext import xtest
        screen = display.Display()
        try:
            active = screen.screen().root.get_full_property(screen.intern_atom("_NET_ACTIVE_WINDOW"), X.AnyPropertyType)
            if not active or not active.value[0]:
                return False
            if not is_terminal(screen.create_resource_object("window", active.value[0]).get_wm_class()):
                return False
            keys = [screen.keysym_to_keycode(key) for key in (XK.XK_Control_L, XK.XK_Shift_L, XK.XK_v)]
            if not all(keys):  # no V on this keyboard layout
                return False
            for event, codes in ((X.KeyPress, keys), (X.KeyRelease, keys[::-1])):
                for code in codes:
                    xtest.fake_input(screen, event, code)
            screen.sync()
            return True
        finally:
            screen.close()
    except Exception as e:  # e.g. the window closed meanwhile
        log.warning("Terminal detection failed: %r", e)
        return False


def hotkey_mac(win, hotkeys):
    """macOS: registers the hotkeys (see start_hotkey) with the system (Carbon, on the main thread). It needs no
    permission, because the app never sees other keys, and the front app does not get them (many use Cmd+Shift+V
    themselves).

    pynput is not used here: its listener thread and controller query the keyboard layout
    concurrently, which crashed Python (segfault in keycode_context)."""
    import ctypes
    from ctypes import POINTER, byref, c_int32, c_uint32, c_ulong, c_void_p

    class Pair(ctypes.Structure):  # EventTypeSpec (class, kind) and EventHotKeyID (signature, id)
        _fields_ = [("first", c_uint32), ("second", c_uint32)]
    if win.hotkey_parts is None:  # once: a second handler would open the picker twice
        carbon = ctypes.CDLL("/System/Library/Frameworks/Carbon.framework/Carbon")
        callback = ctypes.CFUNCTYPE(c_int32, c_void_p, c_void_p, c_void_p)
        carbon.GetApplicationEventTarget.argtypes = []
        carbon.GetApplicationEventTarget.restype = c_void_p
        carbon.InstallEventHandler.argtypes = [c_void_p, callback, c_ulong, c_void_p, c_void_p, POINTER(c_void_p)]
        carbon.GetEventParameter.argtypes = [c_void_p, c_uint32, c_uint32, c_void_p, c_ulong, c_void_p, c_void_p]

        @callback
        def on_hotkey(call, event, data):
            which = Pair(0, 1)
            # kEventParamDirectObject "----", typeEventHotKeyID "hkid": the id given to RegisterEventHotKey
            carbon.GetEventParameter(event, 0x2D2D2D2D, 0x686B6964, None, ctypes.sizeof(which), None, byref(which))
            QTimer.singleShot(0, win.paste_plain if which.second == 2 else win.popup)  # P26: the second one
            return 0
        pressed = Pair(0x6B657962, 5)  # kEventClassKeyboard "keyb", kEventHotKeyPressed
        status = carbon.InstallEventHandler(carbon.GetApplicationEventTarget(), on_hotkey, 1, byref(pressed), None,
                                            byref(c_void_p()))
        if status:
            raise RuntimeError(f"InstallEventHandler: error {status}")
        win.hotkey_parts = carbon, on_hotkey  # keep it alive: macOS calls it
    carbon, registered = win.hotkey_parts[0], []
    carbon.RegisterEventHotKey.argtypes = [c_uint32, c_uint32, Pair, c_void_p, c_uint32, POINTER(c_void_p)]
    carbon.UnregisterEventHotKey.argtypes = [c_void_p]
    win.hotkey_off = lambda: sum(abs(carbon.UnregisterEventHotKey(ref)) for ref in registered)  # 0 = no error
    for number, (spec, code, _) in enumerate(hotkeys, 1):
        modifiers, ref = sum(flag for part, (flag, _) in MODIFIERS.items() if part in spec), c_void_p()
        # the id is any pair unique in this app
        status = carbon.RegisterEventHotKey(code, modifiers, Pair(0x436C6970, number),
                                            carbon.GetApplicationEventTarget(), 0, byref(ref))
        if status:
            raise RuntimeError(f"RegisterEventHotKey: error {status}")
        registered.append(ref)


def paste_mac():
    """macOS: sends Cmd+V. Without the permission (mac_permission) macOS drops it silently."""
    import Quartz
    for down in (True, False):
        event = Quartz.CGEventCreateKeyboardEvent(None, MAC_KEY_V, down)
        Quartz.CGEventSetFlags(event, Quartz.kCGEventFlagMaskCommand)
        Quartz.CGEventPost(Quartz.kCGHIDEventTap, event)


def stop_hotkey(win):
    """Switches the global hotkeys off. Returns True if one was active."""
    off, win.hotkey_off = win.hotkey_off, None
    if off:
        off()
    return off is not None


def start_hotkey(win):
    """Sets up the global hotkeys (the one for the picker, then P26 if set) and the paste keystroke (win.send_paste,
    None: the user pastes). Returns the ones that do not work, [] if all is well."""
    both = [(win.hotkey_spec, win.hotkey_code, win.hotkey)]
    if win.plain_spec:
        both.append((win.plain_spec, win.plain_code, win.plain_hotkey))
    for wanted in (both, both[:1], both[1:]) if len(both) > 1 else (both,):  # one that fails must not stop the other
        stop_hotkey(win)
        win.send_paste = None
        try:
            for spec, _, _ in wanted:  # looser than hotkey_problem(): hotkeys typed in before 1.5.0 stay valid
                if not re.search(r"<(ctrl|alt|cmd|shift|f\d+)>", spec):
                    raise ValueError(f"{spec} needs a modifier (<ctrl>, <alt>, <cmd> or <shift>), else typing triggers it")
            if len(wanted) > 1 and same_keys(win.hotkey_spec, win.plain_spec):  # settings.ini edited by hand
                raise ValueError("both hotkeys are the same")
            if MAC:
                hotkey_mac(win, wanted)  # works without the permission, which is only for pasting
                log.info("Direct paste: %s", "allowed" if update_paste(win) else "missing")
            else:
                win.send_paste = hotkey_pynput(win, wanted)
            log.info("Global hotkey %s active", " and ".join(spec for spec, _, _ in wanted))
            return [hotkey[0] for hotkey in both if hotkey not in wanted]
        except Exception as e:  # library missing, no X display reachable, or invalid hotkey setting
            log.warning("Global hotkey %s unavailable: %s", " and ".join(spec for spec, _, _ in wanted), e)
    stop_hotkey(win)
    log.warning("No global hotkey is active, open the window from the tray icon")
    return [hotkey[0] for hotkey in both]


def mac_permission(request=False):
    """O9: whether macOS lets this program send Cmd+V. request=True also asks for it: macOS shows its prompt.
    shortcut: since macOS 27.3 this is also True if the user allowed single apps only, and pasting into others is
    dropped silently; query the front app (AXUIElement) before pasting if users stumble over it."""
    import ctypes
    import objc
    from Foundation import NSDictionary
    lib = ctypes.CDLL("/System/Library/Frameworks/ApplicationServices.framework/ApplicationServices")
    lib.AXIsProcessTrustedWithOptions.restype = ctypes.c_bool
    lib.AXIsProcessTrustedWithOptions.argtypes = [ctypes.c_void_p]
    options = NSDictionary.dictionaryWithDictionary_({"AXTrustedCheckOptionPrompt": request})
    return lib.AXIsProcessTrustedWithOptions(objc.pyobjc_id(options))


def update_paste(win, check=mac_permission):
    """macOS: switches direct paste on or off as the permission says and returns it."""
    allowed = check()
    if allowed != (win.send_paste is not None):
        log.info("Direct paste changed to %s", "allowed" if allowed else "missing")
    win.send_paste = paste_mac if allowed else None
    return allowed


def restart_command(db=None):
    """O9: starts Clipboard again. The app goes through `open`, so macOS checks the permissions of the app and not
    those of the process that started it."""
    command = autostart_command(db)
    bundle, inside, _ = command[0].partition("/Contents/MacOS/")
    if not (inside and bundle.endswith(".app") and getattr(sys, "frozen", False)):
        return command
    return ["open", "-n", bundle] + (["--args"] + command[1:] if command[1:] else [])


def permission_window(win, only_missing=False, check=mac_permission):
    """O9 macOS: the permission for direct paste with its status and a button to its settings page. The status
    refreshes every 2 s and switches direct paste on or off. only_missing (at start): opens only if it is missing and
    the user has not switched the window off. Returns True if it is open. Not modal: the picker stays usable."""
    if only_missing and (check() or not win.settings.value("ask_permission", True, type=bool)):
        return False
    if win.permissions is not None:
        win.permissions.reject()  # stops its timer
    win.permissions = dialog = QDialog()  # without a parent: the picker may be hidden
    dialog.setWindowTitle("Clipboard permissions")
    form = QFormLayout(dialog)
    who = "Clipboard" if getattr(sys, "frozen", False) else "the program that runs Clipboard (e.g. Terminal)"
    form.addRow(QLabel(f"macOS must allow {who} to paste into other apps. This is optional: without it the hotkey "
                       f"{hotkey_text(win.hotkey_spec)} still works, you select an entry and press Cmd+V yourself.", wordWrap=True))
    paste, button = QLabel(objectName="paste"), QPushButton("Open settings")
    # not verified on macOS 27.3: it may open the page "Accessibility" there, so the text below names the right one
    button.clicked.connect(lambda: subprocess.Popen(
        ["open", "x-apple.systempreferences:com.apple.preference.security?Privacy_Accessibility"]))
    form.addRow(paste, button)
    state = QLabel(wordWrap=True, objectName="state")
    form.addRow(state)
    ask = QCheckBox("Show this window at start while it is missing",
                    checked=win.settings.value("ask_permission", True, type=bool))
    ask.toggled.connect(lambda on: win.settings.setValue("ask_permission", on))
    form.addRow(ask)
    buttons = QDialogButtonBox()
    restart = buttons.addButton("Restart Clipboard", QDialogButtonBox.ButtonRole.ActionRole)
    later = buttons.addButton("Later", QDialogButtonBox.ButtonRole.RejectRole)
    buttons.rejected.connect(dialog.reject)
    form.addRow(buttons)

    def restart_app():
        win.restart = True  # main() starts it again after this instance has stopped
        QApplication.quit()
    restart.clicked.connect(restart_app)
    last = []

    def update():
        allowed = update_paste(win, check)
        if last == [allowed]:
            return
        last[:] = [allowed]
        paste.setText("✓ Direct paste: allowed" if allowed else "✗ Direct paste: missing")
        state.setText(
            "Direct paste is on. If you allowed single apps only, it works just there; elsewhere press Cmd+V. If it "
            "does not work at all, restart Clipboard." if allowed else
            f"In System Settings > Privacy & Security, add {who} with + or switch it on in the list\n"
            "• System & App Protection Override (macOS 27.3 or later)\n"
            "• Device Control and Data Access (macOS 27.0 to 27.2)\n"
            "• Accessibility (macOS 26 or older)\n"
            "If the button opens another page, go back to Privacy & Security and choose the one above.\n"
            "On 27.3, \"Choose Apps\" limits it to the apps you pick; the full override lets it control the whole Mac.\n"
            "If it is on there but missing here, restart Clipboard. If that does not help, e.g. after an update, "
            "remove it with the minus button and add it again (see README).")
        later.setText("Close" if allowed else "Later")
    timer = QTimer(dialog, interval=2000, timeout=update)
    dialog.finished.connect(timer.stop)
    update()
    timer.start()
    if not last[0] and MAC:
        check(request=True)
    if ns_app():
        ns_app().activateIgnoringOtherApps_(True)
    dialog.show()
    dialog.raise_()
    dialog.activateWindow()
    return True


def autostart_file():
    """O2: the per-user login item this app creates (XDG autostart on Linux, LaunchAgent on macOS, on Windows the
    value "Clipboard" under HKEY_CURRENT_USER\\...\\Run, written as key path plus value name)."""
    if WIN:
        return r"Software\Microsoft\Windows\CurrentVersion\Run\Clipboard"
    if MAC:
        return os.path.expanduser("~/Library/LaunchAgents/local.clipboard.plist")
    config = QStandardPaths.writableLocation(QStandardPaths.StandardLocation.GenericConfigLocation)
    return os.path.join(config, "autostart", "clipboard.desktop")


def desktop_quote(arg):
    """Quotes one argument for an Exec line (Desktop Entry spec: escape \\ " ` $, then \\ again, % as %%)."""
    for char in '\\"`$':
        arg = arg.replace(char, "\\" + char)
    return '"' + arg.replace("\\", "\\\\").replace("%", "%%") + '"'


def autostart_command(db=None):
    """Same interpreter, script and database as this start; a packaged app (PyInstaller) is its own executable."""
    program = [sys.executable] if getattr(sys, "frozen", False) else [sys.executable, os.path.abspath(__file__)]
    return program + (["--db", os.path.abspath(db)] if db else [])


def autostart_on(path=None):
    """O2: True if the login item exists."""
    path = path or autostart_file()
    if not WIN:
        return os.path.exists(path)
    import winreg
    key, name = path.rsplit("\\", 1)
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, key) as handle:
            winreg.QueryValueEx(handle, name)
        return True
    except OSError:
        return False


def set_autostart(on, path=None, db=None):
    """Creates or removes the login item; it starts this interpreter with this script (and --db if given)."""
    path = path or autostart_file()
    if WIN:
        import winreg
        key, name = path.rsplit("\\", 1)
        with winreg.CreateKey(winreg.HKEY_CURRENT_USER, key) as handle:
            if on:  # shortcut: from source python.exe opens a console at login, the packaged Clipboard.exe does not
                winreg.SetValueEx(handle, name, 0, winreg.REG_SZ, subprocess.list2cmdline(autostart_command(db)))
            elif autostart_on(path):
                winreg.DeleteValue(handle, name)
        log.info("Autostart %s: HKEY_CURRENT_USER\\%s", "on" if on else "off", path)
        return
    if not on:
        if os.path.exists(path):
            os.remove(path)
        log.info("Autostart off")
        return
    command = autostart_command(db)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if MAC:
        with open(path, "wb") as f:
            plistlib.dump({"Label": "local.clipboard", "ProgramArguments": command, "RunAtLoad": True}, f)
    else:
        with open(path, "w", encoding="utf-8") as f:
            f.write(f'[Desktop Entry]\nType=Application\nName=Clipboard\nComment=Clipboard history\n'
                    f'Exec={" ".join(map(desktop_quote, command))}\nX-GNOME-Autostart-enabled=true\n')
    log.info("Autostart on: %s", path)


def show_message(parent, text, skipped=(), icon=QMessageBox.Icon.Information):
    """P25: a message with file names or paths in it, which must not be read as HTML, and the `skipped` ones as
    (name, reason) below it."""
    lines = [f"{name}: {reason}" for name, reason in skipped]
    details = "\n".join(lines) if len(lines) > 10 else ""  # scrolls, a long message would not fit the screen
    if details:
        lines[10:] = [f"... and {len(lines) - 10} more"]
    box = QMessageBox(icon, "Clipboard", "\n".join([text, "", *lines]).strip(), parent=parent)
    box.setTextFormat(Qt.TextFormat.PlainText)
    box.setDetailedText(details)
    box.exec()


def snippet_dialog(win, item_id=None):
    """P13: name and text of a new snippet (item_id None) or of an existing one. Returns the saved id or None.
    A refused text (empty, too large, already another entry) shows the reason and keeps the dialog open."""
    dialog = QDialog(win)
    dialog.setWindowTitle("New snippet" if item_id is None else "Edit snippet")
    dialog.resize(480, 320)
    form = QFormLayout(dialog)
    name, text = QLineEdit(maxLength=MAX_NAME), QPlainTextEdit()
    if item_id is not None:
        row = win.db.execute("SELECT dect(name), dect(text) FROM items WHERE id=?", (item_id,)).fetchone()
        if row is None:  # deleted meanwhile
            return None
        name.setText(row[0] or "")
        text.setPlainText(row[1] or "")
    shown = text.toPlainText()  # may differ from the stored text (nbsp, \r\n); a name-only edit keeps the original
    error =QLabel(wordWrap=True, objectName="error")
    error.hide()
    form.addRow("Name", name)
    form.addRow("Text", text)
    form.addRow(error)
    buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Save | QDialogButtonBox.StandardButton.Cancel)
    form.addRow(buttons)
    saved = []

    def save_and_close():
        try:
            untouched = item_id is not None and text.toPlainText() == shown  # not isModified(): undo counts too
            saved.append(save_snippet(win.db, None if untouched else text.toPlainText(), name.text(), item_id,
                                      win.max_bytes))
        except (ValueError, sqlite3.Error) as e:  # e.g. disk full: the typed text must not get lost
            if isinstance(e, sqlite3.Error):
                log.error("Saving a snippet failed: %s", e)
            error.setText(str(e))
            error.show()
            return
        dialog.accept()
    buttons.accepted.connect(save_and_close)
    buttons.rejected.connect(dialog.reject)  # Esc too
    for keys in ("Ctrl+Return", "Ctrl+Enter"):  # Cmd on macOS
        QShortcut(QKeySequence(keys), dialog).activated.connect(save_and_close)
    text.setFocus()
    if ns_app():
        ns_app().activateIgnoringOtherApps_(True)  # opened from the tray, a background app's dialog stays behind
    dialog.exec()
    return saved[0] if saved else None


def edit_dialog(win, text):
    """P17: the text to paste, editable once. Returns the edited text (Paste or Ctrl/Cmd+Enter) or None (Esc)."""
    dialog = QDialog(win)
    dialog.setWindowTitle("Edit and paste")
    dialog.resize(480, 320)
    layout = QVBoxLayout(dialog)
    editor = QPlainTextEdit()
    editor.setPlainText(text)
    buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Cancel)
    buttons.addButton(QPushButton("Paste"), QDialogButtonBox.ButtonRole.AcceptRole)
    layout.addWidget(editor)
    layout.addWidget(buttons)
    buttons.accepted.connect(dialog.accept)
    buttons.rejected.connect(dialog.reject)  # Esc too
    for keys in ("Ctrl+Return", "Ctrl+Enter"):  # Cmd on macOS
        QShortcut(QKeySequence(keys), dialog).activated.connect(dialog.accept)
    editor.setFocus()
    return editor.toPlainText() if dialog.exec() else None


def input_dialog(win, fields):
    """P24: asks for the input fields (name -> default, a choice list if it has a "|"). Returns name -> value (Enter)
    or None (Esc)."""
    dialog = QDialog(win)
    dialog.setWindowTitle("Fill in snippet")
    dialog.setMinimumWidth(400)
    form = QFormLayout(dialog)
    edits = {}
    for name, default in fields.items():
        if "|" in default:
            edits[name] = QComboBox(accessibleName=name)
            edits[name].addItems(dict.fromkeys(choice.strip() for choice in default.split("|")))
        else:
            edits[name] = QLineEdit(default, accessibleName=name)
        form.addRow(QLabel(name, textFormat=Qt.TextFormat.PlainText), edits[name])
    buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Cancel)
    paste = QPushButton("Paste")
    buttons.addButton(paste, QDialogButtonBox.ButtonRole.AcceptRole)
    paste.setDefault(True)  # Enter in a field
    form.addRow(buttons)
    buttons.accepted.connect(dialog.accept)
    buttons.rejected.connect(dialog.reject)  # Esc too
    first = next(iter(edits.values()))
    first.setFocus()
    if isinstance(first, QLineEdit):
        first.selectAll()
    return {name: edit.text() if isinstance(edit, QLineEdit) else edit.currentText()
            for name, edit in edits.items()} if dialog.exec() else None


def settings_dialog(win):
    """O1: history size, size limit, hotkeys and autostart. Values apply at once and are kept in settings.ini."""
    def store_hotkeys(spec, code, plain_spec, plain_code):
        win.settings.setValue("hotkey", spec)
        win.settings.setValue("plain_hotkey", plain_spec)
        if MAC:
            win.settings.setValue("hotkey_keycode", code)
            win.settings.setValue("plain_hotkey_keycode", plain_code)
    for dialog in win.findChildren(QDialog, "settings"):
        if dialog.isVisible():  # the tray menu may still work: a second one would overwrite the values of the first
            dialog.raise_()
            dialog.activateWindow()
            return
    dialog = QDialog(win, objectName="settings")
    dialog.setWindowTitle("Clipboard settings")
    form = QFormLayout(dialog)
    size = QSpinBox(minimum=100, maximum=MAX_ITEMS, value=win.max_items)
    limit = QSpinBox(minimum=1, maximum=200, value=win.max_bytes // (1024 * 1024), suffix=" MB")
    hint = QLabel()
    hotkey = HotkeyEdit(win.hotkey_spec, win.hotkey_code, hint)
    reset = QPushButton("Reset to default", autoDefault=False)
    reset.clicked.connect(lambda: hotkey.take(HOTKEY, MAC_KEY_V))
    hotkey_row = QHBoxLayout()
    hotkey_row.addWidget(hotkey, 1)
    hotkey_row.addWidget(reset)
    plain = HotkeyEdit(win.plain_spec, win.plain_code, hint, "Paste without formatting", hotkey)  # P26
    hotkey.other = plain
    remove = QPushButton("Remove", autoDefault=False)
    remove.clicked.connect(lambda: plain.set("", MAC_KEY_V))
    plain_row = QHBoxLayout()
    plain_row.addWidget(plain, 1)
    plain_row.addWidget(remove)
    autostart = QCheckBox(checked=autostart_on())
    secrets = QCheckBox(checked=win.skip_secrets)  # S1
    secrets.setToolTip("Password managers such as KeePassXC or 1Password mark copied passwords")
    open_at = QComboBox()  # P1
    open_at.addItems(["mouse pointer", "last position"])
    open_at.setCurrentIndex(win.open_at == "last")
    form.addRow("History size (entries)", size)
    form.addRow("Size limit per entry", limit)
    form.addRow("Hotkey", hotkey_row)
    form.addRow("Hotkey: paste without formatting", plain_row)
    form.addRow(hint)
    form.addRow("Start at login", autostart)
    form.addRow("Skip passwords from password managers", secrets)
    form.addRow("Open at", open_at)
    snippets_row = QHBoxLayout()  # P25: both act at once, whether the dialog ends with OK or Cancel
    for title, work in (("Export all...", win.export_dialog), ("Import...", win.import_dialog)):
        button = QPushButton(title, autoDefault=False)
        button.clicked.connect(lambda _, work=work: work(dialog))
        snippets_row.addWidget(button)
    form.addRow("Snippets", snippets_row)
    buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel)
    buttons.accepted.connect(dialog.accept)
    buttons.rejected.connect(dialog.reject)
    form.addRow(buttons)
    was_active = stop_hotkey(win)  # else pressing the current hotkey opens the picker instead of reaching the field
    if not dialog.exec():
        if was_active:
            start_hotkey(win)
        return
    old = (win.hotkey_spec, win.hotkey_code), (win.plain_spec, win.plain_code)
    win.settings.setValue("history_size", size.value())
    win.settings.setValue("max_entry_mb", limit.value())
    win.settings.setValue("skip_secrets", secrets.isChecked())
    win.settings.setValue("open_at", "last" if open_at.currentIndex() else "mouse")
    store_hotkeys(hotkey.spec, hotkey.code, plain.spec, plain.code)
    win.settings.sync()
    win.load_settings()
    log.info("Settings saved: history size %d, size limit %d MB, hotkey %s, paste without formatting %s, "
             "skip passwords %s, open at %s", win.max_items, limit.value(), win.hotkey_spec, win.plain_spec or "none",
             win.skip_secrets, win.open_at)
    new = (win.hotkey_spec, win.hotkey_code), (win.plain_spec, win.plain_code)
    failed = start_hotkey(win) if new != old or was_active else []
    refused = [after[0] for before, after in zip(old, new) if after != before and after[0] in failed]
    if refused:  # back to the previous one, a valid change of the other hotkey stays
        first, second = (before if after[0] in refused else after for before, after in zip(old, new))
        if same_keys(first[0], second[0]):  # the other one took over the previous keys
            first, second = old
        store_hotkeys(*first, *second)
        win.load_settings()
        start_hotkey(win)
        QMessageBox.warning(win, "Clipboard", f"{' and '.join(map(hotkey_text, refused))} cannot be used as a hotkey, the "
                                              f"previous setting stays.{'' if win.hotkey_off else ' No hotkey is active.'} "
                                              "Details in clipboard.log.")
    if autostart.isChecked() != autostart_on():
        try:
            set_autostart(autostart.isChecked(), db=win.db_arg)
        except OSError as e:
            log.error("Changing autostart failed: %s", e)
            QMessageBox.warning(win, "Clipboard", f"Changing autostart failed: {e}")


def apply_look(app):
    """P12: Fusion with rounded styling, follows the system light/dark setting, keeps the system accent colour."""
    app.setStyle("Fusion")
    app.setWindowIcon(app_icon(app))
    def update(*_):
        # Only a light platform palette in dark mode is replaced (Linux themes without a dark palette); macOS and
        # GTK supply dark ones themselves, and a palette set by the app would stop Qt from following the system.
        # shortcut: on Linux the dark setting is only known through the desktop portal or the GTK theme;
        # without them Qt reports "Unknown" and the light palette stays, set QT_QPA_PLATFORMTHEME=gtk3 then
        dark = app.styleHints().colorScheme() == Qt.ColorScheme.Dark
        if update.replaced and not dark:
            app.setPalette(QPalette())  # empty palette = back to the platform's own, which follows the system again
            update.replaced = False
        elif (not MAC and not update.replaced and dark
              and app.palette().color(QPalette.ColorRole.Window).lightness() > 128):
            palette = QPalette(app.palette())  # keeps the platform's accent (highlight) colour
            for role, value in ((QPalette.ColorRole.Window, "#202124"), (QPalette.ColorRole.Base, "#2b2c2f"),
                                (QPalette.ColorRole.AlternateBase, "#323336"), (QPalette.ColorRole.Button, "#2f3033"),
                                (QPalette.ColorRole.Text, "#e8e8e8"), (QPalette.ColorRole.WindowText, "#e8e8e8"),
                                (QPalette.ColorRole.ButtonText, "#e8e8e8"), (QPalette.ColorRole.Mid, "#55575b"),
                                (QPalette.ColorRole.Midlight, "#3c3d41"), (QPalette.ColorRole.PlaceholderText, "#9a9a9a"),
                                (QPalette.ColorRole.ToolTipBase, "#2b2c2f"), (QPalette.ColorRole.ToolTipText, "#e8e8e8")):
                palette.setColor(role, QColor(value))
            app.setPalette(palette)
            update.replaced = True
        app.setStyleSheet(STYLE)  # again, so palette(...) in the style sheet takes the new colours
    update.replaced = False
    update()
    app.styleHints().colorSchemeChanged.connect(update)


def app_icon(app):
    """The own icon (clipboard.svg next to the script), or a theme icon if Qt's SVG support is missing."""
    icon = QIcon(ICON_FILE)
    if icon.pixmap(32, 32).isNull():
        icon = QIcon.fromTheme("edit-paste", app.style().standardIcon(QStyle.StandardPixmap.SP_FileDialogDetailedView))
    return icon


def setup_tray(app, win):
    """P10, S2, S3: tray icon with Show, Pause recording, Clear history, Quit."""
    style = app.style()
    icons = (app_icon(app), style.standardIcon(QStyle.StandardPixmap.SP_MediaPause))
    tray = QSystemTrayIcon(app)
    menu = QMenu()
    menu.addAction("Show", win.show_front)
    menu.addAction("New snippet...", lambda: win.edit_snippet(None))
    resume = menu.addAction("Resume recording", lambda: win.set_paused(False))
    pause = menu.addMenu("Pause recording")
    for title, minutes in (("15 minutes", 15), ("1 hour", 60), ("Until I resume", 0)):
        pause.addAction(title, lambda *_, minutes=minutes: win.set_paused(True, minutes))

    def show_pause():
        resume.setVisible(win.paused)
        tray.setIcon(icons[win.paused])
        tray.setToolTip(f"Clipboard ({win.pause_text()})" if win.paused else "Clipboard")
    win.pause_changed.connect(show_pause)
    show_pause()

    def clear():
        if QMessageBox.question(None, "Clipboard", "Remove all unpinned entries?") == QMessageBox.StandardButton.Yes:
            win.clear_history()
    menu.addAction("Clear history", clear)
    menu.addAction("Settings...", lambda: settings_dialog(win))
    if MAC:
        menu.addAction("Permissions...", lambda: permission_window(win))  # O9
    menu.addSeparator()
    menu.addAction("Quit", app.quit)
    tray.setContextMenu(menu)
    tray.activated.connect(
        lambda reason: win.show_front() if reason == QSystemTrayIcon.ActivationReason.Trigger else None)
    tray.show()
    win.tray_parts = (tray, menu)  # keep them alive


def notify_running(name):
    """O3: True if an instance already listens on `name`; it is asked to show its window."""
    sock = QLocalSocket()
    sock.connectToServer(name)
    if not sock.waitForConnected(500):
        return False
    sock.write(b"show")
    sock.waitForBytesWritten(500)
    sock.disconnectFromServer()
    return True


def listen(name, on_show):
    """O3: accepts the 'show' calls of later starts. Only call after notify_running() found no instance."""
    QLocalServer.removeServer(name)  # stale socket file of a crashed instance
    server = QLocalServer()
    server.setSocketOptions(QLocalServer.SocketOption.UserAccessOption)
    if not server.listen(name):
        log.warning("Single instance check unavailable: %s", server.errorString())

    def accept():
        conn = server.nextPendingConnection()
        conn.disconnected.connect(conn.deleteLater)
        conn.close()
        on_show()
    server.newConnection.connect(accept)
    return server


def selftest(app):
    """Runs the whole flow on Qt's in-memory clipboard (offscreen, real clipboard and settings untouched)."""
    from PyQt6.QtTest import QTest
    tmp = tempfile.TemporaryDirectory()
    settings_path = os.path.join(tmp.name, "settings.ini")
    secret = os.urandom(64)  # the real keyring is never touched
    db = open_db(":memory:", secret)
    win = Window(db, QSettings(settings_path, QSettings.Format.IniFormat))
    cb = app.clipboard()
    count = lambda where="1": db.execute(f"SELECT count(*) FROM items WHERE {where}").fetchone()[0]
    label = lambda row: db.execute("SELECT dect(label) FROM items WHERE id=?",
                                   (win.list.item(row).data(ID),)).fetchone()[0]
    top = lambda: label(0)
    key = lambda k, mods=Qt.KeyboardModifier.NoModifier: QTest.keyClick(win.search, k, mods)

    def copy(md):
        cb.setMimeData(md)
        app.processEvents()

    def text_md(text, **extra):
        md = QMimeData()
        md.setText(text)
        for name, data in extra.items():
            md.setData(name, data)
        return md

    copy(text_md("hello"))
    copy(text_md("world"))
    copy(text_md("hello"))
    assert count() == 2 and top() == "hello", "re-copy must move the entry up, not duplicate it"

    copy(text_md("pw", **{"x-kde-passwordManagerHint": b"secret"}))
    assert count() == 2, "password manager content must not be stored"

    html = QMimeData()
    html.setText("rich")
    html.setHtml("<b>rich</b>")
    copy(html)
    rich_id = db.execute("SELECT max(id) FROM items").fetchone()[0]
    assert load(db, rich_id).html() == "<b>rich</b>"

    img = QImage(10, 20, QImage.Format.Format_RGB32)
    img.fill(0xFF0000)
    md = QMimeData()
    md.setImageData(img)
    copy(md)
    assert count() == 4 and top() == "Image 10x20" and not win.list.item(0).icon().isNull()
    assert win.preview.currentWidget() is win.preview_image, "image preview must show the picture"
    # P12: two-line rows with title, snippet, time and position badge; drawn without errors at a fixed height
    first = win.list.item(0)
    assert (first.text(), first.data(SNIPPET)) == ("Image", "10x20 pixels"), "image row: title and size"
    assert first.data(BADGE).endswith("1") and first.data(STAMP), "row shows Alt+1 and the time"
    copy(text_md("line one\n  line   two\nthree"))
    assert (win.list.item(0).text(), win.list.item(0).data(SNIPPET)) == ("line one", "line two three")
    win.list.resize(500, 600)
    assert not win.list.grab().isNull() and win.list.sizeHintForRow(0) == Row.HEIGHT
    assert not app_icon(app).isNull() and app.styleSheet() == STYLE, "own icon and style sheet are set"
    assert not QIcon(ICON_FILE).pixmap(32, 32).isNull(), "clipboard.svg must load (Qt SVG plugins)"
    win.delete(win.list.item(0))

    win.restore(win.list.item(3))  # oldest entry: "world"
    app.processEvents()
    assert cb.text() == "world" and top() == "world" and count() == 4

    win.restore(win.list.item(1))  # the image
    app.processEvents()
    restored = cb.mimeData().imageData()
    assert restored.width() == 10 and restored.pixel(0, 0) == 0xFFFF0000 and count() == 4

    win.search.setText("orl")
    assert win.list.count() == 1 and top() == "world"
    win.search.setText("%")
    assert win.list.count() == 0, "% must be searched literally, not as a wildcard"
    win.search.clear()
    assert "Formats:" in win.preview_text.toPlainText() or win.preview.currentWidget() is win.preview_image

    copy(text_md("  \n\t "))
    assert count() == 4, "whitespace-only text must be ignored (C7)"
    copy(text_md("big", **{"application/octet-stream": b"x" * (MAX_ENTRY_BYTES + 1)}))
    assert count() == 4 and top() != "big", "oversized entries must be skipped as a whole (C9)"
    copy(text_md("world"))  # back to a known clipboard for the paste test

    # Hotkey from a foreign thread (like pynput) opens the window; Enter in the search pastes the top match.
    pasted = []
    win.send_paste = lambda: pasted.append(cb.text())
    worker = threading.Thread(target=win.hotkey.emit)
    worker.start()
    worker.join()
    QTest.qWait(50)
    assert win.isVisible() and win.search.text() == "", "hotkey must open the window with an empty search"
    assert win.hint.isHidden(), "no hint while direct paste works"
    win.search.setText("hell")
    key(Qt.Key.Key_Return)
    QTest.qWait(PASTE_DELAY_MS + 200)
    assert pasted == ["hello"] and not win.isVisible(), "Enter must restore the entry, hide, then paste"

    # P4: Shift+Enter pastes plain text, the stored entry keeps its formatting
    win.popup()
    win.search.setText("rich")
    key(Qt.Key.Key_Return, Qt.KeyboardModifier.ShiftModifier)
    QTest.qWait(PASTE_DELAY_MS + 200)
    assert pasted[-1] == "rich" and not cb.mimeData().hasHtml(), "Shift+Enter must paste plain text"
    assert load(db, rich_id).html() == "<b>rich</b>" and top() == "rich", "plain paste must not strip the entry"

    # P2: arrows move the selection while typing stays in the search field; P6: Delete removes
    win.popup()
    key(Qt.Key.Key_Down)
    assert win.list.currentRow() == 1, "Down in the search field must select the next entry"
    doomed = label(1)
    key(Qt.Key.Key_Delete)
    assert count() == 3 and count(f"dect(label)='{doomed}'") == 0, "Delete must remove the selected entry"
    win.search.setText("o")
    win.search.selectAll()
    key(Qt.Key.Key_Delete)
    assert count() == 3 and win.search.text() == "", "Delete on selected search text must only edit the search"

    # P14: the ✕ in the search field and the first Esc empty the search, Esc on an empty search closes
    assert QTest.qWaitForWindowActive(win, 1000)
    win.search.setText("o")
    win.refresh(row=win.list.count() - 1)
    shown = lambda: [b for b in win.search.findChildren(QToolButton) if b.isVisible()]  # Qt's own ✕ button
    assert len(shown()) == 1, "the ✕ shows while the search has text"
    QTest.mouseClick(shown()[0], Qt.MouseButton.LeftButton)
    assert win.search.text() == "" and win.list.count() == count() and win.list.currentRow() == 0
    QTest.qWait(300)  # the ✕ fades out
    assert not shown(), "no ✕ on an empty search"
    win.search.setText("o")
    QTest.keyClick(win.list, Qt.Key.Key_Escape)  # Esc works from the list too
    # shortcut: offscreen Qt reports no focus widget, so "focus back in the search" is checked on the desktop only
    assert win.isVisible() and win.search.text() == "", "first Esc empties the search"
    assert win.list.count() == count() and win.list.currentRow() == 0, "full list, top entry selected"
    key(Qt.Key.Key_Escape)
    assert not win.isVisible(), "Esc on an empty search closes the picker"

    # P2: losing the focus closes the picker only with the pointer outside its frame (title bar click on X11)
    win.popup()
    lost = lambda: QApplication.sendEvent(win, QEvent(QEvent.Type.ActivationChange))
    QCursor.setPos(win.frameGeometry().center())
    if not win.isActiveWindow() and QCursor.pos() == win.frameGeometry().center():  # offscreen: never active
        lost()
        assert win.isVisible(), "a click on the own window (title bar) must not close the picker"
        QCursor.setPos(win.frameGeometry().bottomRight() + QPoint(50, 50))
        lost()
        assert not win.isVisible(), "a click outside closes the picker"
    else:
        print("selftest: focus-loss part skipped, pointer or activation not controllable here")
    win.hide()

    # Re-copy of known text adds formats it did not have (plain first, then rich from a browser)
    copy(text_md("total"))
    rich = QMimeData()
    rich.setText("total")
    rich.setHtml("<b>total</b>")
    copy(rich)
    assert count() == 4 and load(db, win.list.item(0).data(ID)).html() == "<b>total</b>"

    # A clipboard change while the picker is open keeps the selection
    win.popup()
    win.refresh(row=2)
    chosen = label(2)
    copy(text_md("from another app"))
    assert label(win.list.currentRow()) == chosen, "selection must survive a list rebuild"
    win.hide()
    with db:
        db.execute("DELETE FROM items WHERE dect(label) IN ('total', 'from another app')")

    # H4: a file entry whose file is gone is marked and not pasted
    path = os.path.join(tmp.name, "file.txt")
    open(path, "w").close()
    copy(text_md(path, **{"text/uri-list": QUrl.fromLocalFile(path).toEncoded().data() + b"\r\n"}))
    assert win.info[win.list.item(0).data(ID)] == (False, False, False) and path in win.preview_text.toPlainText()
    os.remove(path)
    win.popup()
    assert win.info[win.list.item(0).data(ID)] == (False, True, False), "the picker must mark a file deleted since"
    before = list(pasted)
    win.paste(win.list.item(0))
    QTest.qWait(PASTE_DELAY_MS + 50)
    assert pasted == before and not win.hint.isHidden(), "missing file must not be pasted"

    # H1/H3: pinned entries stay on top and do not count towards the history size
    win.refresh(row=count() - 1)
    pinned_label = label(count() - 1)
    win.toggle_pin(win.list.currentItem())
    assert top() == pinned_label and win.info[win.list.item(0).data(ID)][0], "pinned entry must be on top"
    # H3, P12: a pinned row has a yellow star, also when selected, and unselected a tint behind it
    win.resize(820, 580)
    row_image = lambda: win.list.viewport().grab(win.list.visualItemRect(win.list.item(0))).toImage()
    has_star = lambda image: any(abs(c.red() - STAR.red()) + abs(c.green() - STAR.green()) + abs(c.blue() - STAR.blue()) < 40
                                 for x in range(image.width() // 2, image.width()) for y in range(image.height())
                                 for c in (image.pixelColor(x, y),))
    win.list.setCurrentRow(0)
    assert has_star(row_image()), "yellow star on the selected row"
    win.refresh(row=1)
    assert win.list.item(1).isSelected() and not win.list.item(0).isSelected()
    spot, tinted = (row_image().width() // 2, 4), row_image()
    color = tinted.pixelColor(*spot)
    assert has_star(tinted) and color.blue() < color.red(), ("yellow star and tint", has_star(tinted), color.name(), spot)
    pinned_id = win.list.item(0).data(ID)
    win.toggle_pin(win.list.item(0))
    plain_row = win.list.item(next(i for i in range(win.list.count()) if not win.list.item(i).isSelected()))
    assert not has_star(win.list.viewport().grab(win.list.visualItemRect(plain_row)).toImage()), "no star without a pin"
    win.toggle_pin(win.find(pinned_id))
    assert top() == pinned_label
    win.max_items = 100
    for i in range(105):
        save(db, text_md(f"entry {i}", **{"text/html": b"x"}), max_items=win.max_items)
    win.refresh()
    assert count("pinned=0") == 100 and count("pinned=1") == 1 and top() == pinned_label
    assert db.execute("SELECT count(*) FROM formats").fetchone()[0] <= 102, "trim must remove the formats too"
    assert count("dect(label)='entry 4'") == 0 and count("dect(label)='entry 5'") == 1, "the oldest must go first"

    # S2: pause records nothing, also not on resume, and is kept in the settings
    win.set_paused(True)
    copy(text_md("during pause"))
    assert QSettings(settings_path, QSettings.Format.IniFormat).value("paused", type=bool)
    win.set_paused(False)
    win.capture()
    assert count("dect(label)='during pause'") == 0, "content copied during the pause must not be recorded"

    # S2: the tray menu pauses for a time or until resumed; a timed pause ends by itself, also while the app is closed
    setup_tray(app, win)
    tray, menu = win.tray_parts
    resume = next(a for a in menu.actions() if a.text() == "Resume recording")
    quarter, hour, forever = next(a.menu() for a in menu.actions() if a.text() == "Pause recording").actions()
    assert not resume.isVisible() and tray.toolTip() == "Clipboard"
    for action, seconds in ((quarter, 900), (hour, 3600)):
        action.trigger()
        assert win.paused and 0 <= time.time() + seconds - win.paused_until < 5, (action.text(), win.paused_until)
        assert resume.isVisible() and "paused until " in tray.toolTip() and win.pause_timer.isActive()
    stored_pause = QSettings(settings_path, QSettings.Format.IniFormat)
    assert stored_pause.value("paused_until", type=int) == win.paused_until
    again = Window(open_db(":memory:", secret), stored_pause)
    assert again.paused and again.paused_until == win.paused_until and again.pause_timer.isActive(), "survives a restart"
    cb.dataChanged.disconnect(again.capture)
    again.pause_timer.stop()
    copy(text_md("during timed pause"))
    win.paused_until = int(time.time()) - 1
    win.check_pause()
    win.capture()
    assert not win.paused and tray.toolTip() == "Clipboard" and not win.pause_timer.isActive()
    assert count("dect(label)='during timed pause'") == 0, "not recorded when the pause ends"
    stored_pause.setValue("paused", True)
    stored_pause.setValue("paused_until", int(time.time()) - 1)
    again = Window(open_db(":memory:", secret), stored_pause)
    cb.dataChanged.disconnect(again.capture)
    assert not again.paused and again.list.count() == 0, "ran out while the app was closed"
    forever.trigger()
    assert win.paused and not win.pause_timer.isActive() and tray.toolTip() == "Clipboard (paused)"
    resume.trigger()
    assert not win.paused and not resume.isVisible()

    # S2: content of a pause stays out later too: offered again with other formats, after a restart, not yet seen (macOS)
    win.set_paused(True)
    copy(text_md("late pause"))
    win.set_paused(False)
    copy(text_md("late pause", **{"text/html": b"<b>late pause</b>"}))
    assert count("dect(label)='late pause'") == 0, "the same content with other formats"
    again = Window(open_db(":memory:", secret), QSettings(settings_path, QSettings.Format.IniFormat))
    cb.dataChanged.disconnect(again.capture)
    assert not again.paused and again.list.count() == 0, "still on the clipboard after a restart"
    copy(text_md("after pause"))
    assert count("dect(label)='after pause'") == 1 and win.paused_hash == "", "something else ends it"
    copy(text_md("late pause"))
    assert count("dect(label)='late pause'") == 1, "copied again later: recorded"
    cb.dataChanged.disconnect(win.capture)  # like macOS, where only the timer looks
    copy(text_md("before polling"))
    win.set_paused(True)
    copy(text_md("pause polling"))
    win.set_paused(False)
    cb.dataChanged.connect(win.capture)
    win.capture()
    assert count("dect(label)='before polling'") == 1 and count("dect(label)='pause polling'") == 0
    with db:
        db.execute("DELETE FROM items WHERE dect(label) IN ('late pause', 'after pause', 'before polling')")

    # P26: the second hotkey pastes the current clipboard as plain text, the history stays as it is
    def plain(md, held=False):
        copy(md)
        before, rows = len(pasted), count()
        if held:
            keys_down[:] = [True]
        win.plain_hotkey.emit()
        QTest.qWait(80)
        if held:
            assert len(pasted) == before, "no Ctrl+V while the keys of the hotkey are down"
            keys_down.clear()
            QTest.qWait(80)
        win.capture()
        assert count() == rows, "nothing is recorded"
        return pasted[before:]
    keys_down, real_held = [], keys_held
    globals()["keys_held"] = lambda: bool(keys_down)
    try:
        win.hide()  # still open from the test before
        styled = text_md("styled")
        styled.setHtml("<b>styled</b>")
        assert plain(styled, held=True) == ["styled"]
        assert not cb.mimeData().hasHtml() and not win.isVisible()
        assert load(db, db.execute("SELECT id FROM items WHERE dect(text)='styled'").fetchone()[0]).hasHtml(), "kept as copied"
        assert plain(text_md("pw plain", **{"x-kde-passwordManagerHint": b"secret"})) == ["pw plain"]
        assert count("dect(text)='pw plain'") == 0 and marked_secret(cb.mimeData()), "S1: still marked"
        win.set_paused(True)
        assert plain(text_md("paused plain", **{"text/html": b"<i>p</i>"})) == ["paused plain"], "works in a pause"
        win.set_paused(False)
        win.capture()
        assert count("dect(text)='paused plain'") == 0, "S2"
        picture, file = QMimeData(), QMimeData()
        picture.setImageData(QImage(4, 4, QImage.Format.Format_RGB32))
        file.setUrls([QUrl.fromLocalFile(settings_path)])
        assert plain(picture) == [] and cb.mimeData().hasImage() and plain(file) == [] and cb.mimeData().hasUrls()
    finally:
        globals()["keys_held"] = real_held

    # S3: clear history keeps pinned entries
    win.clear_history()
    assert count() == 1 and top() == pinned_label

    # P5: Alt+2 pastes the second visible entry
    copy(text_md("second"))
    copy(text_md("third"))
    win.popup()
    key(Qt.Key.Key_2, Qt.KeyboardModifier.AltModifier)
    QTest.qWait(PASTE_DELAY_MS + 200)
    assert pasted[-1] == "third", "Alt+2 must paste the second entry (the first is pinned)"

    # P7: without direct paste the window shows the hint
    win.send_paste = None
    win.popup()
    assert not win.hint.isHidden()
    win.hide()

    # Rename: F2 edits only the name in the row, Enter saves it, content and focus stay as they were
    win.send_paste = lambda: pasted.append(cb.text())
    copy(text_md("named content"))
    win.popup()
    win.search.setText("named content")
    named_id = win.list.item(0).data(ID)
    name_of = lambda: db.execute("SELECT dect(name) FROM items WHERE id=?", (named_id,)).fetchone()[0]

    def edit_name(text, finish=Qt.Key.Key_Return, meanwhile=None):
        # shortcut: opens the editor directly, the offscreen window does not reliably become active for F2
        win.start_rename(win.list.currentItem())
        editor = win.list.viewport().findChild(QLineEdit)
        assert editor is not None and win.renaming(), "rename must open the name editor in the row"
        if text is not None:
            editor.setText(text)
        if meanwhile:
            meanwhile()
            assert win.renaming() and name_of() != text, "a refresh must not store the half-typed name"
        QTest.keyClick(editor, finish)
        QTest.qWait(50)

    before = list(pasted)
    edit_name(None)
    assert name_of() is None, "Enter on the untouched preview must not store a name"
    edit_name("  My \t name  ")
    assert name_of() == "My name" and pasted == before and win.isVisible(), "Enter must save, not paste"
    assert win.list.item(0).text() == "My name" and win.list.item(0).data(SNIPPET) == "named content", \
        "the name is the top line, the content stays visible below"
    assert not win.renaming() and win.list.viewport().findChild(QLineEdit) is None, "Enter must close the editor"
    edit_name("other", Qt.Key.Key_Escape, meanwhile=lambda: copy(text_md("copied while renaming")))
    assert name_of() == "My name" and win.isVisible(), "Esc must cancel the edit, not close the window"
    assert win.search.text() == "named content", "Esc while renaming must not clear the search (P14)"
    win.search.setText("copied while")
    assert win.list.count() == 1, "the copy made while renaming must be stored"
    win.search.setText("my nam")
    assert win.list.count() == 1, "the search must find the name"
    win.search.setText("named content")
    assert win.list.count() == 1, "the search must still find the content"
    for words, found in (("content name", 1), (" CONT  my ", 1), ("name nowhere", 0), ("name %", 0), ("\\", 0)):
        win.search.setText(words)  # P2: all words, in any order, in the name or the content
        assert win.list.count() == found, words
    win.search.setText("named content")
    copy(text_md("named content"))  # not the last copy (see above), so the dedupe path runs
    assert name_of() == "My name", "copying the same content again must keep the name"
    win.rename(named_id, "x" * 150)
    app.processEvents()
    assert name_of() == "x" * MAX_NAME
    edit_name("")
    assert name_of() is None and win.list.item(0).text() == "named content", "empty name shows the preview"
    win.restore(win.find(named_id))
    app.processEvents()
    assert cb.text() == "named content", "a name must never change what is pasted"
    win.hide()

    # A database of 0.7.0 or older gets the pinned and name columns, keeps its entries and (S6) is encrypted:
    # no plain content is left in the file, and the re-keyed duplicate hash still finds the entry
    old_path = os.path.join(tmp.name, "old.db")
    marker = "old secret marker"
    with sqlite3.connect(old_path) as old:
        old.executescript("CREATE TABLE items(id INTEGER PRIMARY KEY AUTOINCREMENT, ts REAL, hash TEXT UNIQUE, "
                          "text TEXT, thumb BLOB, label TEXT); CREATE TABLE formats(item_id INTEGER, mime TEXT, "
                          "data BLOB);")
        old.execute("INSERT INTO items(ts, hash, text, label) VALUES(1, ?, ?, 'old')",
                    (hashlib.sha256(marker.encode()).hexdigest(), marker))
        old.execute("INSERT INTO formats VALUES(1, 'text/html', ?)", (b"<b>format marker</b>",))
    old.close()
    db2 = open_db(old_path, secret)
    assert db2.execute("SELECT dect(label), pinned, name, snippet FROM items").fetchall() == [("old", 0, None, 0)]
    assert db2.execute("SELECT dect(text), dec(data) FROM items, formats").fetchone() == (marker,
                                                                                          b"<b>format marker</b>")
    save(db2, text_md(marker))
    save(db2, text_md("new secret marker"))
    assert db2.execute("SELECT count(*) FROM items").fetchone()[0] == 2, "re-copy after encrypting is a duplicate"
    db2.close()
    with open(old_path, "rb") as f:
        raw = f.read()
    assert b"secret marker" not in raw and b"format marker" not in raw, "S6: no plain content in the file"
    db2 = open_db(old_path, secret)  # opens again with the same key, nothing is encrypted twice
    assert db2.execute("SELECT dect(text) FROM items ORDER BY id").fetchall() == [(marker,), ("new secret marker",)]
    with db2:  # a plain row as 0.14.0 writes it after a downgrade must not break the list
        db2.execute("INSERT INTO items(ts, hash, text) VALUES(3, 'plain hash', 'plain row')")
    assert db2.execute("SELECT dect(text) FROM items WHERE ts=3").fetchone() == (None,)
    with db2:
        db2.execute("DELETE FROM items WHERE ts=3")
    db2.close()
    assert is_encrypted(old_path) and not is_encrypted(os.path.join(tmp.name, "missing.db"))
    try:
        open_db(old_path, os.urandom(64))
        raise AssertionError("another key must be detected")
    except WrongKey:
        pass

    # S6: a history the key does not fit is moved aside; without the keyring nothing is recorded until it works
    other = Window(open_db(":memory:", secret), win.settings)
    fresh = os.urandom(64)
    asked = []
    other.locked, other.db_path, other.get_key = True, old_path, lambda create: asked.append(create) or fresh
    other.unlock()
    moved = [n for n in os.listdir(tmp.name) if n.startswith("old.db.unreadable-")]
    assert asked == [False], "no new key may be created while an encrypted history exists"
    assert not other.locked and len(moved) == 1 and moved[0] in other.notice, "unreadable history kept aside"
    assert other.db.execute("SELECT count(*) FROM items").fetchone()[0] == 0, "a new history was started"

    def no_keyring(create):
        raise RuntimeError("selftest: no keyring")
    other.db.close()
    other.locked, other.db, other.get_key = True, open_db(":memory:", secret), no_keyring
    other.unlock()
    copy(text_md("copied while locked"))
    assert other.locked and other.notice.startswith("History locked")
    assert other.db.execute("SELECT count(*) FROM items").fetchone()[0] == 0, "nothing recorded while locked"
    other.get_key = lambda create: fresh
    other.popup()  # the picker retries the keyring
    assert not other.locked and other.list.count() == 0
    assert len([n for n in os.listdir(tmp.name) if n.startswith("old.db.unreadable-")]) == 1, "key fits now"
    other.hide()
    other.db.close()
    QApplication.clipboard().dataChanged.disconnect(other.capture)

    # O1: settings are clamped to their range and the size limit applies at once
    for name, value in (("history_size", 9999), ("max_entry_mb", 0), ("hotkey", "<ctrl>+<alt>+v")):
        win.settings.setValue(name, value)
    win.load_settings()
    assert win.max_items == MAX_ITEMS and win.max_bytes == 1024 * 1024
    assert win.hotkey_spec == (HOTKEY if MAC else "<ctrl>+<alt>+v")
    copy(text_md("two mb", **{"application/octet-stream": b"x" * (2 * 1024 * 1024)}))
    assert count("dect(label)='two mb'") == 0, "the size limit setting must apply without restart"

    # O1: the dialog shows the current values and OK stores the edited ones
    def edit_and_ok():
        dialog = app.activeModalWidget()
        size, limit = dialog.findChildren(QSpinBox)
        assert (size.value(), limit.value()) == (MAX_ITEMS, 1), "dialog must show the current values"
        size.setValue(150)
        limit.setValue(5)
        secrets = [box for box in dialog.findChildren(QCheckBox) if box.isChecked()]
        assert len(secrets) == 1, "skip passwords is on by default (S1), autostart is off here"
        secrets[0].setChecked(False)
        dialog.findChild(QComboBox).setCurrentIndex(1)
        dialog.accept()
    QTimer.singleShot(100, edit_and_ok)
    settings_dialog(win)
    assert win.max_items == 150 and win.max_bytes == 5 * 1024 * 1024
    assert QSettings(settings_path, QSettings.Format.IniFormat).value("max_entry_mb", type=int) == 5
    assert not win.skip_secrets and win.open_at == "last"

    # P1: the field records the hotkey, refuses unusable keys with a reason, and the dialog pauses the running hotkey
    Mod, ctrl = Qt.KeyboardModifier, "<cmd>" if MAC else "<ctrl>"  # Qt's Control is Cmd on macOS

    def press(field, key, mods=Mod.NoModifier, repeat=False):
        """Like a real key press; on Windows the character comes from the native key code (same as Qt's for A-Z, 0-9)."""
        app.sendEvent(field, QKeyEvent(QEvent.Type.KeyPress, key, mods, 0, int(key), 0, "", repeat))
    field = HotkeyEdit(HOTKEY, MAC_KEY_V, QLabel())
    press(field, Qt.Key.Key_B, Mod.ControlModifier)
    assert field.spec == HOTKEY and field.text() == hotkey_text(HOTKEY), "records only after the click"
    V, A, Alt = Qt.Key.Key_V, Mod.ControlModifier, Mod.AltModifier
    for code, mods, want in ((V, Alt | A, f"{ctrl}+<alt>+v"), (V, Alt | Mod.MetaModifier, f"<{'ctrl' if MAC else 'cmd'}>+<alt>+v"),
                            (Qt.Key.Key_7, A, f"{ctrl}+7"), (Qt.Key.Key_F1, Mod.NoModifier, "<f1>"),
                            (Qt.Key.Key_F12, Mod.ShiftModifier, "<shift>+<f12>")):
        field.start()
        press(field, Qt.Key.Key_Control, A)
        assert field.recording, "a modifier alone is not complete"
        press(field, code, mods)
        assert (field.spec, field.recording, field.hint.text()) == (want, False, field.HINT), (field.spec, field.hint.text())
    kept = field.spec
    field.start()
    refused = [(V, Mod.NoModifier), (V, Mod.ShiftModifier), (V, A), (Qt.Key.Key_C, A), (Qt.Key.Key_X, A),
               (Qt.Key.Key_5, A | Mod.KeypadModifier)]
    if not WIN:  # there the character comes from the key code, which these keys need
        refused += [(Qt.Key.Key_Left, A), (Qt.Key.Key_Dead_Acute, A), (Qt.Key.Key_Space, A)]
    if not MAC:
        refused += [(V, A | Mod.ShiftModifier)] + [(Qt.Key.Key_C, A | Mod.ShiftModifier)] * (not WIN)
    for code, mods in refused:
        field.hint.clear()
        press(field, code, mods)
        assert field.recording and field.hint.text() not in ("", field.HINT) and field.spec == kept, (code, mods)
    press(field, Qt.Key.Key_Escape)
    assert not field.recording and field.text() == hotkey_text(kept) and field.hint.text() == field.HINT, "Esc keeps the old one"
    assert hotkey_text("<ctrl>+<alt>++").endswith("+Alt++" if not MAC else "+Option++") and hotkey_text("<f5>") == "F5"
    assert hotkey_text("<alt>+ß").endswith("+ß")
    app.sendEvent(field, QFocusEvent(QEvent.Type.FocusIn, Qt.FocusReason.ActiveWindowFocusReason))
    assert not field.recording, "coming back from another window must not record"
    app.sendEvent(field, QFocusEvent(QEvent.Type.FocusIn, Qt.FocusReason.TabFocusReason))
    assert field.recording
    field.stop()

    real_start, started, refuse = start_hotkey, [], []

    def fake_start(w):  # no real hotkey in the test
        started.append(w.hotkey_spec)
        w.hotkey_off = None if w.hotkey_spec in refuse else lambda: started.append("off")
        return [] if w.hotkey_off else [w.hotkey_spec]

    def in_dialog(finish, key=None):
        dialog = app.activeModalWidget()
        edit = dialog.findChild(HotkeyEdit)
        assert win.hotkey_off is None, "the hotkey pauses while the dialog is open"
        if key:
            QTest.mouseClick(edit, Qt.MouseButton.LeftButton)
            assert edit.recording
            press(edit, Qt.Key.Key_Escape)
            press(edit, Qt.Key.Key_Escape, repeat=True)
            settings_dialog(win)  # a second one: returns at once
            assert app.activeModalWidget() is dialog
            assert dialog.isVisible() and not edit.recording, "Esc ends the recording, not the dialog"
            QTest.mouseClick(edit, Qt.MouseButton.LeftButton)
            press(edit, key, Alt | A)
        else:
            next(b for b in dialog.findChildren(QPushButton) if b.text() == "Reset to default").click()
        if refuse:  # the message about the refused hotkey
            QTimer.singleShot(500, lambda: app.activeModalWidget().accept())
        getattr(dialog, finish)()
    globals()["start_hotkey"] = fake_start
    try:
        before = win.hotkey_spec
        new = f"{ctrl}+<alt>+k"
        for finish, code, bad, want in (("reject", Qt.Key.Key_K, [], [before]), ("accept", Qt.Key.Key_K, [], [new]),
                                       ("accept", Qt.Key.Key_J, [f"{ctrl}+<alt>+j"], [f"{ctrl}+<alt>+j", new]),
                                       ("accept", None, [], [HOTKEY])):
            fake_start(win)
            started.clear()
            refuse[:] = bad
            QTimer.singleShot(100, lambda: in_dialog(finish, code))
            settings_dialog(win)
            assert started == ["off"] + want and win.hotkey_spec == want[-1], (started, win.hotkey_spec)
            assert win.settings.value("hotkey") == (want[-1] if finish == "accept" else before)
        assert win.hotkey_code == MAC_KEY_V, "the default has its own key code"

        # P26: the second field: none at first, never the same as the first one, can be removed
        def second_field(remove=False):
            dialog = app.activeModalWidget()
            first, second = dialog.findChildren(HotkeyEdit)
            if remove:
                next(b for b in dialog.findChildren(QPushButton) if b.text() == "Remove").click()
            else:
                assert second.spec == "" and second.text() == "" and second.placeholderText() == "None"
                first.set(new, 40)
                second.start()
                press(second, Qt.Key.Key_K, Alt | A)
                assert second.recording and "already" in second.hint.text(), "both hotkeys the same"
                press(second, Qt.Key.Key_P, Alt | A)
                first.start()
                press(first, Qt.Key.Key_P, Alt | A)
                assert first.recording and first.spec == new, "nor the first like the second"
                first.set(HOTKEY, MAC_KEY_V)
            dialog.accept()
        for remove, want in ((False, f"{ctrl}+<alt>+p"), (True, "")):
            QTimer.singleShot(100, lambda: second_field(remove))
            settings_dialog(win)
            assert win.plain_spec == want and win.settings.value("plain_hotkey") == want and win.hotkey_spec == HOTKEY

        # P26: a refused hotkey goes back alone, a valid change of the other one stays; an old broken one blocks nothing
        x, y, bad = (f"{ctrl}+<alt>+{letter}" for letter in "xyz")
        warned = []

        def fake_two(w):
            failed = [spec for spec in (w.hotkey_spec, w.plain_spec) if spec == bad]
            w.hotkey_off = lambda: None
            return failed

        def both_fields(first, second):
            dialog = app.activeModalWidget()
            for edit, spec in zip(dialog.findChildren(HotkeyEdit), (first, second)):
                edit.set(spec, 40)
            real_warning, QMessageBox.warning = QMessageBox.warning, lambda *args: warned.append(args[2])
            QTimer.singleShot(0, lambda: setattr(QMessageBox, "warning", real_warning))
            dialog.accept()
        globals()["start_hotkey"] = fake_two
        for old, typed, want, named in (((x, ""), (y, bad), (y, ""), [bad]), ((x, bad), (y, bad), (y, bad), []),
                                        ((x, y), (bad, x), (x, y), [bad]), ((x, y), (bad, bad), (x, y), [bad])):
            win.settings.setValue("hotkey", old[0])
            win.settings.setValue("plain_hotkey", old[1])
            win.settings.setValue("hotkey_keycode", 40)
            win.settings.setValue("plain_hotkey_keycode", 40)
            win.load_settings()
            warned.clear()
            QTimer.singleShot(100, lambda: both_fields(*typed))
            settings_dialog(win)
            assert (win.hotkey_spec, win.plain_spec) == want, (old, typed, win.hotkey_spec, win.plain_spec)
            assert len(warned) == len(named) and all(hotkey_text(spec) in warned[0] for spec in named), warned
        for name in ("hotkey", "plain_hotkey", "hotkey_keycode", "plain_hotkey_keycode"):
            win.settings.remove(name)
        win.load_settings()
        field = HotkeyEdit("", 0, QLabel(), other=HotkeyEdit("<shift>+<ctrl>+K", 40, QLabel()))
        field.take("<ctrl>+<shift>+k", 40)
        assert field.spec == "" and "already" in field.hint.text(), "the same keys in another order"
    finally:
        globals()["start_hotkey"], win.hotkey_off = real_start, None

    # S1 switched off: content marked as secret is stored like any other
    copy(text_md("pw stored", **{"x-kde-passwordManagerHint": b"secret"}))
    assert count("dect(text)='pw stored'") == 1, "with the setting off a password is recorded"
    win.settings.setValue("skip_secrets", True)
    win.load_settings()
    copy(text_md("pw skipped", **{"x-kde-passwordManagerHint": b"secret"}))
    assert count("dect(text)='pw skipped'") == 0 and win.last == "secret"
    opt_out = f'application/x-qt-windows-mime;value="{OPT_OUT}"'  # how Qt names the Windows format
    copy(text_md("opted out", **{opt_out: bytes(4)}))
    copy(text_md("opted in", **{opt_out: b"\x01\0\0\0", 'application/x-qt-windows-mime;value="Preferred DropEffect"':
                                b"\x02\0\0\0", 'application/x-qt-windows-mime;value="Rich Text Format"': b"{\\rtf1}"}))
    assert count("dect(text)='opted out'") == 0 and count("dect(text)='opted in'") == 1, "only the value 0 skips"
    kept = [m for (m,) in db.execute("SELECT mime FROM formats JOIN items ON id=item_id WHERE dect(text)='opted in'")]
    assert kept == ['application/x-qt-windows-mime;value="Rich Text Format"'], f"transient formats stored: {kept}"
    with db:
        db.execute("DELETE FROM items WHERE dect(text) IN ('pw stored', 'opted in')")

    # P1 "last position": the picker opens where it was closed, unless that is off every screen
    win.popup()
    win.setGeometry(20, 30, 600, 400)  # smaller than the offscreen screen (800 wide), Qt would push it back in
    app.processEvents()
    where = win.geometry()
    win.hide()
    QCursor.setPos(300, 200)
    win.popup()
    assert win.geometry() == where, "the picker must open at its last position and size"
    win.move(9000, 9000)
    win.hide()
    win.popup()
    # restoreGeometry already pulls it back onto a screen; the pointer fallback covers what Qt does not
    assert QApplication.screenAt(win.geometry().center()), "a position off every screen must not stay there"
    win.hide()
    win.settings.setValue("open_at", "mouse")
    win.load_settings()

    # P13: snippets typed in the dialog (Ctrl+N, Ctrl+Enter saves) become pinned entries with their own icon
    seen = []

    def fill(text, name="", finish=True):
        dialog = app.activeModalWidget()
        seen.append(dialog.windowTitle())
        dialog.findChild(QLineEdit).setText(name)
        editor = dialog.findChild(QPlainTextEdit)
        editor.setPlainText(text)
        QTest.keyClick(editor, Qt.Key.Key_Return, Qt.KeyboardModifier.ControlModifier)
        if not finish:  # refused: the reason shows and the dialog stays open
            seen.append(dialog.isVisible() and dialog.findChild(QLabel, "error").text())
            dialog.reject()
    win.popup()
    assert QTest.qWaitForWindowActive(win, 1000)  # the second test window above had the focus
    QTimer.singleShot(100, lambda: fill("Best regards\nMe", "Signature"))
    key(Qt.Key.Key_N, Qt.KeyboardModifier.ControlModifier)
    app.processEvents()
    assert seen == ["New snippet"], "Ctrl+N opens the snippet dialog"
    sig = db.execute("SELECT id FROM items WHERE dect(text)=?", ("Best regards\nMe",)).fetchone()
    assert sig, "Ctrl+Enter saves the snippet"
    sig = sig[0]
    assert db.execute("SELECT pinned, snippet, dect(name) FROM items WHERE id=?", (sig,)).fetchone() == (
        1, 1, "Signature")
    assert win.list.item(0).text() == "Signature" and win.info[sig] == (True, False, True)
    assert win.list.currentItem().data(ID) == sig, "the new snippet is selected"
    win.paste(win.list.item(0))
    app.processEvents()
    assert cb.text() == "Best regards\nMe", "a snippet pastes its text"
    seen.clear()
    QTimer.singleShot(100, lambda: fill("   ", finish=False))
    assert snippet_dialog(win) is None and seen == ["New snippet", "The text is empty."], "empty text is refused"
    # the same text as an existing entry makes that entry the snippet; editing drops its other formats
    copy(text_md("shared text", **{"text/html": b"<i>shared text</i>"}))
    shared = db.execute("SELECT id FROM items WHERE dect(text)='shared text'").fetchone()[0]
    entries = count()
    assert save_snippet(db, "shared text", "") == shared and count() == entries, "no duplicate"
    assert db.execute("SELECT pinned, snippet FROM items WHERE id=?", (shared,)).fetchone() == (1, 1)
    assert save_snippet(db, "shared text", " Shared  ", shared) == shared, "unchanged text may be saved again"
    save_snippet(db, "edited text", "Shared", shared)
    md = load(db, shared)
    assert md.text() == "edited text" and not md.hasHtml(), "edited snippet is plain text"
    try:
        save_snippet(db, "Best regards\nMe", "", shared)
        raise AssertionError("editing into the text of another entry must be refused")
    except ValueError:
        pass
    seen.clear()
    QTimer.singleShot(100, lambda: fill("edited again", "Shared"))
    win.edit_snippet(win.find(shared))
    assert seen == ["Edit snippet"] and load(db, shared).text() == "edited again"
    copy(text_md("edited again"))
    assert count() == entries, "copying the snippet text again finds the snippet (keyed hash updated)"
    # review fixes: a name-only edit keeps a text the editor would alter; an entry with a file list pastes text
    copy(text_md("a\u00a0b\r\nc", **{"text/html": b"<b>a</b>"}))
    nbsp = db.execute("SELECT id FROM items WHERE dect(text)=?", ("a\u00a0b\r\nc",)).fetchone()[0]
    assert save_snippet(db, "a\u00a0b\r\nc", "") == nbsp and load(db, nbsp).formats() == ["text/plain"]
    seen.clear()
    QTimer.singleShot(100, lambda: (app.activeModalWidget().findChild(QLineEdit).setText("Odd"),
                                    QTest.keyClick(app.activeModalWidget().findChild(QPlainTextEdit), Qt.Key.Key_Return,
                                                   Qt.KeyboardModifier.ControlModifier)))
    assert snippet_dialog(win, nbsp) == nbsp
    assert db.execute("SELECT dect(text), dect(name) FROM items WHERE id=?", (nbsp,)).fetchone() == (
        "a\u00a0b\r\nc", "Odd"), "name-only edit keeps the text byte-exact"
    copy(text_md("/tmp/file.txt", **{"text/uri-list": b"file:///tmp/file.txt\r\n"}))
    path = db.execute("SELECT id FROM items WHERE dect(text)='/tmp/file.txt'").fetchone()[0]
    assert save_snippet(db, "/tmp/file.txt", "") == path and not load(db, path).hasUrls(), "snippet pastes text"
    for gone in ((None, ""), ("new", "")):
        try:
            save_snippet(db, gone[0], gone[1], 999999)
            raise AssertionError("a vanished entry must be reported")
        except ValueError:
            pass
    # P15: placeholders of a snippet are filled in when it is pasted, the snippet keeps them
    stamp = save_snippet(db, "On {date} at {time}: {clipboard} {other}", "Stamp")
    copy(text_md("from clipboard"))
    stamped = lambda: f"On {time.strftime('%Y-%m-%d')} at {time.strftime('%H:%M')}: from clipboard {{other}}"
    before = stamped()
    win.paste(win.find(stamp))
    app.processEvents()
    assert cb.text() in (before, stamped()), "placeholders filled in (either side of a minute change)"
    assert load(db, stamp).text() == "On {date} at {time}: {clipboard} {other}", "the snippet is unchanged"
    assert fill_placeholders("{clipboard}", "{date}") == "{date}" and fill_placeholders("a{clipboard}b", "") == "ab"
    today = datetime.date.today()
    day = lambda days, form: (today + datetime.timedelta(days=days)).strftime(form)
    for text, days, form in (("{date+14}", 14, "%Y-%m-%d"), ("{date-1}", -1, "%Y-%m-%d"), ("{date+400:MM/YY}", 400, "%m/%y"),
                             ("{date:DD.MM.YYYY}", 0, "%d.%m.%Y"), ("{date+14:YYYYMMDD}", 14, "%Y%m%d")):
        assert fill_placeholders(text, "") == day(days, form) or today != datetime.date.today(), text
    for text in ("{date:DD. MMMM YYYY}", "{date:DDDD}", "{date:YYYYYY}", "{date:YYY}", "{date:}", "{date:DD. MMM}",
 "{date:hh}", "{date:-}", "{date14}", "{date+}", "{date+1w}", "{time+1}"):
        assert fill_placeholders(text, "") == text, "no placeholder, stays as typed"
    copy(text_md("pw in stamp", **{"x-kde-passwordManagerHint": b"secret"}))  # S1 must hold for {clipboard}
    win.paste(win.find(stamp))
    app.processEvents()
    assert "pw in stamp" in cb.text() and count("dect(text) LIKE '%pw in stamp%'") == 0, "secret kept out"
    copy(text_md("plain {date}"))
    plain_id = db.execute("SELECT id FROM items WHERE dect(text)='plain {date}'").fetchone()[0]
    copy(text_md("other"))
    win.restore(win.find(plain_id))
    app.processEvents()
    assert cb.text() == "plain {date}", "only snippets have placeholders"

    # P16: filter tabs work together with the search, Ctrl+Tab goes to the next, every popup starts with "All"
    picture = QMimeData()
    picture.setImageData(img)
    copy(picture)
    win.popup()
    assert QTest.qWaitForWindowActive(win, 1000)
    shown_ids = lambda: [win.list.item(i).data(ID) for i in range(win.list.count())]
    win.filter.setCurrentIndex(2)  # Snippets
    assert len(shown_ids()) == count("snippet=1") and all(win.info[i][2] for i in shown_ids())
    win.search.setText("Stamp")
    assert shown_ids() == [stamp], "filter and search together"
    win.search.clear()
    key(Qt.Key.Key_Tab, Qt.KeyboardModifier.MetaModifier if MAC else Qt.KeyboardModifier.ControlModifier)
    assert win.filter.currentIndex() == 3 and len(shown_ids()) == count("thumb IS NOT NULL") > 0, "Images"
    assert win.list.item(0).data(BADGE).endswith("1"), "Alt+n counts the visible entries"
    win.filter.setCurrentIndex(1)
    assert len(shown_ids()) == count(FILTERS[1][1]), "Pinned"
    win.hide()
    win.popup()
    assert win.filter.currentIndex() == 0 and win.list.count() == count(), "a new popup shows all"

    # P17: Ctrl+E edits the text once and pastes it as plain text; the entry stays unchanged, Esc pastes nothing
    win.refresh(select=[stamp])
    edits = []

    def edit_once(text, accept=True):
        dialog = app.activeModalWidget()
        editor = dialog.findChild(QPlainTextEdit)
        edits.append(editor.toPlainText())
        editor.setPlainText(text)
        if accept:
            QTest.keyClick(editor, Qt.Key.Key_Return, Qt.KeyboardModifier.ControlModifier)
        else:
            dialog.reject()
    QTimer.singleShot(100, lambda: edit_once("edited once"))
    key(Qt.Key.Key_E, Qt.KeyboardModifier.ControlModifier)
    QTest.qWait(PASTE_DELAY_MS + 200)
    assert len(edits) == 1 and edits[0].startswith("On 2") and "{date}" not in edits[0], "placeholders filled in"
    assert pasted[-1] == "edited once" and not win.isVisible(), "the edited text is pasted"
    assert load(db, stamp).text() == "On {date} at {time}: {clipboard} {other}", "the entry stays unchanged"
    win.popup()
    before = list(pasted)
    QTimer.singleShot(100, lambda: edit_once("never", accept=False))
    win.edit_and_paste(win.find(stamp))
    QTest.qWait(PASTE_DELAY_MS + 50)
    assert pasted == before and win.isVisible(), "Esc in the dialog pastes nothing"
    # P18: Ctrl+E on an image recognizes its text in the background, then the same dialog opens (stub engines here)
    global OCR_TIMEOUT
    assert tidy_ocr("\n Line 1  \n\n\n\nLine 2 \nwrap-\nped\n\f\n") == " Line 1\n\nLine 2\nwrap-\nped", "OCR tidy-up"
    picture_id = db.execute("SELECT id FROM items WHERE thumb IS NOT NULL AND text IS NULL").fetchone()[0]
    win.refresh(select=[picture_id])
    calls, gate = [], threading.Event()

    def engine(result, wait=False):
        def run(png):
            calls.append(png[:8])
            if wait:
                gate.wait(5)
            if isinstance(result, Exception):
                raise result
            return result
        return run
    def on_dialog(action, tries=60):  # the dialog opens once the background recognition is done
        if app.activeModalWidget():
            action()
        elif tries:
            QTimer.singleShot(50, lambda: on_dialog(action, tries - 1))
    win.ocr = engine("Größe ändern  \n\n\nResize\n")
    win.activateWindow()
    assert QTest.qWaitForWindowActive(win, 1000)  # the dialog above had the focus
    on_dialog(lambda: edit_once("recognized"))
    key(Qt.Key.Key_E, Qt.KeyboardModifier.ControlModifier)
    QTest.qWait(PASTE_DELAY_MS + 500)
    assert calls[-1] == b"\x89PNG\r\n\x1a\n", "the engine gets the PNG of the entry"
    assert edits[-1] == "Größe ändern\n\nResize", "the tidied text is offered for editing"
    assert pasted[-1] == "recognized" and not win.isVisible() and win.ocr_job is None, "the edited text is pasted"
    for result, expected in (("  \n\f", "No text found"), (OcrMissing(OCR_MISSING), OCR_MISSING),
                             (RuntimeError("boom"), "failed")):
        win.popup()
        win.ocr = engine(result)
        win.edit_and_paste(win.find(picture_id))
        QTest.qWait(200)
        assert app.activeModalWidget() is None and expected in win.hint.text(), f"hint for {expected}"
    win.ocr = engine("late", wait=True)  # a second Ctrl+E while running is ignored, closing drops the result
    before = (list(pasted), len(calls))
    win.edit_and_paste(win.find(picture_id))
    win.edit_and_paste(win.find(picture_id))
    assert "Recognizing" in win.hint.text() and win.isVisible(), "the picker stays open while recognizing"
    win.hide()
    gate.set()
    QTest.qWait(200)
    assert len(calls) == before[1] + 1 and pasted == before[0] and app.activeModalWidget() is None, "dropped"
    win.popup()
    gate.clear()
    OCR_TIMEOUT = 0.2
    win.ocr = engine("too late", wait=True)
    win.edit_and_paste(win.find(picture_id))
    QTest.qWait(400)
    assert "longer than" in win.hint.text() and win.ocr_job is None, "timeout hint"
    gate.set()
    QTest.qWait(100)
    assert app.activeModalWidget() is None, "a result after the timeout is dropped"
    OCR_TIMEOUT = 30
    win.ocr = ocr_image
    real_run = subprocess.run  # without deu tesseract reads with eng only and exits 0: still the install hint
    subprocess.run = lambda *a, **k: subprocess.CompletedProcess(a, 0, b"text", b"Failed loading language 'deu'\n")
    try:
        ocr_tesseract(b"png")
        raise AssertionError("a missing language must raise OcrMissing")
    except OcrMissing:
        pass
    finally:
        subprocess.run = real_run
    # Windows language choice: the user's if German or English, else German, else English, else none
    assert ocr_language("de-DE", ["de-DE", "en-US"]) == "de-DE" and ocr_language("en-GB", ["de-DE"]) == "en-GB"
    assert ocr_language("fr-FR", ["fr-FR", "en-US", "de-CH"]) == "de-CH" and ocr_language(None, ["en-US"]) == "en-US"
    assert ocr_language("fr-FR", ["fr-FR"]) is None
    # real recognition of a rendered image where the engine is installed (tesseract with deu+eng, Vision on macOS,
    # Windows OCR in the runner's language: an English engine may read the umlauts wrong, so only "ndern" counts)
    sample = QImage(560, 140, QImage.Format.Format_RGB32)
    sample.fill(Qt.GlobalColor.white)
    painter = QPainter(sample)
    family = "Helvetica" if MAC else "DejaVu Sans"
    if WIN:  # offscreen Qt on Windows has no fonts; loaded only here, as all fonts at start hung a dialog test
        from PyQt6.QtGui import QFontDatabase
        loaded = QFontDatabase.applicationFontFamilies(QFontDatabase.addApplicationFont(
            os.path.join(os.environ.get("WINDIR", r"C:\Windows"), "Fonts", "segoeui.ttf")))
        family = loaded[0] if loaded else "Segoe UI"
    painter.setFont(QFont(family, 28))
    painter.setPen(Qt.GlobalColor.black)
    painter.drawText(QRect(20, 10, 520, 120), Qt.AlignmentFlag.AlignLeft, "Größe ändern\nResize")
    painter.end()
    blank = QImage(sample.size(), sample.format())
    blank.fill(Qt.GlobalColor.white)
    assert sample != blank, "OCR sample is blank: Qt found no font (offscreen), not an OCR error"
    try:
        found = tidy_ocr(ocr_image(png_bytes(sample)))
        assert "Resize" in found and ("Größe" in found or WIN and "ndern" in found), f"real OCR found {found!r}"
        print("selftest: real OCR ok")
    except OcrMissing:
        print("selftest: real OCR skipped (engine or language pack not installed)")
    # P7: terminals are recognized by either part of WM_CLASS
    assert is_terminal(("gnome-terminal-server", "Gnome-terminal")) and is_terminal(("x", "Alacritty"))
    assert not is_terminal(("xterm", "XTerm")) and not is_terminal(("code", "Code")) and not is_terminal(None)

    # P19: conversions; JSON keeps numbers, key order, duplicate keys and blanks inside strings
    assert trim("\n  a   b \r\n\n\tc \n\n") == "a b\n\nc"
    assert join_lines("one\ntwo  \r\n three\n\nnew-\npart\n") == "one two three\n\nnew- part"
    source = '{ "b" : [1.10, 1e5, {}, [ ]],\n "a": "x , \\" : {y}", "a": null }'
    small = '{"b":[1.10,1e5,{},[]],"a":"x , \\" : {y}","a":null}'
    assert minify_json(source) == small and minify_json(format_json(source)) == small
    assert format_json('{"a":[1,{}],"b":"c:d"}') == '{\n  "a": [\n    1,\n    {}\n  ],\n  "b": "c:d"\n}'
    assert minify_json("[ " + "1" * 5000 + " ]") == "[" + "1" * 5000 + "]"
    for bad in ("no json", "[NaN]", "[1,]", "[" * 100000):
        try:
            minify_json(bad)
            raise AssertionError(f"{bad[:9]} is not valid JSON")
        except ValueError:
            pass
    copy(text_md("Mixed Case", **{"text/html": b"<b>Mixed Case</b>"}))
    newest = lambda: db.execute("SELECT max(id) FROM items").fetchone()[0]  # pinned entries are above it in the list
    mixed = newest()
    win.popup()
    menu, actions = win.entry_menu(mixed)
    named = lambda menu: {a.text().split("\t")[0]: a for a in menu.actions()}
    assert "Open" not in named(menu) and "Save image as..." not in named(menu), "only where it applies"
    upper = named(named(menu)["Paste transformed"].menu())["UPPERCASE"]
    actions[upper](win.find(mixed))
    QTest.qWait(PASTE_DELAY_MS + 200)
    assert pasted[-1] == "MIXED CASE" and not cb.mimeData().hasHtml() and not win.isVisible()
    assert load(db, mixed).text() == "Mixed Case", "the entry stays unchanged"
    win.popup()
    before = list(pasted)
    win.paste_transformed(win.find(mixed), format_json)
    QTest.qWait(PASTE_DELAY_MS + 50)
    assert pasted == before and win.isVisible() and "not valid JSON" in win.hint.text()

    # P20: only web and mail links and single files that are no programs are opened
    for good in ("https://example.com/a?b=c#d", " HTTP://example.com\n", "mailto:a@example.com"):
        assert web_link(good), good
    for bad in ("", None, "https://a.example https://b.example", "see https://example.com", "https://", "mailto:",
                "file:///etc/passwd", "ms-msdt:/id", "javascript:alert(1)", "example.com", "C:\\x.exe"):
        assert web_link(bad) is None, bad

    def file_entry(*names):
        md = QMimeData()
        md.setUrls([QUrl.fromLocalFile(os.path.join(tmp.name, name)) for name in names])
        copy(md)
        return newest()
    for name in ("note.txt", "tool.SH", "plain"):
        with open(os.path.join(tmp.name, name), "w") as f:
            f.write("x")
    assert runs_code(os.path.join(tmp.name, "tool.SH")) and runs_code("C:/x/setup.exe. ") and runs_code("/x/A.app/")
    assert not runs_code(os.path.join(tmp.name, "note.txt")) and not runs_code(tmp.name)
    os.mkdir(os.path.join(tmp.name, "example.com"))
    os.mkdir(os.path.join(tmp.name, "B.app"))
    assert not runs_code(os.path.join(tmp.name, "example.com")), "a folder is no program"
    assert runs_code(os.path.join(tmp.name, "B.app")) == MAC
    if not WIN:
        for name, program in (("python3.13", True), ("tool-1.2", True), ("x.unknowntype", True), ("a.pdf", False)):
            with open(os.path.join(tmp.name, name), "w") as f:
                f.write("x")
            os.chmod(os.path.join(tmp.name, name), 0o700)
            assert runs_code(os.path.join(tmp.name, name)) == program, name
        assert not runs_code(os.path.join(tmp.name, "plain"))
        os.chmod(os.path.join(tmp.name, "plain"), 0o700)
        os.symlink(os.path.join(tmp.name, "tool.SH"), os.path.join(tmp.name, "link.txt"))
        assert runs_code(os.path.join(tmp.name, "plain")) and runs_code(os.path.join(tmp.name, "link.txt"))
    global QDesktopServices, show_in_folder
    opened, real = [], (QDesktopServices, show_in_folder)

    class QDesktopServices:  # PyQt does not call Python functions set with setUrlHandler()
        openUrl = staticmethod(lambda url: opened.append(url.toString()) or True)
    show_in_folder = opened.append
    try:
        copy(text_md("https://example.com/x"))
        link_id = newest()
        win.popup()
        assert named(win.entry_menu(link_id)[0])["Open"].isEnabled()
        win.refresh(select=[link_id])
        win.activateWindow()
        assert QTest.qWaitForWindowActive(win, 1000)
        key(Qt.Key.Key_O, Qt.KeyboardModifier.ControlModifier)
        assert opened == ["https://example.com/x"] and not win.isVisible(), "Ctrl+O opens the link"
        note, tool, both = file_entry("note.txt"), file_entry("tool.SH"), file_entry("note.txt", "tool.SH")
        win.popup()
        win.open_entry(win.find(note))
        assert opened[-1].endswith("/note.txt") and len(opened) == 2
        win.popup()
        for entry, hint in ((tool, "Programs"), (both, "single"), (mixed, "single")):
            win.open_entry(win.find(entry))
            assert len(opened) == 2 and hint in win.hint.text() and win.isVisible(), f"not opened: {hint}"
        menu, actions = win.entry_menu(tool)
        assert not named(menu)["Open"].isEnabled() and not named(menu)["Paste transformed"].isEnabled()
        copy(text_md("https://example.com/?q={clipboard}"))
        assert win.link_or_files(newest())[0], "no snippet: braces are normal text"
        win.info[newest()] = (False, False, True)
        assert win.link_or_files(newest())[0] is None, "the clipboard is never sent to a website"
        actions[named(menu)["Show in folder"]](win.find(tool))
        assert opened[-1].endswith("tool.SH") and len(opened) == 3
    finally:
        QDesktopServices, show_in_folder = real

    # P21: the image is saved as PNG under the proposed name
    names = []

    def save_as(path):
        dialog = app.activeModalWidget()
        names.append(os.path.basename(dialog.selectedFiles()[0]))
        dialog.findChild(QLineEdit).setText(path)  # selectFile() keeps the name while the field has the focus
        dialog.accept()
    win.popup()
    assert "Save image as..." in named(win.entry_menu(picture_id)[0])
    target = os.path.join(tmp.name, "saved.png")
    QTimer.singleShot(100, lambda: save_as(target))
    win.save_image(win.find(picture_id))
    assert QImage(target).width() == 10 and "saved" in win.hint.text() and win.isVisible()
    assert names[0].startswith("Clipboard-20") and names[0].endswith(".png"), names
    win.save_image(win.find(mixed))
    assert "no image" in win.hint.text()

    # P22: several entries, marked from the search field and with the mouse, are pasted in the order of selection
    Ctrl, Shift = Qt.KeyboardModifier.ControlModifier, Qt.KeyboardModifier.ShiftModifier
    with db:
        db.execute("DELETE FROM items")

    def click(row, mods=Qt.KeyboardModifier.NoModifier):
        QTest.mouseClick(win.list.viewport(), Qt.MouseButton.LeftButton, mods,
                         win.list.visualItemRect(win.list.item(row)).center())

    def show_picker():
        win.popup()
        assert QTest.qWaitForWindowActive(win, 1000)

    def settle():
        QTest.qWait(PASTE_DELAY_MS + 200)
        return pasted[-1]
    entry = {}
    for text in ("D", "C\n", "B", "A"):  # A is on top
        copy(text_md(text, **{"text/html": b"<b>x</b>"}))
        entry[text.strip()] = newest()
    letters = lambda: "".join(next(k for k, v in entry.items() if v == i) for i in win.order)
    show_picker()
    key(Qt.Key.Key_Down, Shift)
    assert letters() == "AB", "Shift+Down right after opening starts at the selected top entry"
    key(Qt.Key.Key_Down, Shift)
    key(Qt.Key.Key_Down, Shift)
    key(Qt.Key.Key_Up, Shift)
    assert letters() == "ABC" and win.preview_text.toPlainText() == "A\nB\nC\n", "the preview shows the result"
    click(2)
    assert letters() == "C", "a click without modifier selects one entry again"
    key(Qt.Key.Key_Up, Shift)
    key(Qt.Key.Key_Up, Shift)
    assert letters() == "CBA", "a range marked upwards runs from the bottom to the top"
    click(3)
    click(1, Shift)
    assert letters() == "DCB", "Shift+click counts from the first click"
    click(3)
    click(0, Ctrl)
    click(2, Ctrl)
    click(1, Ctrl)
    click(0, Ctrl)
    assert letters() == "DCB", "Ctrl+click adds and removes"
    click(0)
    click(3, Ctrl)
    click(1, Shift)
    assert letters() == "ADCB", "a range after Ctrl+click keeps what was selected before in front"
    click(0)
    click(2, Ctrl)
    click(2, Ctrl)
    win.list.clearSelection()  # a click below the list
    assert letters() == "A" and win.list.item(0).isSelected(), "the deselected entry must not come back"
    click(3)
    click(2, Ctrl)
    click(1, Ctrl)
    copy(text_md("meanwhile"))
    assert letters() == "DCB" and len(win.list.selectedItems()) == 3, "a copy keeps the selection and its order"
    key(Qt.Key.Key_Return)
    assert settle() == "D\nC\nB" and not cb.mimeData().hasHtml() and not win.isVisible(), "one line break each"
    assert count("dect(text)='D' || char(10) || 'C' || char(10) || 'B'") == 1, "the result is a new entry"
    show_picker()
    click(win.list.row(win.find(entry["A"])))
    click(win.list.row(win.find(entry["A"])), Ctrl)
    assert letters() == "A", "the last selected entry stays selected"
    click(win.list.row(win.find(entry["D"])), Ctrl)
    menu, actions = win.entry_menu(entry["D"])
    usable = lambda menu: {title for title, action in named(menu).items() if action.isEnabled()}
    assert usable(menu) == {"Paste", "Paste as plain text", "Edit and paste...", "Paste transformed", "Pin",
                            "New snippet...", "Delete"}, usable(menu)
    for shortcut in (Qt.Key.Key_O, Qt.Key.Key_S):
        win.hint.clear()
        key(shortcut, Ctrl)
        assert "single entry" in win.hint.text() and win.isVisible()
    actions[named(named(menu)["Paste transformed"].menu())["lowercase"]](win.find(entry["A"]))
    assert settle() == "a\nd"
    show_picker()
    win.refresh(select=[entry["B"]])
    win.toggle_pin(win.chosen())
    click(win.list.row(win.find(entry["C"])), Ctrl)
    key(Qt.Key.Key_P, Ctrl)
    assert letters() == "BC" and win.info[entry["B"]][0] and win.info[entry["C"]][0], "one unpinned: pin them all"
    key(Qt.Key.Key_P, Ctrl)
    assert letters() == "BC" and count("pinned=1") == 0, "all pinned: unpin them all"
    QTimer.singleShot(100, lambda: edit_once("both edited"))
    key(Qt.Key.Key_E, Ctrl)
    assert settle() == "both edited" and edits[-1] == "B\nC\n"
    show_picker()
    win.refresh(select=[entry["C"]])
    click(win.list.row(win.find(entry["D"])), Ctrl)
    pastes = len(pasted)
    key(Qt.Key.Key_1, Qt.KeyboardModifier.AltModifier)
    assert settle() == "both edited" and len(pasted) == pastes + 1, "Alt+1 pastes that entry only"
    # files become one list, without a stored "cut"; images and mixtures are refused with a hint
    note, tool = file_entry("note.txt"), file_entry("tool.SH", "note.txt")
    picture = QMimeData()  # the clipboard owned and deleted the last one
    picture.setImageData(img)
    copy(picture)
    picture_id = newest()
    show_picker()
    win.refresh(select=[tool, note])
    assert win.preview_text.toPlainText().splitlines() == [
        QDir.toNativeSeparators(os.path.join(tmp.name, n)) for n in ("tool.SH", "note.txt")], "each file once"
    key(Qt.Key.Key_Return)
    settle()
    assert [os.path.basename(u.toLocalFile()) for u in cb.mimeData().urls()] == ["tool.SH", "note.txt"]
    if not (MAC or WIN):
        assert bytes(cb.mimeData().data("x-special/gnome-copied-files")).startswith(b"copy\nfile:///")
    show_picker()
    before = list(pasted)
    for mixture in ([note, entry["A"]], [picture_id, entry["A"]], [picture_id, note]):
        win.refresh(select=mixture)
        assert win.preview_text.toPlainText() == NOT_TOGETHER
        assert "Paste" not in usable(win.entry_menu(mixture[0])[0]) and "Delete" in usable(win.entry_menu(mixture[0])[0])
        for action in (lambda: key(Qt.Key.Key_Return), lambda: key(Qt.Key.Key_Return, Shift), lambda: key(Qt.Key.Key_E, Ctrl)):
            win.hint.clear()
            action()
            assert win.hint.text() == NOT_TOGETHER and win.isVisible() and win.ocr_job is None
    QTest.qWait(PASTE_DELAY_MS + 50)
    assert pasted == before, "nothing pasted"

    # P23: Ctrl+Z brings deleted entries back step by step, with name, pin, formats and place, until the picker closes
    rows = lambda: (db.execute(f"SELECT {ITEM_COLUMNS} FROM items ORDER BY id").fetchall(),
                    sorted(db.execute("SELECT item_id, mime, data FROM formats").fetchall()))
    win.rename(entry["A"], "Name of A")
    win.refresh(select=[entry["A"]])
    win.toggle_pin(win.chosen())
    before, places = rows(), shown_ids()
    key(Qt.Key.Key_Delete)
    assert "restores it" in win.hint.text()
    win.refresh(select=[entry["D"], entry["B"], picture_id])
    key(Qt.Key.Key_Delete)
    assert count() == len(places) - 4 and "3 entries" in win.hint.text()
    assert not {entry["A"], entry["B"], entry["D"], picture_id} & {i for (i,) in db.execute("SELECT id FROM items")}
    key(Qt.Key.Key_Z, Ctrl)
    assert count() == len(places) - 1 and win.order == [entry["D"], entry["B"], picture_id], "deleted together, back together"
    assert named(win.entry_menu(entry["D"])[0])["Undo delete"].isEnabled()
    key(Qt.Key.Key_Z, Ctrl)
    assert rows() == before and shown_ids() == places, "everything is as it was"
    assert not win.deleted and not named(win.entry_menu(entry["D"])[0])["Undo delete"].isEnabled()
    QTest.keyClicks(win.search, "x")
    key(Qt.Key.Key_Z, Ctrl)
    assert win.search.text() == "" and rows() == before, "nothing to restore: undo typing as before"
    win.delete(win.find(entry["A"]))  # copied again meanwhile, without the HTML: no duplicate, name and pin come back
    copy(text_md("A"))
    win.undo_delete()
    again = db.execute("SELECT id, pinned, dect(name) FROM items WHERE dect(text)='A'").fetchall()
    assert len(again) == 1 and again[0][1:] == (1, "Name of A") and load(db, again[0][0]).html() == "<b>x</b>", again
    copy(text_md("turned", **{"text/html": b"<b>x</b>"}))
    win.delete(win.find(newest()))
    turned = save_snippet(db, "turned", "")
    win.undo_delete()
    assert load(db, turned).formats() == ["text/plain"] and count("dect(text)='turned'") == 1, "snippets stay plain"
    win.delete(win.find(turned))
    win.delete(win.find(entry["B"]))
    win.hide()
    show_picker()
    key(Qt.Key.Key_Z, Ctrl)
    assert not win.deleted and win.find(entry["B"]) is None, "closing the picker makes the deletion final"
    win.delete(win.find(entry["D"]))
    win.clear_history()
    win.undo_delete()
    assert win.find(entry["D"]) is None, "clear history is final"
    disk_path = os.path.join(tmp.name, "undo.db")  # S4 stays: overwritten in the file at once
    disk = Window(open_db(disk_path, secret), win.settings)
    with disk.db:
        disk.db.execute("INSERT INTO items(ts, hash, text) VALUES(1, 'x', ?)", (b"undo marker" * 9,))
    with open(disk_path, "rb") as f:
        assert b"undo marker" in f.read()
    disk.refresh()
    disk.delete(disk.find(disk.db.execute("SELECT id FROM items WHERE hash='x'").fetchone()[0]))
    with open(disk_path, "rb") as f:
        assert b"undo marker" not in f.read() and disk.deleted, "gone from the file, kept in memory"
    disk.db.close()
    cb.dataChanged.disconnect(disk.capture)

    # P24: input fields of snippets are asked once per name and inserted literally
    assert input_fields(["{input:A} {input: B =b=c} {input:A=a}", "{input:} {input: } {input:x{y}} {Input:C}"]) == {
        "A": "a", "B": "b=c"}
    asked = []

    def answer(*texts, accept=True):
        dialog = app.activeModalWidget()
        fields = dialog.findChildren(QLineEdit)
        asked.append([(f.accessibleName(), f.text()) for f in fields])
        for field, text in zip(fields, texts):
            field.setText(text)
        QTest.keyClick(fields[-1], Qt.Key.Key_Return if accept else Qt.Key.Key_Escape)
    letter = save_snippet(db, "Dear {input:Name},\nsee {input:Topic=the offer}. {input:Name} {odd}", "Letter")
    short = save_snippet(db, "{input:Name}/{clipboard}", "Short")
    copy(text_md("clip {input:Name}"))
    show_picker()
    win.refresh(select=[letter])
    QTimer.singleShot(100, lambda: answer("no", accept=False))
    key(Qt.Key.Key_Return)
    assert win.isVisible() and asked == [[("Name", ""), ("Topic", "the offer")]], asked
    QTimer.singleShot(100, lambda: answer("{date}"))
    key(Qt.Key.Key_Return)
    assert settle() == "Dear {date},\nsee the offer. {date} {odd}", "typed braces stay as they are"
    show_picker()
    win.refresh(select=[short, letter])
    copy(text_md("clip {input:Name}"))
    QTimer.singleShot(100, lambda: answer("Jo", ""))
    key(Qt.Key.Key_Return)
    assert settle() == "Jo/clip {input:Name}\nDear Jo,\nsee . Jo {odd}" and len(asked) == 3, "one dialog for all"
    assert asked[-1] == [("Name", ""), ("Topic", "the offer")], "inputs are not remembered"
    show_picker()
    win.refresh(select=[short])
    copy(text_md("clip"))
    QTimer.singleShot(100, lambda: (QTimer.singleShot(200, lambda: edit_once("done")), answer("Jo")))
    key(Qt.Key.Key_E, Ctrl)
    assert settle() == "done" and edits[-1] == "Jo/clip", "the fields come before editing"
    assert load(db, short).text() == "{input:Name}/{clipboard}", "the snippet is unchanged"

    def choose(row):
        box, field = (app.activeModalWidget().findChild(kind) for kind in (QComboBox, QLineEdit))
        chosen.append((box.accessibleName(), [box.itemText(n) for n in range(box.count())], box.currentText()))
        assert not box.isEditable() and field.text() == "24/7", "a slash is no choice"
        box.setCurrentIndex(row)
        app.activeModalWidget().accept()
    chosen = []
    for row, want in ((0, "Dear Mr X, 24/7"), (1, "Dear Ms X, 24/7")):
        QTimer.singleShot(100, lambda: choose(row))
        fields = input_dialog(win, input_fields(["Dear {input:Title=Mr| Ms |Mr} X, {input:Hours=24/7}"]))
        assert fill_placeholders("Dear {input:Title=Mr| Ms |Mr} X, {input:Hours=24/7}", "", fields) == want
    assert chosen == [("Title", ["Mr", "Ms"], "Mr")] * 2, chosen

    # P25: exported snippets come back with the same name and text, an import only adds
    samples = [("Reply: a/b?", "Line 1\r\n\u00fc\u00df\u00a0{date} {input:X=1}\n"), ("100% %41 sure", "x1"), (".hidden", "x2"), ("con", "x3"),
               ("same", "x4"), ("Same", "x5"), ("same (2)", "x6"), ("", "No name:\nmore"), ("\u20ac" * 100, "x7")]
    made = [save_snippet(db, text, name) for name, text in samples]
    outbox = os.path.join(tmp.name, "outbox")
    os.mkdir(outbox)
    folder, written, skipped = export_snippets(db, outbox, made)
    files = sorted(os.listdir(folder))
    assert os.stat(folder).st_mode == os.stat(outbox).st_mode, "usual permissions, another computer must read it"
    assert (written, skipped) == (len(samples), []) and files == sorted([
        "Reply%3A a%2Fb%3F.txt", "100% %2541 sure.txt", "%2Ehidden.txt", "%63on.txt", "same.txt", "Same (2).txt",
        "same (2) (2).txt", "No name%3A more.txt", "\u20ac" * 80 + ".txt"]), files
    with open(os.path.join(folder, files[files.index("Reply%3A a%2Fb%3F.txt")]), "rb") as f:
        assert f.read() == samples[0][1].encode(), "only the text, byte by byte"
    paths = [os.path.join(folder, name) for name in files]
    assert import_snippets(db, paths) == (0, len(samples), []), "all are there already"
    assert count("dect(name)='Same'") == 1, "a snippet keeps its name"
    drop = lambda: db.executemany("DELETE FROM items WHERE id=?", [(i,) for i in made])
    with db:
        drop()
    assert import_snippets(db, paths) == (len(samples), 0, [])
    back = {text: (i, name) for i, name, text in db.execute("SELECT id, dect(name), dect(text) FROM items WHERE snippet=1")}
    made = [back[text][0] for _, text in samples]
    renamed = {"x5": "Same (2)", "x6": "same (2) (2)", "No name:\nmore": "No name: more", "x7": "\u20ac" * 80}
    assert [back[text][1] for _, text in samples] == [renamed.get(text, name) for name, text in samples], back

    def text_file(name, data):
        with open(os.path.join(tmp.name, name), "wb") as f:
            f.write(data)
        return f.name
    copy(text_md("named entry", **{"text/html": b"<b>x</b>"}))
    win.rename(newest(), "Own name")
    copy(text_md("plain entry"))
    inbox = [text_file("n1.txt", b"named entry"), text_file("n2.TXT", b"\xef\xbb\xbfplain entry"), text_file("same.txt", b"other"),
             text_file("empty.txt", b" \n"), text_file("latin.txt", b"\xfc"), text_file("big.txt", b"x" * 101),
             os.path.join(tmp.name, "gone.txt")]
    added, known, skipped = import_snippets(db, inbox, 100)
    assert (added, known, [name for name, _ in skipped]) == (3, 0, ["empty.txt", "latin.txt", "big.txt", "gone.txt"]), skipped
    assert all(tmp.name not in reason for _, reason in skipped)
    got = dict(db.execute("SELECT dect(text), dect(name) FROM items WHERE snippet=1 AND pinned=1"))
    assert (got["named entry"], got["plain entry"], got["other"], got["x4"]) == ("Own name", "n2", "same", "same")
    assert count("dect(text)='named entry'") == 1 and count("dect(name)='same'") == 2
    made += [i for i, text in db.execute("SELECT id, dect(text) FROM items") if text in ("named entry", "plain entry", "other")]
    accents = open_db(":memory:", secret)
    for text, name in (("composed", "Caf\u00e9"), ("combined", "Cafe\u0301")):  # one file name for macOS
        save_snippet(accents, text, name)
    assert accents.execute("SELECT count(*) FROM items WHERE dect(name)='Caf\u00e9'").fetchone()[0] == 2, "names are NFC"
    with accents:  # as stored before 1.7.0
        accents.execute("UPDATE items SET name=enc(?) WHERE dect(text)='combined'", ("Cafe\u0301",))
    twins = os.path.join(tmp.name, "twins")
    os.mkdir(twins)
    real_strftime, time.strftime = time.strftime, lambda *_: "same second"
    try:
        folder = export_snippets(accents, twins)[0]
        assert sorted(os.listdir(folder)) == sorted(["Caf\u00e9.txt", "Cafe\u0301 (2).txt"])
        try:
            export_snippets(accents, twins)
            raise AssertionError("an existing folder must not be written to")
        except FileExistsError:
            pass
    finally:
        time.strftime = real_strftime

    real_open, real_remove = open, os.remove

    class FullDisk:  # the file is created, but writing fails
        def __init__(self, path):
            self.path = path
            real_open(path, "xb").close()

        def __enter__(self):
            return self

        def __exit__(self, *_):
            pass

        def write(self, _):
            raise OSError(28, "No space left on device", self.path)

    def no_remove(path):
        raise OSError(5, "Input/output error", path)

    def export_failing(parent, fails, remove=real_remove):
        os.mkdir(os.path.join(tmp.name, parent))
        globals()["open"] = lambda path, mode: (  # hides the built-in one
            FullDisk(path) if fails(os.path.basename(path)) else real_open(path, mode))
        os.remove = remove
        try:
            return export_snippets(accents, os.path.join(tmp.name, parent))
        finally:
            del globals()["open"]
            os.remove = real_remove
    composed, full_disk = lambda file: file == "Caf\u00e9.txt", "The file cannot be written: No space left on device."
    folder, written, skipped = export_failing("single", composed)
    assert (written, skipped) == (1, [("Caf\u00e9", full_disk)])
    assert os.listdir(folder) == ["Cafe\u0301.txt"], "one failure stops nothing, leaves no half file and frees the name"
    folder, written, skipped = export_failing("pulled", composed, no_remove)
    assert written == 1 and skipped[0][1] == full_disk + " An incomplete file may be left in the folder.", skipped
    assert "Cafe\u0301 (2).txt" in os.listdir(folder), "the name of the left file stays taken"
    folder, written, skipped = export_failing("none", lambda file: True)
    assert written == 0 and len(skipped) == 2 and not os.path.exists(folder), "no empty folder stays"
    accents.execute("CREATE TRIGGER no_mark BEFORE UPDATE ON items BEGIN SELECT raise(ABORT, 'disk full'); END")
    try:
        save_snippet(accents, "half stored", "")
        raise AssertionError("the error must reach the dialog")
    except sqlite3.Error:
        pass
    accents.execute("DROP TRIGGER no_mark")
    assert accents.execute("SELECT count(*) FROM items").fetchone()[0] == 2, "no plain entry may stay behind"
    split = text_file("Gru\u0308n.txt", b"split accent")
    assert import_snippets(accents, [split]) == (1, 0, [])
    assert accents.execute("SELECT count(*) FROM items WHERE dect(name)='Gr\u00fcn'").fetchone()[0] == 1
    accents.execute("CREATE TRIGGER no_space BEFORE INSERT ON items BEGIN SELECT raise(ABORT, 'disk full'); END")
    assert import_snippets(accents, inbox[:2]) == (0, 0, [("n1.txt", "disk full"), ("n2.TXT", "disk full")])
    accents.close()
    full = open_db(":memory:", secret)  # a full history loses nothing to a new snippet
    with full:
        full.executemany("INSERT INTO items(ts, hash, text) VALUES(?, ?, 'x')", [(i, str(i)) for i in range(MAX_ITEMS)])
    assert import_snippets(full, inbox[:3])[0] == 3
    assert full.execute("SELECT count(*) FROM items WHERE pinned=0").fetchone()[0] == MAX_ITEMS
    full.close()

    # P25: the way through the menu, the settings and the dialogs; the log gets numbers only
    said, records = [], []

    def in_file_dialog(typed):
        dialog = app.activeModalWidget()
        assert isinstance(dialog, QFileDialog), dialog
        dialog.findChild(QLineEdit).setText(typed)
        QTimer.singleShot(200, close_message)
        box = dialog.findChild(QDialogButtonBox)  # accept() is out of reach, Qt made this dialog
        next(b for b in box.buttons() if box.buttonRole(b) == QDialogButtonBox.ButtonRole.AcceptRole).click()

    def close_message():
        said.append(app.activeModalWidget().text())
        app.activeModalWidget().accept()

    def in_settings():
        dialog = app.activeModalWidget()
        button = {b.text(): b for b in dialog.findChildren(QPushButton)}
        QTimer.singleShot(100, lambda: in_file_dialog(os.path.join(tmp.name, "all")))
        button["Export all..."].click()
        QTimer.singleShot(100, lambda: in_file_dialog(f'"{inbox[3]}" "{paths[0]}"'))
        button["Import..."].click()
        dialog.reject()
    handler, level = logging.Handler(), log.level
    handler.emit = lambda record: records.append(record.getMessage())
    log.addHandler(handler)
    log.setLevel(logging.INFO)
    try:
        show_picker()
        copy(text_md("no snippet"))
        plain = newest()
        win.refresh(select=[plain, letter])
        menu, actions = win.entry_menu(letter)
        os.mkdir(os.path.join(tmp.name, "some"))
        os.mkdir(os.path.join(tmp.name, "all"))
        QTimer.singleShot(100, lambda: in_file_dialog(os.path.join(tmp.name, "some")))
        actions[named(menu)["Export snippets..."]](win.find(letter))
        assert said[-1].startswith("1 exported") and "not encrypted" in said[-1] and win.isVisible(), said
        exported = lambda name: [files for _, _, files in os.walk(os.path.join(tmp.name, name))][-1]
        assert exported("some") == ["Letter.txt"], "only the snippets of the selection"
        win.refresh(select=[plain])
        assert not named(win.entry_menu(plain)[0])["Export snippets..."].isEnabled()
        QTimer.singleShot(100, in_settings)
        settings_dialog(win)
        assert len(exported("all")) == count("snippet=1") and said[-2].startswith(f"{len(exported('all'))} exported"), said
        assert said[-1] == "0 imported, 1 already there, 1 skipped.\n\nempty.txt: The text is empty.", said[-1]
        real_unlock, win.unlock, win.locked, win.notice = win.unlock, lambda: None, True, "History locked"
        for work in (win.export_dialog, win.import_dialog):
            QTimer.singleShot(100, close_message)
            work(win)
            assert said[-1] == "History locked"
        win.unlock, win.locked, win.notice = real_unlock, False, None
        real_export = export_snippets

        def failing(result):
            if isinstance(result, Exception):
                raise result
            return result
        try:
            for result, message in (
                    (OSError(28, "No space left", os.path.join(tmp.name, "all")), "nothing was written: No space left."),
                    (sqlite3.DatabaseError("malformed"), "nothing was written: malformed."),
                    (("folder", 1, [("A", "why")]), "1 could not be exported and are missing:\n\nA: why"),
                    (("folder", 0, [("A", "why")]), "failed, no snippet was exported.\n\nA: why")):
                globals()["export_snippets"] = lambda *_, result=result: failing(result)
                QTimer.singleShot(100, lambda: in_file_dialog(os.path.join(tmp.name, "all")))
                win.export_dialog(win)
                assert said[-1].endswith(message), said[-1]
        finally:
            globals()["export_snippets"] = real_export
        real_db, win.db = win.db, open_db(":memory:", secret)
        try:
            win.db.execute("DROP TABLE items")
            QTimer.singleShot(100, close_message)
            win.export_dialog(win)
            assert "nothing was written: no such table" in said[-1], said[-1]
        finally:
            win.db.close()
            win.db = real_db
        db.execute("CREATE TEMP TRIGGER no_change BEFORE UPDATE ON main.items BEGIN SELECT raise(ABORT, 'disk full'); END")
        db.execute("CREATE TEMP TRIGGER no_delete BEFORE DELETE ON main.items BEGIN SELECT raise(ABORT, 'disk full'); END")
        db.execute("CREATE TEMP TRIGGER no_undo BEFORE INSERT ON main.items BEGIN SELECT raise(ABORT, 'disk full'); END")
        lost = win.deleted
        try:
            win.deleted = [([(999999, 0, "h", None, None, "x", 0, None, 0)], [])]
            for change in (lambda: win.rename(plain, "New"), lambda: win.toggle_pin(win.find(plain)),
                           lambda: win.delete(win.find(plain)), win.undo_delete):
                win.hint.setText("")
                change()
                assert win.hint.text() == "This could not be saved: disk full."
            assert len(win.deleted) == 1, "the next undo can still restore it"
        finally:
            win.deleted = lost
            for name in ("no_change", "no_delete", "no_undo"):
                db.execute(f"DROP TRIGGER {name}")

        def save_on_full_disk():  # the dialog must stay open and say why
            dialog = app.activeModalWidget()
            dialog.findChild(QPlainTextEdit).setPlainText("never stored")
            dialog.findChild(QDialogButtonBox).button(QDialogButtonBox.StandardButton.Save).click()
            said.append(dialog.findChild(QLabel, "error").text() if dialog.isVisible() else "closed")
            dialog.reject()
        db.execute("CREATE TEMP TRIGGER no_space BEFORE INSERT ON main.items BEGIN SELECT raise(ABORT, 'disk full'); END")
        try:
            QTimer.singleShot(100, save_on_full_disk)
            win.edit_snippet(None)
        finally:
            db.execute("DROP TRIGGER no_space")
        assert said[-1] == "disk full" and records[-1] == "Saving a snippet failed: disk full", (said[-1], records[-1])
        ours = [line for line in records if line.startswith("Snippets ")]
        assert len(ours) == 5 and "failed: 1 ['why']" in ours[-1] and not any("Letter" in line or tmp.name in line for line in records), records
    finally:
        log.removeHandler(handler)
        log.setLevel(level)
    with db:
        drop()
    win.refresh()

    # P1 macOS: the system accepts the hotkey without a permission, and its event opens the picker
    if MAC:
        assert type(mac_permission()) is bool
        for spec, code in (("<ctrl>+<alt>+k", 40), (HOTKEY, MAC_KEY_V)):  # another one, then the default again
            hotkey_mac(win, [(spec, code, win.hotkey), ("<ctrl>+<alt>+p", 35, win.plain_hotkey)])
            assert win.hotkey_off() == 0, "switching the hotkeys off must work"
        hotkey_mac(win, [(HOTKEY, MAC_KEY_V, win.hotkey), ("<ctrl>+<alt>+p", 35, win.plain_hotkey)])
        popups, real_popup, real_plain = [], win.popup, win.paste_plain
        win.popup = lambda: (popups.append(1), real_popup())
        win.paste_plain = lambda: popups.append(2)
        import ctypes
        carbon = ctypes.CDLL("/System/Library/Frameworks/Carbon.framework/Carbon")
        carbon.GetApplicationEventTarget.restype = ctypes.c_void_p
        carbon.CreateEvent.argtypes = [ctypes.c_void_p, ctypes.c_uint32, ctypes.c_uint32, ctypes.c_double,
                                       ctypes.c_uint32, ctypes.POINTER(ctypes.c_void_p)]
        carbon.SendEventToEventTarget.argtypes = [ctypes.c_void_p, ctypes.c_void_p]
        event = ctypes.c_void_p()
        assert carbon.CreateEvent(None, 0x6B657962, 5, 0, 0, ctypes.byref(event)) == 0
        win.hide()
        assert carbon.SendEventToEventTarget(event, carbon.GetApplicationEventTarget()) == 0
        QTest.qWait(100)
        assert win.isVisible() and popups == [1], "the hotkey opens the picker, once"
        carbon.SetEventParameter.argtypes = [ctypes.c_void_p, ctypes.c_uint32, ctypes.c_uint32, ctypes.c_ulong, ctypes.c_void_p]
        which = (ctypes.c_uint32 * 2)(0x436C6970, 2)  # P26: the event names the hotkey that was pressed
        assert carbon.SetEventParameter(event, 0x2D2D2D2D, 0x686B6964, 8, which) == 0
        assert carbon.SendEventToEventTarget(event, carbon.GetApplicationEventTarget()) == 0
        QTest.qWait(100)
        assert popups == [1, 2], "the second hotkey pastes without formatting"
        win.popup, win.paste_plain = real_popup, real_plain
        stop_hotkey(win)

    # O9: the window follows the permission and switches direct paste on and off; it can be switched off at start
    state, paste_stub = [False], win.send_paste
    check = lambda request=False: state[0]
    assert permission_window(win, True, check) and win.send_paste is None
    status = lambda name: win.permissions.findChild(QLabel, name).text()
    assert "missing" in status("paste") and "Override" in status("state")
    state[0] = True
    QTest.qWait(2300)
    assert "allowed" in status("paste") and win.send_paste is paste_mac
    assert not permission_window(win, True, check), "nothing missing: no window at start"
    state[0] = False
    QTest.qWait(2300)
    assert "missing" in status("paste") and win.send_paste is None, "taken away again"
    win.permissions.findChild(QCheckBox).setChecked(False)
    win.permissions.reject()
    assert not permission_window(win, True, check), "switched off at start"
    assert permission_window(win, False, check), "the tray menu still opens it"
    win.permissions.reject()
    win.send_paste = paste_stub
    assert restart_command("h.db") == autostart_command("h.db"), "from source: the same command"
    real_executable = sys.executable
    sys.frozen, sys.executable = True, "/Applications/Clipboard.app/Contents/MacOS/Clipboard"
    try:
        assert restart_command() == ["open", "-n", "/Applications/Clipboard.app"]
        assert restart_command("h.db")[3:] == ["--args", "--db", os.path.abspath("h.db")]
    finally:
        del sys.frozen
        sys.executable = real_executable
    win.hide()
    win.clear_history()
    assert count("snippet=1") == 2 and count("pinned=0") == 0, "clear history keeps snippets"
    win.hide()

    # O2: autostart entry is created with this script and removed again (temp path or registry key, real login
    # items untouched)
    entry = (rf"Software\Clipboard-selftest-{os.getpid()}\Clipboard" if WIN else
             os.path.join(tmp.name, "autostart", "clipboard.plist" if MAC else "clipboard.desktop"))

    def stored():
        if WIN:
            import winreg
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, entry.rsplit("\\", 1)[0]) as handle:
                return winreg.QueryValueEx(handle, "Clipboard")[0].encode()
        with open(entry, "rb") as f:
            return f.read()
    set_autostart(True, entry)
    assert autostart_on(entry) and os.path.abspath(__file__).encode() in stored()
    set_autostart(False, entry)
    assert not autostart_on(entry)
    set_autostart(True, entry, db="history.db")
    assert os.path.abspath("history.db").encode() in stored(), "autostart must keep --db"
    if WIN:
        import winreg
        winreg.DeleteKeyEx(winreg.HKEY_CURRENT_USER, entry.rsplit("\\", 1)[0])  # the value goes with its key
    assert desktop_quote('/a b/$x "y" 100%\\') == '"/a b/\\\\$x \\\\"y\\\\" 100%%\\\\\\\\"'

    # O1: a hand-edited typo in settings.ini falls back to the default instead of stopping the app
    win.settings.setValue("history_size", "abc")
    win.load_settings()
    assert win.max_items == MAX_ITEMS
    win.hotkey_spec = "v"
    assert start_hotkey(win) == ["v"], "a hotkey without modifier must be rejected"
    # P26: one hotkey that does not work leaves the other one alone
    setup, tried = "hotkey_mac" if MAC else "hotkey_pynput", []
    real_setup = globals()[setup]
    globals()[setup] = lambda w, hotkeys: tried.append([spec for spec, _, _ in hotkeys])
    try:
        for win.hotkey_spec, win.plain_spec, failed in (("<f1>", "<f2>", []), ("v", "<f2>", ["v"]), ("<f1>", "p", ["p"]),
                                                        ("v", "p", ["v", "p"]),
                                                        ("<shift>+<f1>", "<F1>+<shift>", ["<F1>+<shift>"])):
            assert start_hotkey(win) == failed, (win.hotkey_spec, win.plain_spec)
        assert tried == [["<f1>", "<f2>"], ["<f2>"], ["<f1>"], ["<shift>+<f1>"]], tried
    finally:
        globals()[setup], win.plain_spec, win.send_paste = real_setup, "", None

    # O3: a second start finds the first one and makes it show its window
    # full path (Windows: own pipe name): a private socket, no clash with a running app
    name = f"Clipboard-selftest-{os.getpid()}" if WIN else os.path.join(tmp.name, "instance")
    assert not notify_running(name)
    shown = []
    server = listen(name, lambda: shown.append(True))
    if server.isListening():
        assert notify_running(name)
        QTest.qWait(100)
        assert shown == [True], "the running instance must open its window"
        server.close()
    else:  # e.g. a sandbox without Unix sockets; the app then runs without the check
        print("selftest: single instance part skipped, local sockets not allowed here")
    print("selftest ok")
    return 0


def main():
    parser = argparse.ArgumentParser(description=f"Clipboard {VERSION} - clipboard history")
    parser.add_argument("--db", help="history database file (default: per-user application data folder)")
    parser.add_argument("--selftest", action="store_true", help="run the built-in test and exit")
    args = parser.parse_args()
    if args.selftest:
        os.environ["QT_QPA_PLATFORM"] = "offscreen"
    # Plugins built for another Qt installation abort the process, so only PyQt6's own are used.
    ignored = {name: os.environ.pop(name) for name in ("QT_PLUGIN_PATH", "QT_QPA_PLATFORM_PLUGIN_PATH")
               if name in os.environ}

    app = QApplication(sys.argv[:1])
    app.setApplicationName("Clipboard")
    apply_look(app)
    if args.selftest:
        return selftest(app)

    data_dir = QStandardPaths.writableLocation(QStandardPaths.StandardLocation.AppDataLocation)
    os.makedirs(data_dir, exist_ok=True)
    # S5, also for a folder that already existed: the history holds everything copied. Windows ignores the mode,
    # %APPDATA% is private to the user by the profile's own permissions.
    os.chmod(data_dir, 0o700)
    # O4: about 1 MB per file, clipboard.log plus 3 old ones
    log_file = logging.handlers.RotatingFileHandler(os.path.join(data_dir, "clipboard.log"), maxBytes=1024 * 1024,
                                                    backupCount=3, encoding="utf-8")
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s",
                        handlers=[log_file] + ([logging.StreamHandler()] if sys.stderr else []))  # none in Clipboard.exe
    # O3: socket in the private runtime folder ($XDG_RUNTIME_DIR), not /tmp where other users could block it.
    # Windows: a named pipe per user (a name, not a path); UserAccessOption limits it to this user.
    # shortcut: two starts in the same ~0.5 s can both run, add a QLockFile if that shows up in practice
    instance = ("Clipboard-" + os.environ.get("USERNAME", "") if WIN else
                os.path.join(QStandardPaths.writableLocation(QStandardPaths.StandardLocation.RuntimeLocation),
                             "Clipboard.sock"))
    if notify_running(instance):
        log.info("Clipboard is already running, its window was opened")
        return 0
    db_path = args.db or os.path.join(data_dir, "history.db")
    # PyQt6 aborts the whole app on an exception in a slot; log it instead and keep recording.
    sys.excepthook = lambda *exc: log.error("Unhandled error", exc_info=exc)
    log.info("Clipboard %s started, database: %s", VERSION, db_path)
    for name, value in ignored.items():
        log.info("Ignored %s=%s (plugins of another Qt installation)", name, value)

    win = Window(None, QSettings(os.path.join(data_dir, "settings.ini"), QSettings.Format.IniFormat), db_path)
    if win.paused:
        log.info("Recording is %s (tray menu: Resume recording)", win.pause_text())
    win.db_arg = args.db
    server = listen(instance, win.show_front)
    start_hotkey(win)
    if QSystemTrayIcon.isSystemTrayAvailable():
        app.setQuitOnLastWindowClosed(False)  # closing the window keeps recording, quit via tray
        setup_tray(app, win)
        if win.notice:  # S6: locked or moved aside; the window below shows it too
            win.tray_parts[0].showMessage("Clipboard", win.notice, QSystemTrayIcon.MessageIcon.Warning)
    else:
        log.warning("No system tray available: closing the window quits the app")
    if not (MAC and permission_window(win, only_missing=True)):  # O9: instead of the picker, which would cover it
        win.show_front()
    code = app.exec()
    log.info("Clipboard stopped")
    if win.restart:
        server.close()  # else the new start finds this instance and exits (O3)
        # own session: launchd ends the process group of a login item together with this process
        subprocess.Popen(restart_command(args.db), start_new_session=True)
    return code


if __name__ == "__main__":
    sys.exit(main())
