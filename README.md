# Clipboard

Clipboard history with a global hotkey for Linux (X11), macOS and Windows 11.
Version 1.9.0 (encrypted history, snippets with placeholders, input fields,
choice lists, export and import, filter tabs, paste several entries, undo delete, edit and paste, paste
transformed, paste without formatting by hotkey, timed pause, text recognition in images; see `REQUIREMENTS.md`). Developed and tested on Debian 13 (Cinnamon, X11). The macOS
and Windows packages are built by the release workflow; on a real Windows 11 PC
only the basic functions (start, copy, hotkey, paste) are tested so far.

> **Mac users:** Clipboard works without any macOS permission; only pasting for
> you needs one. How to take permissions away again:
> [macOS: remove the permissions](#macos-remove-the-permissions).

## Purpose

Records everything that is copied to the clipboard (text, images, files and all
other formats the source application offers) and keeps the last 500 entries
plus any pinned ones. A global hotkey opens the history at the mouse pointer;
Enter pastes the selected entry straight into the application you were working in.

![The picker: search, filter tabs, pinned entries and snippets on top, preview on the right](docs/picker.png)

![An image entry with its preview](docs/picker-image.png)

The screenshots show made-up sample data (Linux, light theme).

## Installation from a release

Download the files from the **Releases** page of
https://github.com/bkemmler/clipboard.

**Debian 13** (`clipboard_<version>_all.deb`, uses the Debian Python and Qt packages):

```bash
sudo apt install ./clipboard_1.9.0_all.deb
```

apt also installs the recommended `tesseract-ocr` with German and English data
for text recognition in images (unless recommends are switched off).

Then start **Clipboard** from the menu or run `clipboard`. Updates: install the
newer `.deb` the same way. Remove with `sudo apt remove clipboard` (your
history and settings stay in your home folder).

**macOS on Apple Silicon** (Python and Qt included): run this in Terminal, for
the first installation and for every update:

```bash
curl -fsSL https://raw.githubusercontent.com/bkemmler/clipboard/main/install-mac.sh | bash
```

The script `install-mac.sh` has no parameters. It downloads the latest release,
checks the app, quits a running Clipboard, replaces the app in **Applications**
and starts it. macOS does not block the first start, because the download
quarantine is only set by browsers and the like. If something fails, the
installed version stays; history and settings are never touched. If the latest
version is already installed, it does nothing. Log:
`~/Library/Logs/clipboard-install.log`. Not yet tested on a real Mac.

Without administrator rights (do not use `sudo`) the script installs to the
folder **Applications** in your home folder (`~/Applications`), and later updates
stay there. The commands further below that name `/Applications/Clipboard.app`
then need `~/Applications/Clipboard.app`. If an older copy is left in
`/Applications`, the script says so: have an administrator remove it, and untick
and tick **Start at login** once, else the old copy starts at login.

What macOS still asks for after an update, because it treats the app as new:

- The Keychain asks whether Clipboard may use its key: enter your login password
  and click **Always Allow** (see Encryption).
- Direct paste (optional) must be allowed again. The script has already reset the
  old permission, the window **Clipboard permissions** leads to the settings page.

If the script says that replacing the app was refused, allow Terminal in System
Settings > Privacy & Security > **App Management** and run it again.

**macOS by hand** (`Clipboard-<version>.dmg`):

1. Open the `.dmg` and drag **Clipboard** onto **Applications**.
2. The app is not signed by a registered Apple developer, so macOS blocks the
   first start ("cannot be verified" or "is damaged"). Allow it once with
   `xattr -dr com.apple.quarantine /Applications/Clipboard.app` in Terminal,
   or start it, then click **Open Anyway** in System Settings > Privacy &
   Security.
3. Optional: allow **direct paste** (see the next section). Without it the
   hotkey Cmd+Shift+V works as well: Enter puts the entry on the clipboard and
   you press Cmd+V yourself.
4. After each update macOS treats the app as new: for direct paste, remove
   Clipboard from the list with the minus button and allow it again. At the
   first start after an update macOS also asks whether Clipboard may use its
   key in the Keychain: enter your login password and click **Always Allow**
   (see Encryption).

**Windows 11 x64** (`Clipboard-<version>-windows.zip`, portable, Python and Qt included):

1. Extract the zip, e.g. to `C:\Users\<you>\Apps`. It contains the folder
   `Clipboard` with `Clipboard.exe`. No installation, no administrator rights.
2. Start `Clipboard.exe`. The program is not signed, so SmartScreen warns
   ("Windows protected your PC"): click **More info**, then **Run anyway**.
   Antivirus programs sometimes flag unsigned PyInstaller programs as well;
   the zip comes from the GitHub release workflow of this repository.
3. Optional: right-click `Clipboard.exe` > **Pin to Start** or
   **Pin to taskbar** (there is no Start menu entry), and tick
   **Start at login** in the settings dialog.

The hotkey is **Win+Alt+V** (the settings dialog changes it). Data, settings and log are in
`%APPDATA%\Clipboard`, the key in the Windows Credential Manager, so the folder
holds only the program.

- Update: quit Clipboard from the tray icon (**Quit**), replace the contents of
  the `Clipboard` folder with the new zip, start it again. History and
  settings stay.
- Remove: untick **Start at login**, quit Clipboard, delete the folder.
  Optionally delete `%APPDATA%\Clipboard` and the entry **Clipboard** in
  Credential Manager (Windows Credentials).
- Moving the folder: untick and tick **Start at login** again.

### macOS: allow direct paste

For pasting into the app you were working in, Clipboard sends Cmd+V. macOS must
allow that in System Settings > Privacy & Security. The page has a different
name in each version:

| macOS         | Page                                                                 |
|---------------|----------------------------------------------------------------------|
| 27.3 or later | **System & App Protection Override** (the page **Accessibility** is only for assistive apps there and does not list Clipboard) |
| 27.0 to 27.2  | **Device Control and Data Access**                                   |
| 26 or older   | **Accessibility**                                                    |

If the permission is missing at start, the window **Clipboard permissions**
opens. Click **Open settings**, add Clipboard with the plus button or switch it
on. The window checks every 2 seconds and turns direct paste on; without the
window Clipboard checks each time the picker opens. If it is on but
still shown as missing, click **Restart Clipboard**. To work without direct
paste, untick **Show this window at start while it is missing**;
**Permissions...** in the tray menu opens the window at any time.

On macOS 27.3 or later you choose how much Clipboard may do:

- **Choose Apps** (recommended by Apple): only the apps you pick. Direct paste
  works just in these; in others macOS drops the keystroke without a message,
  the entry is on the clipboard and you press Cmd+V yourself. Clipboard cannot
  tell the difference and shows "allowed" in both cases.
- **Bypass System Protections**: works in every app, but gives Clipboard broad
  control over the Mac. macOS warns about it and asks for your password.

Details: [Apple Support](https://support.apple.com/en-us/149699). Not yet tested
on a Mac since version 1.4.0.

### macOS: remove the permissions

1. Quit Clipboard from the menu bar icon (**Quit**).
2. Run this in Terminal while Clipboard is still in **Applications**:

   ```bash
   tccutil reset All io.github.bkemmler.clipboard
   ```

3. Look in System Settings > Privacy & Security. If Clipboard is still listed,
   select it and click the minus button:
   - **System & App Protection Override** (macOS 27.3 or later), **Device
     Control and Data Access** (27.0 to 27.2) or **Accessibility** (26 or older)
   - **Input Monitoring**: only used by version 1.3.0 and older. Since 1.4.0
     Clipboard does not need it, you can always remove it.

Clipboard keeps working without direct paste. At the next start it asks again;
untick **Show this window at start while it is missing** to stop that. If you
ran Clipboard from source, the entry is the program that started it (e.g.
Terminal): remove it by hand and only if nothing else needs it.

`bash mac-permissions.sh --remove` does steps 1 and 2 (download: next section).

### macOS: "Direct paste is off" after allowing it

The script `mac-permissions.sh` in this repository runs the checks and the fix
below. It prints OK or PROBLEM per check, exits with 1 if a problem is left and
appends its output to `~/Library/Logs/clipboard-permissions.log`.

| Parameter  | Effect                                                                  |
|------------|-------------------------------------------------------------------------|
| (none)     | Only checks. Direct paste switched off counts as INFO, not as a problem. The state comes from the log, so it is that of the last run of Clipboard. |
| `--fix`    | Quits Clipboard, resets its permissions, removes the quarantine, starts it, waits while you allow direct paste, restarts it and checks again. |
| `--remove` | Quits Clipboard and removes all its permissions.                        |

```bash
curl -fsSLO https://raw.githubusercontent.com/bkemmler/clipboard/main/mac-permissions.sh
```

```bash
bash mac-permissions.sh --fix
```

The manual way: if the picker still shows "Direct paste is off", the log has the
line `Direct paste: missing`:

```bash
tail -n 5 ~/Library/Application\ Support/Clipboard/clipboard.log
```

Common causes: the entry in the list still belongs to an older build (the
switch looks on but no longer applies, because the app is only ad-hoc signed),
or the app still carries the download quarantine and macOS runs it from a
hidden copy, for which the permissions do not count. These commands show the
state:

```bash
xattr -l /Applications/Clipboard.app
```

```bash
codesign -dv /Applications/Clipboard.app
```

```bash
ps -axo command | grep -i '[C]lipboard'
```

`xattr` should list no `com.apple.quarantine`, `codesign` should show
`Identifier=io.github.bkemmler.clipboard`, and `ps` should show the app running
from `/Applications/Clipboard.app/Contents/MacOS/Clipboard`.

Fix (resets all permissions of Clipboard):

1. Remove the permissions (section above; closing the window is not enough,
   use **Quit**).
2. Remove the quarantine:

   ```bash
   xattr -dr com.apple.quarantine /Applications/Clipboard.app
   ```

3. Start Clipboard from **Applications** and allow direct paste again. If
   Clipboard is not in the list, add `/Applications/Clipboard.app` with the plus
   button.
4. Quit Clipboard again and start it. The log now shows
   `Direct paste: allowed`.

The settings page opens directly with:

```bash
open "x-apple.systempreferences:com.apple.preference.security?Privacy_Accessibility"
```

If another page opens, go back to Privacy & Security and choose the page from
the table above.

## Requirements (running from source)

- Python 3.9 or newer
- PyQt6, cryptography and keyring, plus pynput on Linux and Windows and pyobjc on macOS
  - Debian 13: `sudo apt install python3-pyqt6 python3-pynput python3-cryptography python3-keyring libxcb-cursor0 qt6-svg-plugins`
    (`qt6-svg-plugins` draws the icon `clipboard.svg`, keep it next to `clipboard.py`).
    Optional for text recognition in images: `sudo apt install tesseract-ocr tesseract-ocr-deu tesseract-ocr-eng`
  - macOS (Homebrew Python refuses global pip installs, so use a virtual environment):
    `python3 -m venv ~/.venvs/clipboard && ~/.venvs/clipboard/bin/pip install PyQt6 pyobjc-framework-Quartz pyobjc-framework-Vision cryptography keyring`,
    then start with `~/.venvs/clipboard/bin/python clipboard.py`
  - Windows 11 (Python from python.org):
    `py -m venv %USERPROFILE%\venvs\clipboard`, then
    `%USERPROFILE%\venvs\clipboard\Scripts\pip install PyQt6 pynput cryptography keyring winrt-runtime winrt-Windows.Foundation winrt-Windows.Foundation.Collections winrt-Windows.Globalization winrt-Windows.Graphics.Imaging winrt-Windows.Media.Ocr winrt-Windows.Storage.Streams`
    (the `winrt-` packages are only needed for text recognition), start with
    `%USERPROFILE%\venvs\clipboard\Scripts\pythonw clipboard.py`
- macOS, only for direct paste: allow the program that starts Python (Terminal,
  iTerm, ...) on the page named under "macOS: allow direct paste". Every script
  started from that program then has the same right. If the window still shows
  it as missing, quit that program completely (Cmd+Q) and start again.

## Usage

```bash
python3 clipboard.py
```

A window with the history opens and a tray icon appears. Closing the window or
clicking outside it keeps the recording running. Only one instance runs per
user: starting the app again opens the window of the running one and exits.

To start Clipboard at login, tick **Start at login** in the settings dialog. The
app writes `~/.config/autostart/clipboard.desktop` (Linux),
`~/Library/LaunchAgents/local.clipboard.plist` (macOS) or the value
`Clipboard` under `HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Run`
(Windows) with the Python and script path it was started from, or the path of
the app (and `--db` if given), and removes it when you untick it. After moving
the script, the virtual environment or the app, untick and tick it again.
Windows from source: the entry starts the Python it was set with; with
`python.exe` a console window opens at login, so set it from `pythonw.exe`. The window also opens after login. macOS: started at login,
Python itself may need the permission for direct paste (not tested yet).

### Picker

The left side lists the entries: pinned entries (yellow background and yellow ★) first, then the
history, newest first. Each entry has two lines: on top in bold its name (if
renamed) or the first line of the text, below in grey more of the text, the
image size or the file paths. On the left is a thumbnail or a type icon, on the
right the time (or date) of capture, ★ for pinned entries and the Alt+1 to
Alt+9 shortcut. The window follows the system light or dark setting and accent
colour. The right side previews the
selected entry: full text, the image, the file paths, and the stored formats.

Below the search are the filter tabs **All**, **Pinned** (includes snippets),
**Snippets** and **Images**. A filter combines with the search, and Alt+1 to
Alt+9 count the visible entries. Each time the picker opens, the filter is back
on All.

| Key / action                          | Effect                                                     |
|---------------------------------------|------------------------------------------------------------|
| Super+V (Linux), Cmd+Shift+V (macOS), Win+Alt+V (Windows), or the hotkey set in the settings dialog | Opens the picker at the mouse pointer (or its last position, see Settings dialog) with an empty search. |
| The hotkey "paste without formatting" (none by default) | Pastes what is on the clipboard now as plain text, without opening the picker (see Paste without formatting). |
| Typing                                | Filters the list by text and by name. Several words: all must occur, in any order, e.g. `invoice smith`. There is no search for an exact phrase. |
| ✕ in the search field                 | Empties the search: full list, top entry selected. Shown only while there is text. |
| Up / Down / Page Up / Page Down       | Selects an entry (also while typing in the search).       |
| Ctrl+click (Cmd+click on macOS), Shift+click, Shift+Up / Down | Selects several entries (see Paste several entries). |
| Enter, double-click                   | Pastes the entry into the previously active app.           |
| Shift+Enter                           | Pastes the entry as plain text (without formatting).       |
| Alt+1 ... Alt+9 (Option on macOS)     | Pastes the entry at that position.                         |
| Ctrl+P (Cmd+P on macOS)               | Pins or unpins the entry.                                  |
| Ctrl+N (Cmd+N on macOS)               | New snippet (see Snippets).                                |
| Ctrl+E (Cmd+E on macOS)               | Edit and paste: opens the text in a dialog; **Paste** or Ctrl+Enter pastes the edited text as plain text, Esc cancels. The entry itself stays unchanged. On an image entry: recognizes its text first (see Text recognition). |
| Ctrl+O (Cmd+O on macOS)               | Opens a link or a single file (see Open links and files).  |
| Ctrl+S (Cmd+S on macOS)               | Saves the image of the entry as a PNG file (see Save an image). |
| Ctrl+Tab (also Ctrl on macOS)         | Next filter tab.                                           |
| F2                                    | Renames the entry in its line: Enter saves, Esc cancels. Up to 100 characters, one line. An empty name shows the start of the content again. |
| Delete                                | Deletes the entry. In the search field only when the cursor is at the end of the text. |
| Ctrl+Z (Cmd+Z on macOS)               | Brings deleted entries back (see Undo delete). With nothing to bring back, it undoes typing in the search field. |
| Right click                           | Menu: Paste, Paste as plain text, Edit and paste (Recognize text and paste on images), Paste transformed, Open (links and files), Show in folder (files), Save image as (images), Pin/Unpin, Rename, Edit snippet (snippets only), New snippet, Export snippets (the snippets of the selection), Delete, Undo delete. |
| Esc                                   | Empties the search if it has text, otherwise hides the picker. |
| Click outside                         | Hides the picker. A click on its title bar (to move it) does not. |

Pasting sends Ctrl+V (Linux, Windows) or Cmd+V (macOS). On Linux, known terminals
(GNOME Terminal, Konsole, Xfce Terminal, kitty, Alacritty and others, list
`TERMINALS` in the script) get Ctrl+Shift+V. Terminals inside other programs
(e.g. VS Code) and xterm are not recognized: there the entry is on the
clipboard and you paste it yourself.
A file entry whose files no longer exist is shown struck through and cannot be
pasted.

A name only changes how the entry is shown; pasting always uses the copied
content. Leaving the name field (arrow keys, Tab, a click elsewhere) also saves
the name; only Esc discards it. Copying the same content again keeps the name. A name does not protect
the entry from being removed when the history is full; pin it for that.

### Paste without formatting

A second hotkey pastes the current clipboard as plain text straight into the
active application. It is off until you record a key for it in *Settings... >
Hotkey: paste without formatting*.

- Afterwards only the plain text is on the clipboard; the entry in the history
  keeps its formatting.
- It also works while recording is paused. Passwords marked by a password
  manager are pasted too, but not recorded.
- With an image or copied files on the clipboard nothing happens.
- The paste is sent once you release the keys of the hotkey. If you hold them
  for more than 3 seconds, nothing is pasted; the plain text stays on the
  clipboard.
- On macOS it needs the permission for direct paste; without it, press Cmd+V
  yourself.

### Paste several entries

Select them with Ctrl+click (Cmd+click on macOS), or a range with Shift+click or
Shift+Up / Down, also while the cursor is in the search field. Enter pastes them
all as plain text, one line break between them.

- They are pasted in the order you selected them. A range counts in the
  direction you marked it: from bottom to top, the bottom one comes first. The
  preview shows the result before you paste.
- Entries with copied files are pasted together as one list of files.
- Images cannot be pasted together with other entries, nor files together with
  text: a hint is shown and nothing is pasted.
- Shift+Enter, Paste transformed, Edit and paste, Delete and Pin apply to the
  whole selection, too. If at least one entry is not pinned, all get pinned,
  otherwise all are unpinned. Rename, Open, Show in folder, Save image and Edit
  snippet work with a single entry only. Alt+1 to 9 paste just that entry.
- The pasted text becomes a new history entry, like any copy.
- Changing the search or the filter starts a new selection. Something copied
  while the picker is open keeps it, but Shift+Up / Down can then only extend
  the range, not shrink it.

### Undo delete

Ctrl+Z (Cmd+Z) or **Undo delete** in the context menu brings back what was
deleted, the last deletion first, with name, pin and place. Entries deleted
together come back together.

This works only until the picker closes. The deleted entries are kept in memory
for it; in the history file they are overwritten at once. **Clear history** in
the tray menu cannot be undone, and entries that dropped out of a full history
do not come back.

### Paste transformed

Right-click a text entry > **Paste transformed** pastes its text converted, as
plain text. The entry stays unchanged; the result becomes a new entry, like any
copy.

| Conversion         | Result                                                            |
|--------------------|-------------------------------------------------------------------|
| UPPERCASE, lowercase | The text in capital or small letters.                           |
| Trim whitespace    | No blanks at both ends of each line, single blanks inside, no blank lines at start and end. Line breaks stay. |
| Join lines         | Line breaks become blanks, e.g. for text from a PDF. Blank lines between paragraphs stay, hyphenated words are not joined. |
| Format JSON        | One value per line, indented by two blanks.                       |
| Minify JSON        | One line without blanks.                                          |

Both JSON conversions keep numbers, key order and duplicate keys exactly as they
are. If the text is not valid JSON, a hint is shown and nothing is pasted.
Formatting very large JSON takes a few seconds (about 5 s for 20 MB), during
which the window does not respond. Not available for file entries.

### Open links and files

**Open** (Ctrl+O / Cmd+O or right click) opens the entry in the default
application:

- a text that consists of one `http`, `https` or `mailto` link. Other link types
  are not opened, because they can start programs. Snippets with placeholders
  are not opened either: `{clipboard}` would send the clipboard to the website.
- an entry with a single file or folder that still exists. Programs and scripts
  (`.exe`, `.sh`, `.app`, `.desktop` and others, list `PROGRAMS` in the script,
  executable files of unknown type, and Finder aliases on macOS) are not opened.
**Show in folder** (right click, file entries only) opens the folder of the
file, also for programs; on macOS and Windows the file is selected.

### Save an image

**Save image as...** (Ctrl+S / Cmd+S or right click) saves the image of an entry
as PNG. The dialog starts in your Pictures folder with a name from the time of
capture, e.g. `Clipboard-2026-12-22-140500.png`. The history is encrypted, the
saved file is not.

### Text recognition

Ctrl+E (Cmd+E) or **Recognize text and paste...** in the context menu on an
image entry (a screenshot, a copied picture) reads its German and English text
and opens it in the Edit and paste dialog: correct it, then **Paste** pastes it
as plain text. Line breaks are kept, blank lines are reduced to one, hyphenated
words are not joined.

- Linux uses `tesseract` with the language data `deu` and `eng`. If it or a
  language is missing, the picker shows the install command.
- macOS uses Apple's Vision framework; nothing to install for the app.
- Windows uses its built-in text recognition in your display language if that
  is German or English, otherwise German, otherwise English, whichever is
  installed. With none of them the picker says where to add one (Settings >
  Time & language > Language & region > Add a language). An English engine may
  misread umlauts.
- It runs in the background ("Recognizing text..."), the picker stays usable.
  It stops after 30 seconds. Closing the picker discards the result.
- The image stays on this computer: tesseract gets it through a pipe, Vision in
  and Windows in memory. Nothing is written to disk, the recognized text is not stored with
  the image, and the log gets only the duration. Pasting it creates a normal
  history entry, like any copy.
- Images only, not image files copied in the file manager and not PDFs. Images
  are not recognized automatically when copied, so the search does not find
  text in pictures.

### Snippets

A snippet is text you type once and paste often (signature, address, standard
reply). **New snippet...** (tray menu, context menu or Ctrl+N / Cmd+N in the
picker) opens a dialog with an optional name (up to 100 characters) and the
text (plain text, several lines allowed). **Save** or Ctrl+Enter (Cmd+Enter)
stores it, Esc cancels. An empty text is refused with a message.

- The snippet is a pinned entry with its own icon: it stays on top, is found by
  name and text, and is pasted like any entry (Enter, Alt+1 to 9).
- If an entry with exactly the same text exists, that entry becomes the
  snippet (no duplicate); an empty name keeps the name it had. A snippet is
  plain text only, so other formats of that entry (HTML, image, file list)
  are dropped.
- **Edit snippet...** in the context menu changes name and text. A text that
  another entry already has is refused. Changing only the name keeps the text
  exactly as stored.
- Text pasted into the dialog may differ invisibly from the copied original
  (non-breaking spaces, Windows line ends); it then becomes a second entry
  instead of turning the copied one into the snippet.
- Unpinning (Ctrl+P) turns it into a normal entry that can drop out of a full
  history; it stays editable. Delete removes it without asking; Clear history
  keeps it, as it is pinned.
- Placeholders are filled in when the snippet is pasted: `{date}` (e.g.
  2026-12-19), `{time}` (e.g. 14:05) and `{clipboard}` (the text currently on
  the clipboard, empty if there is none). Other text in braces stays as typed.
  The preview shows the snippet with its placeholders; Edit and paste shows
  them filled in. The pasted text becomes a new history entry like any copy.
- Dates can be shifted by days and formatted with `DD`, `MM`, `YYYY` and `YY`:
  `{date+14}` (in 14 days), `{date-1}` (yesterday), `{date:DD.MM.YYYY}` (e.g.
  19.12.2026), `{date+14:DD.MM.YYYY}`. Weeks, months and names of days or months
  are not supported; a format with other letters stays as typed.
- Input fields: `{input:Name}` asks for a value when the snippet is pasted,
  `{input:Name=Default}` suggests one. Example:
  `Dear {input:Name}, your ticket {input:Ticket=none} is done.` One dialog shows
  all fields; the same name is asked once and filled in everywhere, also over
  several selected snippets. Enter pastes, Esc cancels and pastes nothing.
  Fields may stay empty, have one line, and are not remembered. A default cannot
  contain braces. What you type is inserted as it is, even `{date}`.
- Choice lists: `{input:Title=Mr|Ms}` offers the values between the `|` as a
  list, the first one is preselected. Other values cannot be typed. A default
  with `|` in it from an older version now becomes such a list.
- Not supported: abbreviations that expand while typing, a cursor
  placeholder, formatted text or images in a snippet.

#### Export and import

Use this to move snippets to another computer or to keep a copy.

- **Export**: *Settings... > Export all...*, or mark snippets in the picker and
  choose **Export snippets...** in the context menu (other entries in the
  selection are left out). Choose a folder; Clipboard creates a new folder in it,
  e.g. `Clipboard-Snippets-2026-12-23-143000`, and never overwrites anything.
- **The exported files are not encrypted**, unlike the history. The new folder has
  the usual permissions of its place, so that another computer can open it.
  Anyone who can open the folder can read the snippets.
- A snippet that cannot be written (e.g. path too long on Windows, disk full) is
  left out and listed with the reason; the others are still exported. If the
  drive is gone, an incomplete file may be left in the folder; the message says so.
- Each snippet is one UTF-8 `.txt` file with exactly its text; placeholders stay
  as they are. The file name is the name of the snippet, or the start of the text
  if it has none. Characters that are not allowed in file names are written as a
  code (`:` becomes `%3A`) and turned back on import. Equal names get ` (2)`,
  ` (3)` and so on. File names over 240 bytes are shortened.
- **Import**: *Settings... > Import...*, select one or more `.txt` files. Your own
  text files work too; the file name becomes the name.
- An import only adds, it never changes or replaces a snippet. A text that is a
  snippet already is left out and keeps its name. A normal entry with the same
  text becomes the snippet and keeps its own name if it has one. The same name
  with another text gives a second snippet.
- Files that are empty, over the size limit or not UTF-8 are skipped. A message
  shows how many were imported, already there and skipped, with the reasons.
- Both act at once, even if you close the settings with **Cancel**. An import
  cannot be undone as a whole; delete the snippets in the picker instead.

### Settings dialog

![The settings dialog](docs/settings.png)

| Field                 | Meaning                                                              |
|-----------------------|----------------------------------------------------------------------|
| History size          | Unpinned entries kept, 100 to 500. Applies with the next copy.       |
| Size limit per entry  | 1 to 200 MB, all formats of an entry together. Applies at once.      |
| Hotkey                | Click the field and press the keys; the first usable combination counts, Esc keeps the old one. **Reset to default** brings the standard hotkey back. Applies with **OK** (see Changing the hotkey). |
| Hotkey: paste without formatting | Recorded the same way, none by default. **Remove** switches it off (see Paste without formatting). |
| Start at login        | Creates or removes the autostart entry (see Usage).                  |
| Skip passwords from password managers | On by default: content that KeePassXC, 1Password and others mark as secret is not recorded (log line without content). |
| Open at               | **mouse pointer** (default) or **last position**: the picker opens where it was last closed, with its size. If that spot is on no screen any more (monitor removed), it is moved back onto a screen, or opens at the mouse pointer. |
| Snippets              | **Export all...** and **Import...** act at once, regardless of OK or Cancel (see Export and import). |

#### Changing the hotkey

- Letters, digits and signs need Ctrl, Alt or Super/Win (macOS: Control, Option
  or Cmd), with or without Shift. F1 to F12 also work alone or with Shift.
- Refused, with the reason below the field: Ctrl/Cmd+C, X and V, on Linux also
  Ctrl+Shift+C and Ctrl+Shift+V, because Clipboard sends the paste keys itself;
  on Windows also Ctrl+Shift+V, because many programs paste with it themselves
  and the text would arrive twice; the number pad, Space, arrows and other
  special keys; dead keys such as `^`.
- The two hotkeys must differ.
- The current hotkeys pause while the dialog is open. If the system refuses a
  new one, a message names it and its previous setting stays; a change to the
  other hotkey still applies.
- Combinations the desktop or another program takes for itself may never reach
  the field, or trigger both. Clipboard does not check for that.
- Only the exact combination counts: with F4 as the hotkey, Alt+F4 does not open
  the picker.
- Hotkeys typed in with an older version stay valid.

### Tray menu

| Item             | Effect                                                                   |
|------------------|--------------------------------------------------------------------------|
| Show             | Opens the window.                                                        |
| New snippet...   | Opens the snippet dialog (see Snippets).                                 |
| Resume recording | Shown only during a pause: ends it.                                      |
| Pause recording  | Stops recording for **15 minutes**, **1 hour** or **Until I resume**, also across restarts. The tray icon shows a pause symbol, its tooltip the end time. What you copy during the pause is not recorded, also not when it ends. The last content copied in a pause stays out until you have copied something else. A timed pause may end up to a second late. |
| Clear history    | After one confirmation, removes all entries except the pinned ones.      |
| Settings...      | Opens the settings dialog (see above).                                   |
| Permissions...   | macOS only: shows whether direct paste is allowed, with a button to the settings page. |
| Quit             | Stops the app.                                                           |

## Parameters

| Parameter    | Meaning                                                              |
|--------------|----------------------------------------------------------------------|
| `--db PATH`  | History database file. Default: per-user application data folder.    |
| `--selftest` | Runs the built-in test on an in-memory clipboard and exits.          |

## Output and settings

| File            | Linux                          | macOS                                      | Windows                 |
|-----------------|--------------------------------|--------------------------------------------|-------------------------|
| `history.db`    | `~/.local/share/Clipboard/`    | `~/Library/Application Support/Clipboard/` | `%APPDATA%\Clipboard\`  |
| `clipboard.log` | same folder                    | same folder                                | same folder             |
| `settings.ini`  | same folder                    | same folder                                | same folder             |
| `history.db.unreadable-<date>` | same folder, only after a key loss (see Encryption) | same folder | same folder |

The log records start, stop, settings changes, errors, skipped content (size
only, never the content) and the number of exported and imported snippets. It rotates at 1 MB and keeps three old files
(`clipboard.log.1` to `.3`).

`settings.ini` keys (written by the tray menu and the settings dialog):

| Key            | Meaning                                                    |
|----------------|------------------------------------------------------------|
| `paused`       | `true` while recording is paused.                          |
| `paused_until` | End of a timed pause (seconds since 1970); 0 or missing: until resumed. |
| `paused_hash`  | Keyed hash of the last content copied in a pause, so that it is not recorded later. Never the content. |
| `history_size` | Unpinned entries kept, 100 to 500, default 500.            |
| `max_entry_mb` | Size limit per entry in MB, 1 to 200, default 20.          |
| `hotkey`       | pynput syntax, default `<cmd>+v` (Linux), `<cmd>+<alt>+v` (Windows) or `<cmd>+<shift>+v` (macOS). |
| `hotkey_keycode` | macOS only: key code of the hotkey, stored together with `hotkey`; without it the default applies. |
| `plain_hotkey` | Hotkey "paste without formatting", same syntax; empty or missing: none. |
| `plain_hotkey_keycode` | macOS only: its key code; without it this hotkey is off. |
| `skip_secrets` | `true` (default) skips content marked as secret.           |
| `open_at`      | `mouse` (default) or `last`.                               |
| `geometry`     | Last position and size of the picker (with `open_at=last`). |
| `ask_permission` | macOS: `true` (default) shows the permission window at start while direct paste is not allowed. |

Values outside the range are clamped; a value that is not a number falls back
to the default (log warning). Edit the file only with the app stopped.

At every start the folder is set to access for the current user only (700) and
the database file to 600, also with `--db` (Windows ignores this; there
`%APPDATA%` is protected by the permissions of your user profile). Deleted entries are overwritten in
the file (SQLite `secure_delete`); for Undo delete they stay in memory until the
picker closes. Databases of older versions are upgraded
automatically. The database of the predecessor ClipHistory 0.1.0
(`.../ClipHistory/`) is not taken over.

### Encryption

The database is SQLite. The copied content (text, names, preview lines,
thumbnails and all stored formats) is encrypted with AES-256-GCM; a copied file
or backup of `history.db` is useless without your login. Not encrypted: the
number of entries, capture times, pinned flags and format types (MIME). It does
not protect against programs running as your user, which can read the
clipboard anyway.

- The key is random and created at the first start. It is kept in the system
  keyring under the service **Clipboard**: the Secret Service (GNOME Keyring,
  KWallet) on Linux, the login Keychain on macOS, the Credential Manager on
  Windows. There is no extra password.
- An unencrypted database of an older version is encrypted once at the first
  start (log line `History encrypted: N entries`) and then compacted.
- No keyring available (none installed, it stays locked, or the key of an
  existing encrypted history is not in it, e.g. after switching the default
  keyring collection; then no new key is made): the app runs but
  records nothing, shows a tray message and a hint in the window and writes the
  reason to the log. It tries again each time the picker opens.
- A key that does not fit the history: the old file is renamed to
  `history.db.unreadable-<date>` and a new empty history starts; the app tells
  you once. Delete the renamed file when you no longer need it; it cannot be
  read without the old key.
- macOS: after each update the Keychain asks once whether Clipboard may use the
  key; click **Always Allow**.
- Moving the history to another computer or user does not work without the key.

## Behaviour and limits

- Content marked as secret by a password manager (KeePassXC, 1Password and
  others) is not recorded, unless switched off in the settings dialog. On
  Windows this includes content that its source excludes from the Windows
  clipboard history (`CanIncludeInClipboardHistory` = 0).
- Copying the same text or picture again moves the existing entry to the top;
  it keeps the formats stored so far and adds new ones (e.g. HTML when the same
  text is copied again from a browser).
- Whether the files of a file entry still exist is checked each time the
  picker opens.
- Unexpected errors are written to the log; the app keeps running.
- Empty or whitespace-only text is not recorded.
- Content larger than the size limit (default 20 MB, all formats together) is
  not recorded; the log gets one line with the size, never the content.
- Copied files are stored as references (paths), not their contents.
- Windows: formats tied to the source program or the copy action (OLE data,
  Explorer's cut/copy flag) are not stored, so a restored file entry is always
  pasted as a copy, never as a move.
- The wait before the paste keystroke (`PASTE_DELAY_MS`, 150 ms) is a
  constant in the script.
- Single instance uses the local socket `Clipboard.sock` in the per-user
  runtime folder (`$XDG_RUNTIME_DIR` on Linux), on Windows the named pipe
  `Clipboard-<user name>`. The pipe is machine-wide: if the same user is
  logged in twice (console and Remote Desktop), a start in the second session
  opens the window in the first one. If it cannot be created, the
  log says so and the app runs without the check. Two starts within about half
  a second can both run.
- Lowering the history size removes the oldest unpinned entries with the next
  copy, without asking.
- The image preview is fitted when an entry is selected, not when the window
  is resized.
- `QT_PLUGIN_PATH` and `QT_QPA_PLATFORM_PLUGIN_PATH` are ignored (logged at
  start): when they point to the plugins of another Qt installation, such as an
  app bundling PySide6, PyQt6 aborts with "two sets of Qt binaries".
- If pynput/pyobjc is missing or the display cannot be reached, the app runs
  without hotkey (log warning); the tray icon still opens the window.
- Linux: the hotkey is observed, not exclusively grabbed, so the active app
  and the desktop also see Super+V.
- Linux and Windows: with a non-Latin keyboard layout (e.g. Cyrillic) a recorded
  hotkey with a letter may not fire; use F1 to F12 there.
- macOS: hotkey and paste use the system APIs (RegisterEventHotKey, CGEvent) on
  the main thread; pynput crashed there. Clipboard sees only its own hotkey, no
  other keys. Apps that use Cmd+Shift+V themselves (paste and match style) no
  longer get it while Clipboard runs; another hotkey avoids that. The default
  hotkey and paste use the key code of V on QWERTY/QWERTZ layouts. A recorded
  hotkey belongs to the key pressed, also after a change of the layout.
- macOS: the clipboard is polled twice a second, because macOS has no change
  notification for background apps.
- Windows: hotkey and paste use pynput (keyboard hook and SendInput). Windows
  does not let them reach programs running as administrator: there the hotkey
  does nothing and Enter only puts the entry on the clipboard. Do not run
  Clipboard itself as administrator. Win+V stays the Windows clipboard history.
- Windows: AltGr counts as Ctrl+Alt. On a German keyboard the hotkey Ctrl+Alt+Q
  would also open the picker when you type `@`, so avoid Ctrl+Alt with Q, E and
  other keys that have an AltGr character.
- Windows: the picker takes the keyboard focus from the active program when it
  opens; when it closes, Windows normally activates that program again, which
  then gets the paste keystroke.
- Wayland sessions are not supported.
- Linux dark mode: Qt learns the dark setting from the desktop portal or the
  GTK theme. If the window stays light in a dark desktop, start the app with
  the environment variable `QT_QPA_PLATFORMTHEME=gtk3` (package
  `qt6-gtk-platformtheme`).

## Repository maintenance

### Publishing a release

`.github/workflows/release.yml` runs when a version tag is pushed. It runs the
self-test on Debian 13, the current macOS runner (Apple Silicon) and the
current Windows runner, builds the Debian package (`packaging/build-deb.sh`),
the macOS app (`packaging/build-mac.sh`) and the Windows zip
(`packaging/build-win.sh`, runs in Git Bash) and attaches all three to a new
GitHub release. The Windows runner installs the English text recognition for
the self-test; if that fails, the real recognition test is skipped. The tag must match `VERSION` in
`clipboard.py`, otherwise the run stops.

```bash
git tag v1.9.0
git push origin v1.9.0
```

Watch the run under **Actions** on GitHub. The scripts also work locally and
write to `dist/` (the macOS one needs `pip install PyQt6
pyobjc-framework-Quartz pyobjc-framework-Vision cryptography keyring pyinstaller pillow`,
the Windows one the source packages listed under Requirements plus
`pyinstaller pillow`). The macOS app gets an ad-hoc signature
only; signing with a Developer ID and notarizing needs an Apple developer
account.

### Updating the screenshots

`docs/screenshots.py` renders `docs/picker.png`, `docs/picker-image.png` and
`docs/settings.png` offscreen with made-up data; the real history, settings and
keyring are not touched. Run it after visible changes to the window:

```bash
python3 docs/screenshots.py
```

### Locking down the repository

`github-lockdown.sh` restricts the GitHub repository to its owner and protects
the default branch. Run it once; running it again only updates the rule.

```bash
./github-lockdown.sh --private
```

| Parameter    | Meaning                                                              |
|--------------|----------------------------------------------------------------------|
| `--private`  | Also switch the repository to private. Without it the visibility is left as it is. |
| `OWNER/REPO` | Repository, default `bkemmler/clipboard`.                            |

What it does:

1. Checks that you are logged in with `gh` and have admin rights.
2. Makes the repository private if `--private` is given.
3. Lists everyone else with access and any open invitations (it never removes anyone).
4. Creates or updates the ruleset `protect-default-branch`: the default branch
   cannot be deleted or force-pushed, and anyone except repository admins can
   change it only through a pull request that an admin merges.

Requires `gh` logged in with a token that has **Administration: read and
write** for the repository (fine-grained token), or `gh auth login --web`.
Rulesets on private repositories need GitHub Pro; on the free plan the script
stops at step 4 with a message. Output goes to the console and to
`github-lockdown.log` next to the script.
