# Clipboard - Requirements Specification

Version 2.9, 2026-12-27. Status: agreed. Implementation status as of
Clipboard 1.9.0. New in 2.9: pinned entries stand out in yellow (H3, P12), an
installation script for macOS (O10). New in 2.8: timed pause (S2), dates with days and format (P15),
choice lists (P24), search with several words (P2), a second hotkey that pastes
without formatting (P26, O1). New in 2.7: export and import of snippets (P25, was wish W8).
New in 2.6: paste several entries together (P22, was wish W11),
undo delete (P23, was wish W12), input fields in snippets (P24, was wish W13).
New in 2.5: the settings dialog records the hotkey from the
keyboard, on macOS too (P1, O1). New in 2.4: the macOS hotkey needs no permission, only direct
paste does (P7, O9). New in 2.3: Linux terminals get Ctrl+Shift+V (P7, was wish
W7), paste transformed (P19), open links and files (P20), save an image (P21),
the macOS permission window (O9), new wishes W11 to W13.
New in 2.2: Windows 11 is a must platform (O8, was wish W1),
third status column for Windows, the Rust rewrite option is dropped.
New in 2.1: text recognition in images (P18), new wish W10.
New in 2.0: S1 can be switched off, P1 can open at the last
position, snippet placeholders (P15), filter tabs (P16), edit and paste (P17,
was wish W6), new wish W9. New in 1.6: clearing the search (P14; P2 adjusted for Esc).
New in 1.5: snippets (P13, was wish W5), new wish W8.
New in 1.4: encrypted history (S6, was wish W4).
New in 1.3: renaming entries (P11) and a modern look (P12).

## 1. Purpose

Clipboard is a clipboard history manager. It records everything the user
copies, keeps the most recent entries across restarts, and lets the user paste
any earlier entry with a few keystrokes.

## 2. Scope

| Topic       | Decision |
|-------------|----------|
| Users       | The author, on his own machines. Distribution to others is not a goal of version 1. |
| Language    | Application UI and all documents in English. |
| Must        | Debian 13 with X11 (Cinnamon); macOS 13 or newer on Apple Silicon; Windows 11 x64 as a portable application (since 2.2). |
| Out of scope | Linux on Wayland; Windows 10 and Windows on ARM; synchronisation between machines. |
| Technology  | Python 3, PyQt6, SQLite, plus one helper library for the global hotkey and simulated paste (pynput on Linux and Windows; on macOS the system APIs: Carbon hotkey, Quartz events). One script for all platforms. |
| Predecessor | Prototype `cliphistory.py` 0.1.0. Its database is not migrated. |

## 3. Terms

- **Entry**: one captured clipboard content with all its formats.
- **History**: the ordered list of unpinned entries, newest first.
- **Pinned entry**: an entry the user marked to keep permanently.
- **Picker**: the popup window opened by the global hotkey.
- **Direct paste**: putting an entry on the clipboard and sending the paste
  keystroke to the previously active application.

## 4. Mandatory requirements

Each requirement has an acceptance check. "All platforms" means Debian 13/X11,
macOS and Windows 11.

The column **Status** shows Debian first, then macOS, then Windows:

| Mark | Meaning |
|------|---------|
| ✅   | Implemented, self-test passes, accepted by the author's milestone test. |
| 🟡   | Implemented, but the acceptance check has not been run completely (see note). |
| ⬜   | Not accepted yet. macOS: the code exists, no milestone was tested there. Windows: the code exists since 1.2.0; only the basic functions were tested on a real PC (see Note Windows). |
| –    | Does not apply to this platform. |

### 4.1 Capture

| ID  | Requirement | Acceptance check | Status |
|-----|-------------|------------------|--------|
| C1  | Capture plain text. | Copy text in an editor; it appears as the top entry within 1 second. | ✅ ⬜ ✅ |
| C2  | Capture formatted text with its formatting. | Copy bold text from a browser or word processor, paste the entry later into a word processor; formatting is kept. | ✅ ⬜ ⬜ |
| C3  | Capture images. | Copy an image from a browser and take a screenshot to the clipboard; both appear with a thumbnail and paste correctly into an image-capable application. | ✅ ⬜ ⬜ |
| C4  | Capture copied files as references (paths), not file contents. | Copy two files in the file manager, select the entry later, paste in the file manager; both files are pasted. | ✅ ⬜ ⬜ |
| C5  | Capture application-specific formats as raw data, without a guarantee that pasting works. | Copy cells from a spreadsheet, select the entry later, paste into the same spreadsheet application; all formats offered by the source are stored (visible in the preview). | ✅ ⬜ ⬜ |
| C6  | Copying the same content again moves the existing entry to the top instead of creating a duplicate. | Copy A, B, A; the history shows A, B. | ✅ ⬜ ⬜ |
| C7  | Ignore empty and whitespace-only content. | Copy a single space; no entry is created. | ✅ ⬜ ⬜ |
| C8  | On Linux, record only the clipboard, not the primary selection (mouse selection). | Select text with the mouse without copying; no entry is created. | ✅ – – |
| C9  | Skip content larger than the size limit per entry (default 20 MB). | Copy an image above the limit; no entry is created and the log has one line about it. | ✅ ⬜ ⬜ |

### 4.2 History

| ID  | Requirement | Acceptance check | Status |
|-----|-------------|------------------|--------|
| H1  | The history size is configurable from 100 to 500 entries, default 500. The oldest unpinned entries are removed first. There is no age limit. | Set the size to 100, copy 105 distinct texts; exactly 100 unpinned entries remain, the 5 oldest are gone. | ✅ ⬜ ⬜ |
| H2  | History and pinned entries survive application restarts and reboots. | Quit and start the application; all entries are still present. | ✅ ⬜ ⬜ |
| H3  | Entries can be pinned and unpinned (Ctrl+P / Cmd+P and context menu). Pinned entries are shown in a separate block above the history, do not count towards the history size, and are never removed automatically. | Pin an entry, then copy more items than the history size; the pinned entry is still present. | ✅ ⬜ ⬜ |
| H4  | A file entry whose file no longer exists is marked as invalid and cannot be pasted. | Copy a file, delete it, open the picker; the entry is visibly marked. | ✅ ⬜ ⬜ |

Note H3: the pinned block is marked by a yellow ★ and a yellow background (since
2.9), without a separator line. A selected row has the selection colour, its
star stays yellow. 🟡 on all platforms: covered by the self-test, not yet seen by
the author.

### 4.3 Picker and pasting

| ID  | Requirement | Acceptance check | Status |
|-----|-------------|------------------|--------|
| P1  | A global hotkey opens the picker at the mouse position. Default: Super+V on Linux, Cmd+Shift+V on macOS, Win+Alt+V on Windows (Win+V is the Windows clipboard history, Ctrl+Shift+V and Ctrl+Alt+V are used by Office). Configurable on all platforms (macOS since 2.5) by pressing the keys, see O1. On Windows the picker takes the keyboard focus from the active application. Since 2.0 the setting "Open at" offers "last position": the picker opens where it was closed, with its size; a spot on no screen is moved back onto a screen (Qt) or falls back to the mouse pointer. | Press the hotkey while another application is active; the picker appears at the mouse pointer and typing goes to its search. With "last position": move and resize the picker, close it, open it again; it is in the same place and size. | ✅ ⬜ ✅ (last position 🟡 ⬜ ⬜) |
| P2  | The picker is fully usable by keyboard: typing filters immediately, arrow keys select, Esc (on an empty search, see P14) or a click outside closes; a click on its title bar (to move it) does not. Since 2.8 a search with several words finds the entries that contain all of them, in any order, in name or text; there is no search for an exact phrase. | Operate the picker without touching the mouse. Search for two words of an entry in the wrong order: it is found. | ✅ ⬜ ⬜ (several words 🟡 ⬜ ⬜) |
| P3  | Enter performs a direct paste of the selected entry into the previously active application. | With a text editor active: hotkey, select, Enter; the text appears in the editor. | ✅ ⬜ ✅ |
| P4  | Shift+Enter pastes the entry as plain text without formatting. | Paste a formatted entry into a word processor with Shift+Enter; no formatting arrives. | ✅ ⬜ ⬜ |
| P5  | Alt+1 to Alt+9 directly paste the entry at that position. | Alt+2 pastes the second visible entry. | ✅ ⬜ ⬜ |
| P6  | Delete removes the selected entry. | Press Delete; the entry disappears and stays gone after a restart. | ✅ ⬜ ⬜ |
| P7  | If direct paste is not possible, the entry is only placed on the clipboard and the user pastes manually. This applies on macOS without the permission for direct paste (the application shows a hint how to grant it); the hotkey works without any permission (since 2.4). If the user allowed single apps only (macOS 27.3 or later), macOS drops the keystroke in all others without a message; accepted limit, documented in the README. Linux terminals get Ctrl+Shift+V instead of Ctrl+V (since 2.3, was wish W7): the active window is recognized by its window class from a fixed list, without a setting. Terminals inside other programs (e.g. VS Code) and terminals that do not know Ctrl+Shift+V (xterm) are not on the list; there the user pastes manually. On Windows, applications running as administrator receive neither the hotkey nor the paste keystroke (UIPI); this is an accepted limit, documented in the README. | Remove all permissions on macOS and restart: Cmd+Shift+V opens the picker, a hint is shown, and after Enter Cmd+V pastes the entry. Linux: with GNOME Terminal active, hotkey, Enter; the text arrives. | ✅ ⬜ ⬜ (terminals 🟡 – –) |
| P8  | The list shows one line per entry: start of the text or thumbnail with dimensions, a type icon, and the time of capture. | Visual check with text, image, file and raw entries. | ✅ ⬜ ⬜ |
| P9  | A preview pane next to the list shows the selected entry completely: text scrollable, image fitted, file paths for files, the list of formats for application-specific data. | Select one entry of each kind. | ✅ ⬜ ⬜ |
| P10 | The history window remains reachable from the tray icon (menu bar icon on macOS, notification area on Windows). On macOS the application runs without a Dock icon where possible; a Dock icon is acceptable in version 1. | Open the window from the tray on all platforms. | ✅ ⬜ ⬜ |
| P11 | An entry can be renamed with F2 or the context menu, inline in its line: Enter saves, Esc cancels. The name has at most 100 characters on one line, surrounding blanks are removed; an empty name restores the automatic text. The name replaces the start of the text in the list (bold); the preview still shows the content. Pasting always uses the content. The search finds name and content. Copying the same content again keeps the name. A name does not protect from removal (pinning does). Databases of older versions are upgraded. | Rename an entry, paste it (the content arrives), search for the name, copy the content again (the name stays), clear the name (the text returns), restart (the name stays). | 🟡 ⬜ ⬜ |
| P12 | Modern look (since 0.14.0): follows the system light/dark setting and accent colour; rounded, clean styling; two-line rows (bold name or first line, grey snippet or image size or path below, thumbnail or type icon left, time, yellow ★ and Alt+1 to 9 right), 8 to 10 rows visible; own application icon for tray, Debian menu, macOS app and Windows executable. The window frame stays. | Visual check in light and dark mode on all platforms; O6 still met; keyboard operation and pasting unchanged. | 🟡 ⬜ ⬜ |
| P13 | Snippets: "New snippet..." (tray menu, context menu, Ctrl+N or Cmd+N in the picker) opens a dialog with an optional name (rules of P11) and a required plain text, several lines allowed; Save or Ctrl/Cmd+Enter stores, Esc cancels, an empty text is refused with a message. A snippet is a pinned entry, shown with a bold name and its own icon, found by the search and pasted like any entry. The same text as an existing entry turns that entry into the snippet (no duplicate; an empty name keeps its name). A snippet holds plain text only; other formats of such an entry are dropped. "Edit snippet..." (context menu, snippets only) changes name and text; a text another entry already has is refused; changing only the name keeps the text unchanged. Unpin, delete and clear history work as for other entries. | Create a snippet, restart, find it with the search and paste it with Enter; edit it, the new text is pasted; create one with the text of an existing entry, no duplicate appears. | 🟡 ⬜ ⬜ |
| P14 | Clearing the search: a ✕ button at the right of the search field, shown only while it has text, empties it. Esc empties the search if it has text, wherever the focus is in the picker; on an empty search Esc closes the picker. After clearing, the full list shows, the top entry is selected and typing goes to the search. Esc while renaming and in dialogs keeps its meaning (cancel). | Type a search, click ✕: full list, top entry selected, typing works. Type again, press Esc: same, the picker stays open; Esc again closes it. | 🟡 ⬜ ⬜ |
| P15 | Snippet placeholders: when a snippet is pasted, `{date}` becomes the date (2026-12-19), `{time}` the time (14:05) and `{clipboard}` the text currently on the clipboard (empty without text). Other text in braces stays unchanged. The stored snippet and the preview keep the placeholders. Normal entries are pasted unchanged. Since 2.8 dates can be shifted by days and formatted: `{date+14}`, `{date-1}`, `{date:DD.MM.YYYY}`, `{date+14:DD.MM.YYYY}` with `DD`, `MM`, `YYYY`, `YY`; no weeks, months or names of days. | Create the snippet "On {date} at {time}: {clipboard} {x}", copy a word, paste the snippet; date, time and the word arrive, `{x}` stays. Paste "{date+14:DD.MM.YYYY}": the date in 14 days arrives. | 🟡 ⬜ ⬜ |
| P16 | Filter tabs below the search: All, Pinned (includes snippets), Snippets, Images. The filter combines with the search; Alt+1 to 9 count the visible entries. Ctrl+Tab (physical Ctrl on macOS) selects the next filter. Each popup starts with All. | Choose Snippets: only snippets show; type a search: both apply; Ctrl+Tab moves to the next tab; reopen the picker: All is selected. | 🟡 ⬜ ⬜ |
| P17 | Edit and paste (Ctrl/Cmd+E and context menu): a dialog shows the text of the entry (a snippet with its placeholders filled in); Paste or Ctrl/Cmd+Enter pastes the edited text as plain text, Esc cancels. The entry stays unchanged. Entries without text: the menu item is greyed out, the shortcut shows a hint (images: see P18). | Ctrl+E on a text entry, change a word, Paste: the edited text arrives, the entry in the list is unchanged. | 🟡 ⬜ ⬜ |
| P18 | Text recognition in images (since 2.1): Ctrl/Cmd+E or "Recognize text and paste..." (context menu, instead of "Edit and paste...") on an image entry recognizes German and English text together and opens it in the P17 dialog. Linux: tesseract (`deu+eng`), recommended by the Debian package; macOS: Apple Vision; Windows (since 2.2): the built-in Windows OCR in the user's language if it is German or English, else German, else English, whichever is installed (an English engine may misread umlauts). Runs in the background with the hint "Recognizing text...", the picker stays usable; a second Ctrl+E meanwhile is ignored, closing the picker discards the result, after 30 s it stops with a hint. No text: hint "No text found in this image.", no dialog. Missing tesseract or language data: hint with the apt command (Windows: where to add German or English), the menu item stays enabled. Line breaks kept, several blank lines become one, trailing blanks removed, hyphenated words not joined. The image goes to tesseract via a pipe (Vision and Windows OCR: in memory), nothing on disk; the text is not stored with the image (pasting it creates a normal history entry), the log has the duration only. Images only, not file references or PDFs. | Copy a screenshot with German and English text, Ctrl+E: the text appears in the dialog, correct a word, Paste: it arrives as plain text. Uninstall tesseract-ocr-deu: Ctrl+E shows the install hint. | 🟡 ⬜ ⬜ |
| P19 | Paste transformed (since 2.3): the context submenu "Paste transformed" pastes the text of an entry directly as plain text after one conversion: UPPERCASE, lowercase, Trim whitespace (blanks at both ends of each line, repeated blanks, blank lines at start and end), Join lines (line breaks become blanks; blank lines between paragraphs are kept, hyphenated words are not joined), Format JSON, Minify JSON (both keep numbers, key order and duplicate keys as written). The entry stays unchanged. Invalid JSON: hint, nothing is pasted. No shortcuts. | Right click a text entry, Paste transformed > UPPERCASE: the text arrives in capitals, the entry is unchanged. Format JSON on normal text: a hint, nothing arrives. | 🟡 ⬜ ⬜ |
| P20 | Open (since 2.3): "Open" (Ctrl/Cmd+O and context menu) opens an entry whose whole text is one `http`, `https` or `mailto` link, or an entry with a single existing file or folder, in the default application. Other protocols are not opened, as they can start programs. Programs and scripts are not opened either (hint). "Show in folder" (file entries) opens the folder, on macOS and Windows with the file selected. | Ctrl+O on a copied web address opens the browser; on a copied PDF the PDF viewer; on a copied `.sh` or `.exe` only a hint shows, Show in folder works. | 🟡 ⬜ ⬜ |
| P21 | Save image (since 2.3): "Save image as..." (Ctrl/Cmd+S and context menu) saves the image of an entry as PNG. The dialog starts in the Pictures folder with a name from the capture time (`Clipboard-2026-12-22-140500.png`). The saved file is not encrypted (README). | Copy a screenshot, Ctrl+S, Save: the PNG opens in an image viewer. | 🟡 ⬜ ⬜ |
| P22 | Several entries (since 2.6): Ctrl/Cmd+click selects single entries, Shift+click and Shift+Up/Down ranges, also from the search field. Enter pastes all in the order of selection, joined by one line break, as plain text; a range counts in the direction it was marked. Entries with files only are pasted as one common file list. Images, or files mixed with text: hint, nothing is pasted. Shift+Enter, Paste transformed, Edit and paste, Delete and Pin (at least one not pinned: pin all, else unpin all) apply to the whole selection; rename, open, show in folder, save image and edit snippet work with one entry only (greyed out or hint). The preview shows the joined result. A copy while the picker is open keeps the selection. The pasted text becomes a new entry. No selectable separator, no text mixed with images, no collection across several searches. | Copy A, B, C; Ctrl+click B, then A, Enter: "B", line break, "A" arrives. Mark C to A with Shift+Up from the bottom: C, B, A arrive. Select two file entries, Enter in the file manager: all files are pasted. Select a text and an image, Enter: a hint, nothing arrives. | 🟡 ⬜ ⬜ |
| P23 | Undo delete (since 2.6): Ctrl/Cmd+Z or "Undo delete" (context menu) brings deleted entries back, several steps, the last first, with name, pin and place; entries deleted together come back together. With nothing to bring back, Ctrl/Cmd+Z undoes typing in the search field. A hint after deleting names the key. The entries are kept in memory only and only until the picker closes; S4 stays (overwritten in the file at once). Clear history is final, automatically removed entries do not come back. The same content copied again meanwhile gives no duplicate. | Delete two entries one after the other, Ctrl+Z twice: both are back in their places. Delete one, close and open the picker, Ctrl+Z: it stays gone. | 🟡 ⬜ ⬜ |
| P24 | Input fields in snippets (since 2.6): `{input:Name}` or `{input:Name=Default}` asks for one line of text when pasting. One dialog shows all fields, the same name is asked once, also over several selected snippets. Fields may stay empty and are not remembered. Enter pastes, Esc cancels: nothing is pasted, the picker stays open. With Edit and paste the fields come before editing. Inputs are inserted literally; defaults cannot contain braces. Since 2.8 `{input:Name=One\|Two}` is a choice list: the first value is preselected, other values cannot be typed. No multi-line fields. | Create the snippet "Dear {input:Name}, {input:Topic=offer}. {input:Name}", paste it, type a name: it arrives in both places, with "offer". Again with Esc: nothing arrives, the picker is still open. "{input:Title=Mr\|Ms}": a list with both values shows. | 🟡 ⬜ ⬜ |
| P25 | Export and import of snippets (since 2.7). Export: "Export snippets..." in the context menu for the snippets of the selection (greyed out without one), "Export all..." in the settings dialog. The user chooses a folder, a new subfolder with date and time is created, nothing is overwritten. One UTF-8 `.txt` file per snippet with exactly its text; the file name is the name (without one: the start of the text), forbidden characters as `%XX`, equal names with ` (2)`. The files are not encrypted; the dialog, the message and the README say so. The new folder has the usual permissions, so that another computer can open it. A snippet that cannot be written is left out and listed with the reason, the others are still exported; if none can be written, no folder stays. Import: "Import..." in the settings dialog, one or more `.txt` files. It only adds: a text that is a snippet already is left out, a normal entry with the same text becomes the snippet and keeps its own name, the same name with another text gives a second snippet. Empty, too large and non-UTF-8 files are skipped; a message shows the counts and reasons. Both act at once, regardless of OK or Cancel. The log gets counts and reasons only, never names or paths. No other formats or programs, no overwriting or sync, no normal or pinned entries, no subfolders, no undo of an import. | Export all snippets, one of them named "Reply: a/b?" with umlauts in the text; delete two, import all files: the two are back with name and text, the message shows 2 imported and the rest already there. Import on another platform: the same names and texts. | 🟡 ⬜ ⬜ |
| P26 | Paste without formatting (since 2.8): a second global hotkey pastes the current clipboard as plain text into the active application without opening the picker. No default key; recorded and removed in the settings dialog (O1), must differ from the first hotkey. Works during a pause too. Afterwards only plain text is on the clipboard; the history entry keeps its formats. Content marked as secret is pasted, but not recorded. Images and files: nothing happens. The keystroke waits until the keys are released (at most 3 s). On macOS it needs the permission for direct paste (P7). If the system refuses one of the two hotkeys, the other still works. | Record a key, copy bold text, press the key in a word processor: the text arrives without formatting, the picker stays closed. Copy an image, press it: nothing arrives. Remove the key: it does nothing. | 🟡 ⬜ ⬜ |

Note P2 (several words), P15 (dates), P24 (choice lists), P26 and S2 (timed
pause): covered by the self-test, P26 with a simulated hotkey and keystroke, S2
with a simulated clock and restart. Not covered: the real second hotkey and its
keystroke on any platform, and the tray menu on the desktop.
Note P1 and O1 (recording the hotkey): the self-test covers the field with
simulated key presses (accepted, refused, Esc), pausing, OK, Cancel, reset and
the fallback to the old hotkey, and on the macOS runner registering another
hotkey and switching it off. Not covered: real key presses on any platform,
including what the desktop keeps for itself and the native key code on macOS.

Note P11: covered by the self-test; the manual check on the desktop is open.
Note P12: self-test checks the row parts and the drawing; light and dark were
checked as offscreen screenshots, O6 measured offscreen at 0.04 to 0.06 s with
500 entries. Not yet seen on the X11 desktop or on macOS.
Not part of P11 and P12: editing the stored content, a frameless window, a
compact view, pinning named entries automatically.
Note P14: the self-test clicks the ✕ and presses Esc from the search and the
list; the focus returning to the search cannot be checked offscreen and is
open for the desktop check.
Note P13: covered by the self-test (dialog, Ctrl+N, no duplicate, edit,
refusals, clear history); not yet tried on the desktop or on macOS. Accepted
limit: text pasted into the dialog that the editor alters (non-breaking
spaces, \r\n) creates a second entry instead of converting the copied one. Not part
of P13: abbreviations that expand while typing, formatted text or images in
snippets. Import and export are P25.
Note P1 (last position), P15 to P17 and S1 (switch): covered by the self-test
(settings dialog, geometry restored and off-screen fallback, placeholders and
their edge cases, filter with search and Ctrl+Tab, edit dialog with paste,
cancel). Not covered: the greyed-out menu item of P17
(the menu blocks offscreen). Not yet tried on the desktop or on macOS. Pasting
a filled-in snippet or an edited text creates a new history entry, like any
copy.
Note P18: the self-test covers the tidy-up, the dialog, the hints (no text,
engine missing, German data missing, error, timeout), the ignored second Ctrl+E and the discarded
result, with stub engines, the Windows language choice, plus real recognition
of a rendered "Größe ändern / Resize" image with tesseract on Debian (passes),
with Vision in the macOS CI run and with the Windows OCR of the Windows CI run
(English runner: only "ndern" and "Resize" are required). Not covered: the
context menu label (the menu blocks offscreen). Not yet tried on the desktop,
on macOS or on Windows.
Note P7 (terminals), P19 to P21: the self-test covers the window class list, the
conversions, which links and files may be opened, the menu entries and saving
to a file. Not covered: reading the class of the real active window and the
Ctrl+Shift+V keystroke, the real browser, file manager and save dialog.
Note P22 to P24: the self-test covers selecting with simulated clicks and keys, the
order, joining, files, refusals, pinning, undo (also after the same content was
copied again, and the marker check on the file) and the input dialog. Not
covered: the real mouse and keyboard on any platform, dragging, and pasting a
joined file list into a file manager.
Note P25: the self-test covers the round trip with special names and texts, the
import rules, skipped files, files that cannot be written (the others are still
exported), database errors, the menu, both settings buttons with Qt's own file
dialogs, and the log. Not covered: the native file dialogs of the desktops and
moving files between two platforms.
Note Windows (all rows): the code paths for hotkey, paste, focus, autostart and
OCR are written without a Windows machine; only the self-test of the release
workflow runs on Windows (offscreen, without hotkey, focus and paste). On
2026-12-23 the author tested the basic functions on Windows 11: start the zip,
copy, Win+Alt+V, paste (C1, P1, P3, O8). Open for O8: replacing the folder with
a newer zip. All other Windows checks are open.

### 4.4 Protection of sensitive content

| ID  | Requirement | Acceptance check | Status |
|-----|-------------|------------------|--------|
| S1  | Content marked as secret by a password manager is not stored (log line without content). On Windows also content with `CanIncludeInClipboardHistory` set to 0 (since 2.2). Since 2.0 the setting "Skip passwords from password managers" (on by default) can switch this off. | Copy a password from KeePassXC (Linux), from a macOS password manager and from a Windows password manager; no entry is created. Switch the setting off: the password is recorded; on again: it is not. | ✅ ⬜ ⬜ (switch 🟡) |
| S2  | A pause switch in the tray menu stops recording. The tray icon shows the paused state. The pause lasts until resumed manually, including across restarts. Since 2.8 it can also end by itself after 15 minutes or 1 hour; the end time survives a restart and is in the tray tooltip. What is copied during a pause is never recorded, also not when it ends or after a restart; the last content of a pause stays out until something else is copied. | Pause, copy text, restart; nothing was recorded and the application is still paused. Pause for 15 minutes, copy text, wait: recording resumes, the text is not in the history. | ✅ ⬜ ⬜ (timed 🟡 ⬜ ⬜) |
| S3  | "Clear history" in the tray menu asks for confirmation once and removes all unpinned entries. | Clear; only pinned entries remain. | ✅ ⬜ ⬜ |
| S4  | Deleted data is physically removed from the database file, not only hidden. | Copy a unique marker string, delete the entry, search the database file for the string; it is not found. | ✅ ⬜ ⬜ |
| S5  | The data folder is readable by the owning user only. | Folder permissions are `700` on Linux and macOS. On Windows the folder is in `%APPDATA%`, protected by the default permissions of the user profile (no own ACL code). | ✅ ⬜ ⬜ |
| S6  | The copied content in the database (text, names, previews, thumbnails, all formats) is encrypted (AES-256-GCM). The random key lives in the system keyring (Secret Service, macOS Keychain, Windows Credential Manager), no extra password. Older databases are encrypted once at start. Without a keyring nothing is recorded and the user is told; with a wrong key the old file is moved aside and a new history starts. Not encrypted: count, times, pinned flag, MIME types. | Copy a unique marker string, search the database file for it; it is not found. Restart; the history is readable. | 🟡 ⬜ ⬜ |

### 4.5 Operation

| ID  | Requirement | Acceptance check | Status |
|-----|-------------|------------------|--------|
| O1  | A settings dialog, opened from the tray menu, sets history size, size limit per entry, hotkey, autostart, skipping passwords (S1) and where the picker opens (P1); it also has the buttons for exporting and importing snippets (P25). Settings are stored in a configuration file in the user's folder. The hotkey is recorded (since 2.5): click the field, press the keys, the first usable combination counts, Esc keeps the old one, "Reset to default" sets the standard one. Letters, digits and signs need Ctrl, Alt or Cmd/Win; F1 to F12 also work alone or with Shift. Only the exact combination opens the picker (F4 is not Alt+F4). Refused with a reason: Ctrl/Cmd+C, X, V, on Linux also Ctrl+Shift+C and V, on Windows also Ctrl+Shift+V (many programs paste with it themselves). The active hotkey pauses while the dialog is open; the new one applies on OK, and if the system refuses it the old one stays, while a change to the other hotkey applies. No warning about shortcuts of other programs. Since 2.8 a second field records the hotkey of P26, with "Remove" instead of a default. | Change each setting, restart; the values are kept and effective. Record Ctrl+Alt+K (macOS: Cmd+Option+K), OK: it opens the picker, the old hotkey does not. Press Ctrl+V in the field: a reason shows. | ✅ ⬜ ⬜ (recording 🟡 ⬜ ⬜) |
| O2  | Autostart at login can be switched on and off; the application creates and removes the autostart entry itself (Windows: the value `Clipboard` under `HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Run`). | Enable, log out and in; the application is running. Disable; it is not. | 🟡 ⬜ ⬜ |
| O3  | Only one instance runs. Starting a second one opens the window of the running instance. | Start twice; one tray icon, the window comes to the front. | ✅ ⬜ ⬜ |
| O4  | The log file records start, stop, errors and skipped content, never copied content. Its size is limited by rotation. | Inspect the log after a test session; no copied text is present. | ✅ ⬜ ⬜ |
| O5  | Installation from source: system packages via `apt` on Debian, a Python environment via `pip` on macOS and Windows. The README describes them. | Fresh install on all platforms following the README only. | 🟡 ⬜ ⬜ |
| O6  | The picker opens without noticeable delay; guide value below 0.3 seconds with a full history. | Measure with 500 entries. | 🟡 ⬜ ⬜ |
| O7  | When idle the application uses no noticeable CPU; guide value below 1 %. | Observe in the system monitor for one minute on all platforms. | 🟡 ⬜ ⬜ |
| O8  | Windows 11 x64 portable build (since 2.2, was wish W1): GitHub Actions builds `Clipboard-<version>-windows.zip` with the folder `Clipboard\` (no version in the name) containing `Clipboard.exe`, after the self-test passed on a Windows runner. No installer, no Start menu entry, not signed (the README explains the SmartScreen warning, pinning, updating and removal). Only the program is portable: data, settings and log are in `%APPDATA%\Clipboard`, the key in the Windows Credential Manager. Moving the folder needs "Start at login" to be ticked again. | Unzip, start `Clipboard.exe` past SmartScreen, copy and paste with Win+Alt+V; replace the folder with a newer zip, the history is still there. | – – 🟡 |
| O9  | macOS permission (since 2.3, one instead of two since 2.4): every start checks the permission for direct paste. If it is missing, a window shows its status, a button to the settings page and the name of the page for each macOS version (27.3: System & App Protection Override, 27.0: Device Control and Data Access, 26: Accessibility), and macOS is asked for it. The status refreshes every 2 seconds; once allowed, direct paste starts without a restart. "Restart Clipboard" covers the case that macOS applies it only to a new start. A checkbox switches the window off at start; the tray menu entry "Permissions..." (macOS only) opens it at any time. The README and `mac-permissions.sh --remove` say how to remove the permissions. | Remove the permission, start: the window opens, allow it: the status changes to allowed and Enter pastes. Start again: no window. Remove it, untick the checkbox, start: no window. | – ⬜ – |
| O10 | Installation and update on macOS with one command (since 2.9): `install-mac.sh` loads the latest release, checks signature, bundle ID and version, quits Clipboard, replaces the app and starts it, without the Gatekeeper warning. If a step fails, the installed version stays. Without administrator rights it installs to `~/Applications` and names an older copy left in `/Applications`. After an update it resets the outdated permission for direct paste. The app stays ad-hoc signed: macOS still asks for the Keychain and direct paste after each update; a fixed certificate was not chosen. | Install with the command: the app starts without a warning. Run it again: nothing to do. With an older version installed: it is updated, history and settings are still there. | – 🟡 – (tested with stand-ins for the macOS programs only) |

Notes on 🟡 (Debian):

- O2: creating and removing the autostart file is tested; logging out and in
  has not been tried.
- O5: the README describes both installs; a fresh install following only the
  README has not been done. Since 0.12.0 GitHub also builds ready packages on
  each version tag (Debian `.deb`, macOS `.app` in a `.dmg`, see W2; since
  1.2.0 the Windows zip, see O8); the `.deb` is built locally, the first run on
  GitHub is not checked yet.
- O6: measured without a display (review of milestone 3): 0.05 to 0.10 s with
  500 entries. Not measured on the X11 desktop.
- S6: the self-test covers encryption, migration of an old database, the
  marker check on the file, wrong key and missing keyring, with a test key.
  Not yet run against the real Secret Service on the desktop. O6 with
  encryption, offscreen: 0.06 to 0.08 s with 500 entries.
- O7: measured without a display: 0.004 % CPU over 30 s idle. Not observed in
  the system monitor.
- O9: the self-test covers the window with a stub for the permission check, and
  on the macOS runner that the system function answers and that the hotkey can be
  registered and opens the picker (with a simulated event). The real key press,
  and whether macOS reports a new permission to the running application, are only
  known after a test on a Mac.
- macOS O7 is at risk: polling may re-encode an image on every poll
  (fix planned with `changeCount`).

## 5. Wishes for later versions

Only W2 is started (🟡: built by GitHub Actions since 0.12.0, ad-hoc signed,
not tested on a Mac yet).

| ID  | Wish |
|-----|------|
| W1  | Moved to O8 in 2.2 (data in `%APPDATA%`, not next to the executable). |
| W2  | 🟡 Packaged macOS application (`.app`), so that the permission for direct paste belongs to the application itself. |
| W3  | Exclude selected applications from recording. |
| W4  | Moved to S6 in 1.4. |
| W5  | Moved to P13 in 1.5. |
| W6  | Moved to P17 in 2.0. |
| W7  | Moved to P7 in 2.3. |
| W8  | Moved to P25 in 2.7. |
| W9  | Delete unpinned entries automatically after N days (configurable, off by default). |
| W10 | Recognize the text of images automatically when copied and store it (encrypted), so the search finds text in pictures. |
| W11 | Moved to P22 in 2.6. |
| W12 | Moved to P23 in 2.6. |
| W13 | Moved to P24 in 2.6. |

## 6. Known limits accepted for version 1

- Application-specific formats (C5) depend on the source application; pasting
  into a different application may not work.
- On macOS the clipboard is polled, because the system offers no change
  notification to background applications.
- On macOS the permission for direct paste is attached to the Python interpreter
  or its terminal while the application runs from source. The packaged app is
  only ad-hoc signed: macOS warns on the first start and asks for the permission
  again after each update. A Developer ID signature would remove both.
- On Windows the zip is not signed: SmartScreen warns on the first start and
  antivirus programs may flag the PyInstaller executable. Windows running as
  administrator get neither the hotkey nor the paste keystroke (UIPI);
  Clipboard itself must not run as administrator.
- PyQt6 is licensed under the GPL. Clipboard is published under the GPL v3 in a
  public repository, so the packages may bundle PyQt6.

## 7. Milestones

| No. | Content | Exit criterion | Status |
|-----|---------|----------------|--------|
| 1   | Technical spike: global hotkey and simulated paste on both platforms. | P1 and P3 work in a minimal test program on Debian and macOS. If macOS fails, the approach is decided anew before further work. | ✅ Debian (0.2.0), reviewed (0.7.0). ⬜ macOS: deferred, permission unsolved. |
| 2   | Core functions: picker with keyboard operation, preview, pinning, plain-text paste, delete, pause. | Sections 4.1 to 4.4 pass. | ✅ Debian (0.8.0), reviewed (0.9.0). ⬜ macOS. |
| 3   | Operation: settings dialog, autostart, single instance, log rotation, README. | Section 4.5 passes. | ✅ Debian (0.10.0), reviewed (0.11.0), open points under 4.5. ⬜ macOS. |
| 4   | Windows 11 port (1.2.0): all features of 1.1.0, portable zip (O8). | Section 4 passes on Windows 11. | 🟡 implemented and reviewed, basic functions tested on Windows 11, the rest is open. |

After each milestone an independent code review is carried out.

## 8. Acceptance

- Every mandatory requirement is checked manually by the author on Debian 13,
  on macOS and on Windows 11 using its acceptance check.
- The logic (storing, duplicates, trimming, pinning, deleting) is covered by
  the automated self-test (`--selftest`), which must pass on all platforms.
  Status: passes on Debian; runs in the release workflow on macOS and Windows.
- Version 1 is accepted when all checks in section 4 pass. Status: not yet
  accepted (macOS and Windows open, 🟡 items under 4.5).
