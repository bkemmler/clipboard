"""Renders the README screenshots with made-up data: python3 docs/screenshots.py
Offscreen, in-memory history and clipboard; the real history, settings and keyring are not touched."""
import os
import sys
import tempfile

os.environ["QT_QPA_PLATFORM"] = "offscreen"
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import clipboard as cb  # noqa: E402
from PyQt6.QtCore import QMimeData, QSettings, Qt, QTimer, QRect  # noqa: E402
from PyQt6.QtGui import QColor, QImage, QPainter, QFont  # noqa: E402
from PyQt6.QtWidgets import QApplication, QDialog  # noqa: E402

TEXTS = [
    "https://example.org/docs/getting-started",
    "def greet(name):\n    return f\"Hello, {name}!\"\n",
    "Jane Doe\nExample Street 12\n12345 Sampletown",
    "Meeting notes: release planning moved to Thursday, 10:00.\nAgenda: build status, open issues, docs.",
    "SELECT id, title FROM tasks WHERE done = 0 ORDER BY due;",
    "The quick brown fox jumps over the lazy dog.",
]


def chart():
    """A made-up bar chart as the image entry."""
    img = QImage(480, 300, QImage.Format.Format_RGB32)
    img.fill(QColor("#ffffff"))
    p = QPainter(img)
    p.setFont(QFont("DejaVu Sans", 14))
    p.drawText(QRect(0, 10, 480, 30), Qt.AlignmentFlag.AlignCenter, "Sample chart")
    for i, h in enumerate((120, 180, 90, 210, 150)):
        p.fillRect(60 + i * 75, 270 - h, 50, h, QColor("#0078d4" if i % 2 else "#038387"))
    p.end()
    return img


def main():
    app = QApplication(sys.argv[:1])
    app.setApplicationName("Clipboard")
    cb.apply_look(app)  # light only: the offscreen platform ignores a dark colour scheme
    tmp = tempfile.TemporaryDirectory()
    win = cb.Window(cb.open_db(":memory:", os.urandom(64)),
                    QSettings(os.path.join(tmp.name, "settings.ini"), QSettings.Format.IniFormat))
    cb.save_snippet(win.db, "Kind regards,\nJane Doe", "Signature")
    for text in TEXTS[:2]:
        md = QMimeData()
        md.setText(text)
        app.clipboard().setMimeData(md)
        app.processEvents()
    md = QMimeData()
    md.setImageData(chart())
    app.clipboard().setMimeData(md)
    app.processEvents()
    for text in TEXTS[2:]:
        md = QMimeData()
        md.setText(text)
        app.clipboard().setMimeData(md)
        app.processEvents()
    win.refresh()
    row = lambda title: next(i for i in range(win.list.count()) if win.list.item(i).text() == title)
    win.toggle_pin(win.list.item(row("Jane Doe")))
    win.resize(900, 560)
    win.show()
    app.processEvents()
    win.list.setCurrentRow(row("def greet(name):"))
    app.processEvents()
    assert win.grab().save(os.path.join(HERE, "picker.png"))
    win.list.setCurrentRow(row("Image"))
    app.processEvents()
    assert win.grab().save(os.path.join(HERE, "picker-image.png"))

    def grab_dialog():
        dialog = next(d for d in win.findChildren(QDialog) if d.isVisible())
        assert dialog.grab().save(os.path.join(HERE, "settings.png"))
        dialog.reject()
    QTimer.singleShot(300, grab_dialog)
    cb.settings_dialog(win)
    return 0


if __name__ == "__main__":
    sys.exit(main())
